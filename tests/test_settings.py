import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skterminal"))
import config
import memory


class SettingsTests(unittest.TestCase):
    def test_default_workspace(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertEqual(config.workspace(), Path.home() / ".local/share/skai/skai_home")

    def test_explicit_workspace(self):
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ, SKAI_HOME=folder):
            self.assertEqual(config.workspace(), Path(folder).resolve())

    def test_unsuitable_directories(self):
        for value in ("", "relative", "/", str(Path.home()), str(Path.cwd())):
            with self.subTest(value=value), patch.dict(os.environ, SKAI_HOME=value):
                with self.assertRaises(ValueError):
                    config.workspace()

    def test_unicode_round_trip(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / ".skai_memory.json"
            with patch.object(memory, "MEMORY_FILE", file):
                state = memory.load_memory()
                state["user"]["name"] = "Città"
                memory.save_memory(state)
                self.assertEqual(memory.load_memory(), state)
                self.assertEqual(file.stat().st_mode & 0o077, 0)

    def test_failed_write_keeps_previous_memory(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / ".skai_memory.json"
            with patch.object(memory, "MEMORY_FILE", file):
                state = memory.load_memory()
                memory.save_memory(state)
                before = file.read_bytes()
                state["user"]["name"] = "New"
                with patch.object(os, "fsync", side_effect=OSError("disk full")):
                    with self.assertRaises(OSError):
                        memory.save_memory(state)
                self.assertEqual(file.read_bytes(), before)
                self.assertEqual(list(Path(folder).iterdir()), [file])

    def test_invalid_memory_is_preserved(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / ".skai_memory.json"
            with patch.object(memory, "MEMORY_FILE", file):
                for data in ("{", "[]", '{"user": null}', '{"context": []}'):
                    file.write_text(data, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        memory.load_memory()
                    self.assertEqual(file.read_text(encoding="utf-8"), data)
