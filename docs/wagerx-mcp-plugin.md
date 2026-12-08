# WagerX MCP plugin

This repository includes a Grok Build / Cursor-format plugin at its root:

- `.cursor-plugin/plugin.json`: plugin metadata and the MCP configuration path.
- `mcp.json`: the hosted WagerX MCP connection.

Submit `https://github.com/cryptoplayer/wagerx` when a plugin directory asks for
the repository. Leave the plugin subdirectory empty (repository root).
Directory review and acceptance remain the directory operator's decision.

## Install and try

Install the repository through your client's supported plugin installation
flow, inspect and approve the remote connection, then enable the WagerX server.
The public read-only endpoint requires no API key. No local Python server,
package installation, shell hook or website deployment is required.

For clients accepting an MCP configuration directly:

```json
{
  "mcpServers": {
    "wagerx": {
      "url": "https://wagerx.io/mcp"
    }
  }
}
```

The endpoint uses stateless Streamable HTTP. Discover the current tools with
`tools/list`; tool availability and results come from the server, not a frozen
copy in this plugin.

Try: "Use WagerX check_casino for Rainbet. Show the recorded test date,
deposit, withdrawal, support response, KYC observation and review source.
Keep withdrawal processing time separate from support time, and report
missing measurements as unknown."

## Evidence boundaries

WagerX provides read-only published research. It does not place bets, execute
trades or perform fresh casino tests on request. An Index lookup does not
execute a listed provider's remote tools.

Use each returned record's own evidence date. Content refresh dates are not
automatically new test dates. A successful historical withdrawal or an
untriggered KYC check is not a safety guarantee, future payout promise or
no-document policy. A VPN observation does not authorize bypassing restrictions.

Do not use this plugin to recommend unlicensed play. When local licensing
requirements are unclear, consult the relevant official gambling authority;
foreign licensing and geo availability do not establish local authorization.
Casino research concerns adults of legal gambling age.

Queries go to WagerX's hosted service; do not submit credentials, private
account details or other sensitive personal information. Public access is
rate-limited and may return an explicit temporary or capacity error.
