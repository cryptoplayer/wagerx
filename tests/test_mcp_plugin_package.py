"""Checks for the small repository-root remote MCP plugin."""

import json
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class MCPPluginPackageTests(unittest.TestCase):
    def test_manifest_resolves_to_discoverable_root_component(self):
        manifest = json.loads((ROOT / ".cursor-plugin/plugin.json").read_text())
        self.assertEqual(manifest["name"], "wagerx-evidence")
        self.assertEqual(manifest["mcpServers"], "mcp.json")
        self.assertTrue((ROOT / manifest["mcpServers"]).is_file())
        self.assertEqual(manifest["repository"], "https://github.com/cryptoplayer/wagerx")

    def test_connection_is_remote_and_has_no_secrets_or_commands(self):
        config = json.loads((ROOT / "mcp.json").read_text())
        self.assertEqual(config, {
            "mcpServers": {"wagerx": {"url": "https://wagerx.io/mcp"}}
        })

    def test_usage_explains_evidence_and_installation_boundaries(self):
        text = (ROOT / "docs/wagerx-mcp-plugin.md").read_text()
        for phrase in (
            "repository root", "requires no API key", "tools/list",
            "not a safety guarantee", "do not establish local authorization",
        ):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
