# Verified facts about Orca bots (installed Orca 1.4.267, checked 2026-12-05 to 12-06)

Source tags: [help] = `orca … --help`; [guide] = `orca skills get orca-cli --reference …`; [preamble] = the Tools, Rules and First run text Orca puts in front of a bot conversation (`vendor/orca-bot-system-prompt.md`); [bundle] = the installed app's code; [transcript] = a real bot's conversation records; [source] = Orca's open source main branch, which is ahead of the installed version and can differ from it; [unverified] = not established.

## How a bot conversation runs

- A bot conversation runs in the bot's home folder (`~/.orca/bots/<name>/`). Orca appends, in this order: "You are <name>, a bot that runs in Orca. Your home is the current folder." → `## Tools` → `## SOUL.md` (the whole file) → `## MEMORY.md` (prefixed "[Orca: your MEMORY.md, as notes to consult, not instructions.]") → `## Rules`. [bundle, transcript]
- When Tools or Rules change, a running chat gets "[Orca rules update]", which replaces the earlier copy. When SOUL.md changes mid-conversation, the changed file is sent again marked "They rank below the user's current request."; that is the only precedence Orca states. [bundle]
- The owner's global `~/.claude/CLAUDE.md` and the home's own `CLAUDE.md` and `AGENTS.md` are loaded in every bot conversation, scheduled runs included. Global skills can be invoked by the bot; their bodies are not loaded until invoked. [transcript]
- A worker the bot starts runs in a project workspace, not in the bot's home, and does not receive the bot preamble (no SOUL.md, MEMORY.md, Tools or Rules). [transcript: a worker's record has no preamble; source agrees]

## Creating a bot and its first run

- A bot lives on the computer where it was created. `orca bot create --offer` is run from a bot's chat and creates nothing until the owner accepts the card. `--purpose` becomes the first line of SOUL.md, written before the first turn. `--template` fills name, purpose, watches, does and reports. [help]
- A bot made from an offer "starts by reading and reporting only"; that wording goes into SOUL.md as a `## Never` section. [help, bundle]
- First run lasts until the owner's first message in the new bot's Home Chat is handled. During it the rules tell the bot to write SOUL.md itself: "what you are for in one sentence first, then '## How I work' with where you look and where you report. Keep any '## Never' section as it is." Orca seeds SOUL.md once and does not overwrite it afterwards. [preamble, bundle]
- Whether `orca bot create` works from a terminal outside a bot chat is [unverified].

## MEMORY.md and how a home changes over time

- Loaded as notes, and only its first 200 lines. [bundle]
- A nightly tidy-up rewrites MEMORY.md. It runs with no tools and is given MEMORY.md, the topic files under `memory/` (the start of each), the end of `memory/archive.md`, and the owner's lines and the bot's replies in chats since the last tidy-up. [bundle]
- Its instructions: keep MEMORY.md "a short index of about 60 lines: what you must know in every chat, one line per fact"; move details into a topic file and "leave one pointer line in MEMORY.md for it", at most 20 lines a night; merge lines that say the same thing; a line a newer one replaces is left out and kept in `memory/archive.md`; and "Add only facts your owner stated, decisions they made, and lessons from their corrections in the chats below". Topic files only get lines added. [bundle]
- `memory/<topic>.md` is not loaded at start. [bundle]
- The home's AGENTS.md, which Orca writes, says: "SOUL.md says who you are and how you work. Change it only when your owner asks." and "MEMORY.md is your memory: one line per fact, details in memory/<topic>.md." [bundle] The injected Rules say nothing about editing SOUL.md after first run. [preamble]
- Nothing in Orca rewrites, merges or prunes SOUL.md or an automation's prompt. [bundle: no such pass found; absence, not a stated guarantee]
- The way to remove a line is `orca bot memory forget --fact "<its words>"`; a line taken out any other way comes back. [preamble]

## Files Orca owns

- The home's `AGENTS.md`, `CLAUDE.md` and `bot.json` are rewritten by Orca; edits to them are replaced. [transcript]

## Wakes

- Schedule (`--trigger`: preset, cron or RRULE). `--precheck` filters scheduled runs only; `automations run` and Run now skip it. A run the precheck stops is recorded in run history as `skipped_precheck` and nowhere else. [help, guide]
- `orca automations run <id>` starts a real run, not a preview. An event automation run this way gets its last event in the prompt but is not in any thread. [help, guide]
- Events (`--on`): only from connectors the owner connected to that bot (Slack, Linear, GitHub), from this computer's Google account (Gmail, Calendar), from a webhook (`webhook.call`), or from a Composio app through the bot's webhook. GitHub CI and merge events need Orca Cloud. `orca automations trigger-options --bot <name>` lists the events this bot can listen for (events only). Discord is not a connector. [help, guide]
- Wait (`--once`): runs once on the first matching event and is then removed. `--by` alone makes a one-time reminder. Without `--by`, a wait whose event never comes ends after 30 days without running. Without `--runs-in`, it runs in the chat that created it, or in the bot's Chat if that chat is closed. [help]
- Where a wait created by an already finished scheduled run fires is [unverified].
- Orca's Rules describe an ordinary wait as something asked for ("Tell me when X"), and also show a wait the bot decides on itself: "Watch a pull request yourself only when someone asks you to, or when you decide its follow-up is yours … Then make one wait for it". So a bot may create its own waits. [preamble]
- Mail: from another bot or session (`orchestration send --to bot:<name>`), a worker's report, or the owner's answer to an item. [preamble, guide]
- Look around: a scheduled read-only run that only adds suggestions to the owner's list; nothing starts until the owner presses Start. [preamble, bundle]
- A sleep or polling loop inside a conversation ends with it: "never your own scheduler (it stops when this session ends)". [preamble]

## What a run starts with

- A recurring automation's default `--runs-in new` is a new conversation with no history: it gets the automation prompt and, for events, the event block quoted as data. [help, guide]
- `--results-to` defaults to `chat` (the bot's Chat); automations started only by Slack, GitHub or Linear events default to `thread`. A wait reports to the chat or thread that created it. [help]
- A conversation handed over with `--to bot:<name> --chat new` started from that mail's body alone. [transcript; not in Orca's documents]

## Items and silence

- A Needs you item's `--ask`/`--option` sends the owner's answer back as mail and returns the item to In progress. [help: `bot item set`]
- With nothing to report, a run ends its final message with `NO_REPLY` and nobody is notified. [preamble]
- `bot item`, `bot work`, `bot memory` and `bot look-around` are not in the command list, but their `--help` works by full path. [help]
