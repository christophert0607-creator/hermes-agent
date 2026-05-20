---
source_file: "/home/tsukii0607/.hermes/hermes-agent/hermes_cli/commands.py"
type: "code"
community: "Community 1"
location: "L38"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_1
---

# CommandDef

## Connections
- [[A broken provider should not crash autocomplete.]] - `uses` [INFERRED]
- [[All returned names must respect the 32-char Discord limit.]] - `uses` [INFERRED]
- [[An alias must not shadow another command's canonical name.]] - `uses` [INFERRED]
- [[Commands with explicit subcommands on CommandDef are extracted.]] - `uses` [INFERRED]
- [[Commands with gateway_config_gate are always in GATEWAY_KNOWN_COMMANDS.]] - `uses` [INFERRED]
- [[Commands without subcommands yield nothing after space.]] - `uses` [INFERRED]
- [[Config-gated commands are always recognized by the gateway.]] - `uses` [INFERRED]
- [[Default (None) provider should not blow up or add completions.]] - `uses` [INFERRED]
- [[Definition of a single slash command.]] - `rationale_for` [EXTRACTED]
- [[Descriptions exceeding 100 chars should be truncated.]] - `uses` [INFERRED]
- [[Discord names should keep hyphens (unlike Telegram's _ sanitization).]] - `uses` [INFERRED]
- [[Entries beyond max_slots should be hidden.]] - `uses` [INFERRED]
- [[Get ghost text suggestion for given input.]] - `uses` [INFERRED]
- [[Integration telegram_menu_commands enforces the 32-char limit.]] - `uses` [INFERRED]
- [[Plain commands should not appear in SUBCOMMANDS.]] - `uses` [INFERRED]
- [[Regression skill name 'Jellyfin + Jellystat 24h Summary'.]] - `uses` [INFERRED]
- [[Regression skill name 'Sonarr v3v4 API Integration'.]] - `uses` [INFERRED]
- [[Skills disabled for discord should not appear.]] - `uses` [INFERRED]
- [[Skills disabled for telegram should not appear in the menu.]] - `uses` [INFERRED]
- [[Skills under SKILLS_DIR (not .hub) should be returned.]] - `uses` [INFERRED]
- [[Skills whose names collide with built-in commands should be skipped.]] - `uses` [INFERRED]
- [[Skills whose names sanitize to empty string are silently dropped.]] - `uses` [INFERRED]
- [[Skills with +, , or other special chars produce valid Telegram names.]] - `uses` [INFERRED]
- [[Telegram does not support hyphens in command names.]] - `uses` [INFERRED]
- [[Telegram requires lowercase a-z, 0-9, underscores only.]] - `uses` [INFERRED]
- [[TestBackwardCompatAliases]] - `uses` [INFERRED]
- [[TestClampTelegramNames]] - `uses` [INFERRED]
- [[TestCommandRegistry]] - `uses` [INFERRED]
- [[TestDerivedDicts]] - `uses` [INFERRED]
- [[TestDiscordSkillCommands]] - `uses` [INFERRED]
- [[TestGatewayConfigGate]] - `uses` [INFERRED]
- [[TestGatewayHelpLines]] - `uses` [INFERRED]
- [[TestGatewayKnownCommands]] - `uses` [INFERRED]
- [[TestGhostText]] - `uses` [INFERRED]
- [[TestResolveCommand]] - `uses` [INFERRED]
- [[TestSanitizeTelegramName]] - `uses` [INFERRED]
- [[TestSlackSubcommandMap]] - `uses` [INFERRED]
- [[TestSlashCommandCompleter]] - `uses` [INFERRED]
- [[TestSubcommandCompletion]] - `uses` [INFERRED]
- [[TestSubcommands]] - `uses` [INFERRED]
- [[TestTelegramBotCommands]] - `uses` [INFERRED]
- [[TestTelegramMenuCommands]] - `uses` [INFERRED]
- [[Tests for _clamp_telegram_names() — 32-char enforcement + collision.]] - `uses` [INFERRED]
- [[Tests for _sanitize_telegram_name() — Telegram requires a-z0-9_ only.]] - `uses` [INFERRED]
- [[Tests for discord_skill_commands() — centralized skill registration.]] - `uses` [INFERRED]
- [[Tests for the central command registry and autocomplete.]] - `uses` [INFERRED]
- [[Tests for the gateway_config_gate mechanism on CommandDef.]] - `uses` [INFERRED]
- [[The renamed constantsfunctions still exist under the old names.]] - `uses` [INFERRED]
- [[Typing 'reasoning ' then Tab should show subcommands.]] - `uses` [INFERRED]
- [[Typing 'reasoning sh' should only show 'show'.]] - `uses` [INFERRED]
- [[Typing the full subcommand shouldn't re-suggest it.]] - `uses` [INFERRED]
- [[When the config gate is falsy, the command should not appear in help.]] - `uses` [INFERRED]
- [[When the config gate is truthy, the command should appear in help.]] - `uses` [INFERRED]
- [[commands.py]] - `contains` [EXTRACTED]
- [[gateway_only commands should NOT appear in the CLI COMMANDS dict.]] - `uses` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_1