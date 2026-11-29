from __future__ import annotations

import json
import unicodedata
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class GeminiExtensionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.extension = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        self.server = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))

    def test_extension_mirrors_the_registry_listing(self) -> None:
        self.assertEqual(set(self.extension), {"name", "version", "description", "mcpServers"})
        self.assertEqual(self.extension["name"], "liquilens")
        self.assertEqual(self.extension["version"], self.server["version"])
        self.assertEqual(self.extension["description"], self.server["description"])

    def test_extension_uses_the_canonical_remote_without_credentials(self) -> None:
        remotes = [r["url"] for r in self.server["remotes"] if r["type"] == "streamable-http"]
        self.assertEqual(list(self.extension["mcpServers"]), ["liquilens"])
        config = self.extension["mcpServers"]["liquilens"]
        self.assertEqual(config, {"httpUrl": remotes[0], "timeout": 30000})

    def test_extension_text_has_no_dash_punctuation(self) -> None:
        text = (ROOT / "gemini-extension.json").read_text(encoding="utf-8")
        self.assertFalse([c for c in text if c != "-" and unicodedata.category(c) == "Pd"])

    def test_readme_names_the_install_command(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("gemini extensions install https://github.com/beepboop2025/liquilens-mcp", readme)


if __name__ == "__main__":
    unittest.main()
