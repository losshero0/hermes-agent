## What does this PR do?

Adds a **QQ Bot platform adapter** to the Hermes Agent messaging gateway, enabling users to interact with Hermes via the **Official QQ Bot API (v2)**. The adapter supports private (C2C), group @-mentions, guild, and direct messages with voice transcription via QQ's built-in ASR or a configurable STT provider.

## Related Issue

Fixes #

## Type of Change

- [ ] 🐛 Bug fix (non-breaking change that fixes an issue)
- [x] ✨ New feature (non-breaking change that adds functionality)
- [ ] 🔒 Security fix
- [ ] 📝 Documentation update
- [ ] ✅ Tests (adding or improving test coverage)
- [ ] ♻️ Refactor (no behavior change)
- [ ] 🎯 New skill (bundled or hub)

## Changes Made

- `gateway/platforms/qq.py` — New QQ Bot adapter: WebSocket connection to QQ Gateway, REST API for sending text/markdown, image/voice/file handling, STT integration, token lock support (+1898 lines)
- `gateway/config.py` — Added `Platform.QQ` enum, `QQ_APP_ID`/`QQ_CLIENT_SECRET` env var auto-discovery, QQ home channel config
- `gateway/platforms/__init__.py` — Export `QQAdapter` in `__all__`
- `gateway/run.py` — QQ adapter registration in `_create_adapter()`, allowlist/allow-all-user map entries
- `hermes_cli/setup.py` — `_setup_qq()` interactive wizard, `_GATEWAY_PLATFORMS` registration
- `hermes_cli/gateway.py` — `_PLATFORMS` dict entry for QQ Bot with setup instructions
- `hermes_cli/status.py` — QQ in platforms dict for `hermes status`
- `hermes_cli/tools_config.py` — `hermes-qq` toolset and auto-enablement when `QQ_APP_ID` is set
- `hermes_cli/config.py` — QQ env var definitions
- `tools/send_message_tool.py` — QQ send support (`_send_qq()` function, platform routing)
- `toolsets.py` — `hermes-qq` toolset definition, added to `hermes-gateway` includes
- `cron/scheduler.py` — QQ in delivery platform map
- `tests/gateway/test_qq.py` — 65 unit tests covering authentication, message dispatch, media handling, STT, allowlist, error handling (+460 lines)
- `website/docs/user-guide/messaging/qq.md` — Full documentation page (overview, config, env vars, STT, troubleshooting)

## How to Test

1. `source venv/bin/activate && python -m pytest tests/gateway/test_qq.py -q` — all 65 tests pass
2. `source venv/bin/activate && python -m pytest tests/ -q --tb=no` — no regressions (53 pre-existing failures unrelated to QQ)
3. Set `QQ_APP_ID` and `QQ_CLIENT_SECRET` in `~/.hermes/.env`, then run `hermes gateway` and send a message to the bot
4. Run `hermes gateway setup` and verify QQ Bot appears in the platform list
5. Run `hermes status` and verify QQ appears in platforms output

## Checklist

### Code

- [x] I've read the [Contributing Guide](https://github.com/NousResearch/hermes-agent/blob/main/CONTRIBUTING.md)
- [x] My commit messages follow [Conventional Commits](https://www.conventionalcommits.org/) (`feat(qq): add QQ Bot platform adapter (Official API v2)`)
- [x] I searched for [existing PRs](https://github.com/NousResearch/hermes-agent/pulls) to make sure this isn't a duplicate
- [x] My PR contains **only** changes related to this fix/feature (no unrelated commits)
- [x] I've run `pytest tests/ -q` and all tests pass (65/65 QQ tests pass; 53 pre-existing failures unrelated to QQ)
- [x] I've added tests for my changes (65 tests in `tests/gateway/test_qq.py`)
- [x] I've tested on my platform: macOS

### Documentation & Housekeeping

- [ ] I've updated relevant documentation (README, `docs/`, docstrings) — or N/A
  - ❌ `AGENTS.md` — platforms list in the directory tree still reads `Adapters: telegram, discord, slack, whatsapp, homeassistant, signal` (QQ not included); no QQ entry in supported platform keys list
  - ❌ `website/docs/reference/environment-variables.md` — QQ environment variables (`QQ_APP_ID`, `QQ_CLIENT_SECRET`, etc.) not listed in the Messaging section
  - ❌ `website/docs/user-guide/messaging/index.md` — QQ not in platform comparison table, architecture diagram, toolset table, or "Next Steps" navigation links
- [ ] I've updated `cli-config.yaml.example` if I added/changed config keys — or N/A
  - ❌ `cli-config.yaml.example` — `platform_toolsets` default section and "Supported platform keys" comment do not include `qq`
- [ ] I've updated `CONTRIBUTING.md` or `AGENTS.md` if I changed architecture or workflows — or N/A
  - ❌ See AGENTS.md note above
- [x] I've considered cross-platform impact (Windows, macOS) per the [compatibility guide](https://github.com/NousResearch/hermes-agent/blob/main/CONTRIBUTING.md#cross-platform-compatibility) — or N/A
  - ✅ QQ adapter is Python-only (aiohttp/httpx), no platform-specific code
- [x] I've updated tool descriptions/schemas if I changed tool behavior — or N/A
  - ✅ `send_message_tool.py` updated with QQ send support; `toolsets.py` updated with `hermes-qq` toolset
