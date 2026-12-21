from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import update_skills_sync as updater


class UpdaterTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "skills-sync.rb"
        self.content = f'  url "{updater.PREFIX}0.9.0.tgz"\n  sha256 "{"a" * 64}"\n'
        self.path.write_text(self.content)

    def test_upgrade(self):
        with patch.object(updater, "download_hash", return_value="b" * 64) as download:
            updater.update(self.path, "0.10.0")
        download.assert_called_once_with(updater.PREFIX + "0.10.0.tgz")
        expected = self.content.replace("0.9.0", "0.10.0").replace("a" * 64, "b" * 64)
        self.assertEqual(self.path.read_text(), expected)

    def test_published_checksum(self):
        with patch.object(updater, "download_hash", side_effect=["a" * 64, "b" * 64]):
            updater.update(self.path, "0.9.0")
            with self.assertRaisesRegex(ValueError, "checksum changed"):
                updater.update(self.path, "0.9.0")
        self.assertEqual(self.path.read_text(), self.content)

    def test_reject_invalid_inputs_before_download(self):
        with patch.object(updater, "download_hash") as download:
            for version in ("0.8.0", "0.10.0-beta", "latest", "01.0.0"):
                with self.subTest(version=version), self.assertRaises(ValueError):
                    updater.update(self.path, version)
            self.path.write_text(self.content * 2)
            with self.assertRaises(ValueError):
                updater.update(self.path, "1.0.0")
            download.assert_not_called()
