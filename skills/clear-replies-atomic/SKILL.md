---
name: clear-replies-atomic
description: "Change how short Claude's replies are: full (default, shortest), light (full sentences, no filler), off. Use when the user says replies are too long or too short, or asks for a level: \"shorter replies\", \"be brief\", \"less text\", \"talk normally\", \"full mode\", \"réponses plus courtes\", \"parle normalement\"."
argument-hint: "[light | full | off | status]"
allowed-tools: Bash(sh "${CLAUDE_PLUGIN_ROOT}/scripts/clear-replies.sh" *)
---
# Clear replies

Asked: $ARGUMENTS

| Level | What the user reads |
|---|---|
| `full` (default) | the shortest that keeps the meaning |
| `light` | full sentences, no filler |
| `off` | usual length |

1. Pick the level. Too long: `full`. A bit too short: `light`. "Talk normally": `off`. Nothing asked: `status`.
2. Run it: `sh "${CLAUDE_PLUGIN_ROOT}/scripts/clear-replies.sh" <level> "${CLAUDE_PLUGIN_DATA}"`
3. Follow the rules it prints from this reply on, and tell the user the new level in one line. It is saved for every conversation until changed.

One reply only ("just this once, in detail"): do it, don't change the level.

Script missing (skill copied without its plugin): apply the level in this conversation only, and say it isn't saved.
