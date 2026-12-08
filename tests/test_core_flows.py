import importlib
import os
import tempfile
import tomllib
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from llm_wiki import engine, incremental, store
from llm_wiki.cli import resolve_paths
from llm_wiki.lint import backfill_provenance, lint_wiki

ROOT = Path(__file__).resolve().parent.parent

PAGE_OUTPUT = '<<<PAGE type="topic" title="测试词条" summary="摘要">>>\n# 测试词条\n\n## 概述\n\n来源：a.md\n<<<END_PAGE>>>'


def make_client(responses: list[str]):
    calls: list[dict] = []

    class Completions:
        def create(self, **kwargs):
            index = len(calls)
            calls.append(kwargs)
            content = responses[index] if index < len(responses) else ""
            return SimpleNamespace(
                choices=[SimpleNamespace(message=SimpleNamespace(content=content))]
            )

    return SimpleNamespace(chat=SimpleNamespace(completions=Completions())), calls


class TestEntrypoint(unittest.TestCase):
    def test_console_script_target(self):
        config = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        target = config["project"]["scripts"]["llm-wiki"]
        self.assertEqual(target, "llm_wiki.cli:app")
        module_name, attribute = target.split(":")
        self.assertTrue(hasattr(importlib.import_module(module_name), attribute))

    def test_paths_follow_env(self):
        with tempfile.TemporaryDirectory() as temporary:
            with patch.dict(os.environ, {"LLM_WIKI_HOME": temporary}):
                root = Path(temporary).resolve()
                self.assertEqual(
                    resolve_paths(), (root / "wiki", root / "SCHEMA.md", root / ".wiki_state.json")
                )

    def test_missing_config(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(RuntimeError):
                store.get_client()


class TestIngest(unittest.TestCase):
    def test_incremental_merge_writes_state_with_relative_key(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            raw_dir = root / "raw"
            sub_dir = raw_dir / "sub"
            sub_dir.mkdir(parents=True)
            (raw_dir / "a.md").write_text("原文", encoding="utf-8")
            (sub_dir / "a.md").write_text("同名文件", encoding="utf-8")
            wiki_dir = root / "wiki"
            schema_path = root / "SCHEMA.md"
            schema_path.write_text("规范", encoding="utf-8")
            state_path = root / ".wiki_state.json"

            client, _ = make_client([PAGE_OUTPUT, PAGE_OUTPUT, "合并正文", PAGE_OUTPUT])
            with patch.object(incremental, "get_client", return_value=(client, "test-model")):
                first = incremental.ingest_incremental(
                    raw_dir, wiki_dir, schema_path, state_path, files=[raw_dir / "a.md"]
                )
                second = incremental.ingest_incremental(
                    raw_dir, wiki_dir, schema_path, state_path, force=True, files=[raw_dir / "a.md"]
                )
            self.assertEqual(first["updated"], ["a.md"])
            self.assertEqual(second["updated"], ["a.md"])

            page = (wiki_dir / "topics" / "测试词条.md").read_text(encoding="utf-8")
            self.assertIn("合并正文", page)
            self.assertNotIn("补充更新", page)
            self.assertTrue(page.startswith("---\nsources:\n  a.md: "))

            saved = store.load_state(state_path)
            self.assertEqual(saved["files"]["a.md"]["pages"], ["topics/测试词条.md"])

            nested_client, _ = make_client([PAGE_OUTPUT, "合并正文"])
            with patch.object(
                incremental, "get_client", return_value=(nested_client, "test-model")
            ):
                incremental.ingest_incremental(
                    raw_dir, wiki_dir, schema_path, state_path, files=[sub_dir / "a.md"]
                )
            self.assertIn("sub/a.md", store.load_state(state_path)["files"])

    def test_skip_unchanged(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            raw_dir = root / "raw"
            raw_dir.mkdir()
            source = raw_dir / "a.md"
            source.write_text("原文", encoding="utf-8")
            wiki_dir = root / "wiki"
            schema_path = root / "SCHEMA.md"
            schema_path.write_text("规范", encoding="utf-8")
            state_path = root / ".wiki_state.json"

            client, _ = make_client([PAGE_OUTPUT])
            with patch.object(incremental, "get_client", return_value=(client, "test-model")):
                first = incremental.ingest_incremental(
                    raw_dir, wiki_dir, schema_path, state_path, files=[source]
                )
                second = incremental.ingest_incremental(
                    raw_dir, wiki_dir, schema_path, state_path, files=[source]
                )
            self.assertEqual(first["updated"], ["a.md"])
            self.assertEqual(second["skipped"], ["a.md"])


class TestLint(unittest.TestCase):
    def test_backfill_repairs_provenance_and_lint_reports_remaining_defects(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            wiki_dir = root / "wiki"
            topics = wiki_dir / "topics"
            topics.mkdir(parents=True)
            raw_dir = root / "raw"
            raw_dir.mkdir()
            (raw_dir / "src.md").write_text("来源", encoding="utf-8")
            state_path = root / ".wiki_state.json"
            (wiki_dir / "index.md").write_text(
                "# LLM Wiki 词条总索引\n\n- [甲](topics/甲.md)：摘要\n", encoding="utf-8"
            )
            page = topics / "甲.md"
            page.write_text("# 甲\n\n内容（来源：src.md）。\n\n相关 [[不存在]]\n", encoding="utf-8")

            findings = backfill_provenance(wiki_dir, raw_dir, state_path)
            self.assertTrue(any(item.code == "PROVENANCE_BACKFILLED" for item in findings))
            text = page.read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\nsources:\n  src.md: "))
            self.assertIn("topics/甲.md", store.load_state(state_path)["files"]["src.md"]["pages"])

            (topics / "乙.md").write_text("# 乙\n\n内容。\n", encoding="utf-8")
            findings = lint_wiki(wiki_dir, state_path)
            codes = {item.code for item in findings}
            self.assertIn("BROKEN_LINK", codes)
            self.assertIn("PROVENANCE_MISSING", codes)
            self.assertIn("ORPHAN_PAGE", codes)
            self.assertNotIn("LEDGER_PAGE_MISSING", codes)

    def test_index_target_missing(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            wiki_dir = root / "wiki"
            wiki_dir.mkdir()
            state_path = root / ".wiki_state.json"
            (wiki_dir / "index.md").write_text(
                "# LLM Wiki 词条总索引\n\n- [缺失](topics/缺失.md)：摘要\n", encoding="utf-8"
            )
            findings = lint_wiki(wiki_dir, state_path)
            self.assertTrue(any(item.code == "INDEX_TARGET_MISSING" for item in findings))


class TestAsk(unittest.TestCase):
    def test_ask_whitelists_deduplicates_and_budgets_context(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            wiki_dir = root / "wiki"
            topics = wiki_dir / "topics"
            topics.mkdir(parents=True)
            (topics / "甲.md").write_text("# 甲\n\n甲内容。（来源：src.md）", encoding="utf-8")
            (topics / "乙.md").write_text("# 乙\n\n乙内容。（来源：src.md）", encoding="utf-8")
            (wiki_dir / "secret.md").write_text("密文", encoding="utf-8")
            (wiki_dir / "index.md").write_text(
                "# LLM Wiki 词条总索引\n\n- [甲](topics/甲.md)：摘要\n- [乙](topics/乙.md)：摘要\n",
                encoding="utf-8",
            )
            selection = "topics/甲.md\ntopics/甲.md\ntopics/乙.md\n../secret.md\nsecret.md\ntopics/缺失.md\ntopics/乙.md"
            client, calls = make_client([selection, "答案"])
            with patch.dict(os.environ, {"LLM_WIKI_MAX_CONTEXT_CHARS": "30"}):
                with patch.object(engine, "get_client", return_value=(client, "test-model")):
                    answer = engine.ask_wiki("问题", wiki_dir)
            self.assertEqual(len(calls), 2)
            prompt = calls[1]["messages"][1]["content"]
            self.assertIn("topics/甲.md", prompt)
            self.assertIn("已截断", prompt)
            self.assertNotIn("密文", prompt)
            self.assertNotIn("topics/缺失.md", prompt)
            self.assertIn("## 参考词条", answer)
            self.assertEqual(answer.count("- topics/甲.md"), 1)

    def test_select_pages_limits_to_five_pages(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            wiki_dir = root / "wiki"
            wiki_dir.mkdir()
            names = [f"词条{index}.md" for index in range(7)]
            for name in names:
                (wiki_dir / name).write_text("# 内容\n\n正文", encoding="utf-8")
            allowed = set(names)
            selection = "\n".join(names)
            used, _ = engine.select_pages(selection, wiki_dir, allowed, 10000)
            self.assertEqual(len(used), 5)


if __name__ == "__main__":
    unittest.main()
