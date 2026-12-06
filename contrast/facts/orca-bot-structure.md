# How an Orca bot is put together (verified against installed Orca 1.4.267)

These are facts about the machinery, checked in Orca's code and CLI help (the one inference is marked). They say what each part of a bot is and when the model running the bot sees it; they do not say what a good bot looks like.

## What every conversation of the bot starts with

Each conversation (a chat, a scheduled run, an event run, a wait, a Look-around run) is a fresh Claude Code session in the bot's home folder. It starts with Claude Code's own system prompt plus, appended by Orca: the bot's name, Orca's Tools and Rules, the whole of SOUL.md, and MEMORY.md. Orca launches Claude with the user, project and local setting sources, so Claude Code also loads, as it does anywhere, the owner's global `~/.claude/CLAUDE.md` (inferred from those setting sources), the home folder's `CLAUDE.md` (which Orca writes and points at its own `AGENTS.md`), and the skills in `~/.claude/skills` and in the home's `.claude/skills`.

- SOUL.md is the only text the owner and the bot write that every conversation reads whole, as standing instructions. A line there is weighed in a 3 a.m. scheduled run exactly as in a chat with the owner. Orca's only stated ranking: when SOUL.md changes mid-conversation, the change "ranks below the user's current request."
- MEMORY.md is loaded as "notes to consult, not instructions", and only its first 200 lines. A nightly tidy-up (no tools, about 3–8 a.m.) rewrites it toward about 60 lines, moving detail into `memory/<topic>.md` and retired lines into `memory/archive.md`. A line removed any way other than `orca bot memory forget` is put back at the end of the turn.
- `memory/<topic>.md` and every other file in the home are not loaded. A conversation reads them only when something it already has (SOUL.md, MEMORY.md, a prompt, a skill) points to them.
- `AGENTS.md`, `CLAUDE.md` and `bot.json` in the home are Orca's: edits are replaced. Orca's Tools and Rules change with Orca updates and reach running chats as `[Orca rules update]`.

## What wakes the bot

- A schedule (`--trigger`: presets, 5-field cron, RRULE). Needs no connector. A precheck command can skip a scheduled run.
- An event (`--on`), only from a connector the owner set up for this bot: Slack, Linear, GitHub and Google through Orca, other apps through the owner's Composio account. `orca automations trigger-options --bot <name>` lists what this bot can actually hear.
- A wait (`--once`): one run, on the first matching event or, with `--by <time>`, at that time; `--by` with no `--on` is a one-time reminder. It runs in the conversation that created it, with that conversation's history, or in the Home Chat if that conversation is gone by then. Any conversation of the bot except a Look-around run can create one, a scheduled run included, so the bot can set its own next look and let it lapse.
- Mail: the owner or another bot (`orchestration send --to bot:<name>`), a worker reporting back, the owner answering on an item.
- Look around: a scheduled read-only run (default weekdays, every 4 hours) whose only output is suggestions on the owner's Suggestions list. It cannot start work; the owner presses Start, which sends the suggestion's text to the bot.

Nothing else starts the bot. A sleep or polling loop inside a conversation stops when that conversation ends.

## What a run knows about why it woke

A scheduled or event run (`--runs-in new`, the default) is a new conversation with no chat history. It has SOUL.md, MEMORY.md, the automation's prompt (fixed when the automation was created or last edited), and for an event a block quoting the event as data. Whatever the run should know about this occasion beyond that, it reads from files, the repository, Items, or the services.

## Where the bot keeps work and asks the owner

- Items are the owner's view of what the bot is doing: one per deliverable or decision, with a "done means". Setting one to Needs you puts a question with choice buttons in front of the owner; the answer arrives later as mail and wakes the chat that owns the item. This is how a run with nobody there leaves a decision for later without stopping.
- A final message of only `NO_REPLY` tells nobody anything; a scheduled run with nothing worth saying ends that way.
- Code work goes to workers (separate agents in their own workspaces); their results come back as mail.
