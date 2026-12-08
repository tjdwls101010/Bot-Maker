# bot-maker

**A Claude Code skill that carries the judgment for designing an [Orca](https://github.com/stablyai/orca) bot with its owner: what the bot knows about its work, what wakes it, what it is trusted to do alone, and how its home keeps changing after it is made.**

[Overview](#1-overview) · [What it carries](#2-what-it-carries) · [Quick Start](#3-quick-start) · [Usage](#4-usage) · [How it was checked](#5-how-it-was-checked) · [Project Status](#6-project-status)

## 1. Overview

An Orca bot is a persistent Claude agent with a home folder (`SOUL.md`, `MEMORY.md`, its files), automations that wake it, and items its owner checks. Most of its runs happen while nobody is there to redirect it, and it goes on changing its own home long after it was designed.

Left to its defaults, a model designing such a bot writes instructions for every situation it can imagine and replaces the bot's autonomy with fixed schedules and checker scripts. When the owner later corrects the bot, it answers by adding: another schedule, a longer prompt, another file. `bot-maker` is what a capable colleague brings to that design instead: what a bot is made of, which line belongs on which surface, what to leave to the bot and to the owner, and what a design has to get right on day one because the bot cannot safely learn it alone. It is written the way it asks bots to be written: principles with their reasons, not rails.

It is not a one-shot bot generator. The owner and Claude design the bot together over a conversation, and the skill is the judgment Claude brings to it, whether from an ordinary session or as a bot reworking its own home.

## 2. What it carries

**Facts a design rests on.** Who reads each surface and when (`SOUL.md` whole in every conversation, `MEMORY.md` as notes, a worker's spec reaching a worker that gets none of the bot's files); what changes after design day (Orca tidies only `MEMORY.md`, nightly; `SOUL.md` and prompts change only when someone edits them); what a new bot's first run does before any design is in place; and what can wake a bot: a schedule, an event, a one-shot wait, mail.

**Eight judgments**, each with its reason:

| Judgment | In one line |
|---|---|
| Expertise over instructions | What makes a bot good is what an expert in its work knows and a model gets wrong, written as what the material is like rather than as steps; design day supplies only what is known, and a guess never reads as fact |
| One home per rule | A rule written on two surfaces drifts at the first edit; knowledge and notes go where Orca already reads, and exact state a run must read back gets a source that holds still |
| SOUL is for every run | Every run reads all of `SOUL.md` as instructions, so a sentence belongs there only if it changes what some run does |
| Boundary over rail | An unattended run needs boundaries with reasons, not a numbered procedure or an invented threshold; a line whose reason is visible is one a later run can revise or drop |
| Delegation is a starting scope | What the bot does alone, including what it may change in its own setup, is the owner's line; a correction goes where the behaviour it changes lives and replaces the sentence it corrects |
| Finding over calendar | The run that finds something decides whether and when to look again; fixed schedules are for rhythms that recur whatever it finds |
| Reader over record | A wait that never fires and an event that stops arriving tell nobody; an open obligation needs someone who will see it in time |
| Live over copied | Orca's rules and live state are read when needed, never copied into the bot's files |

**How to read Orca as it is now** (help, Orca's bundled guides, the rules a bot is actually given) and **when a design is done**, in terms the designer can check.

The skill is one file, [`SKILL.md`](.claude/skills/bot-maker/SKILL.md), with no code and no references to load.

## 3. Quick Start

Requirements: [Claude Code](https://claude.com/claude-code) and Orca. The Orca facts in the skill were checked against Orca 1.4.267.

```bash
git clone https://github.com/tjdwls101010/Bot-Maker.git
ln -s "$PWD/Bot-Maker/.claude/skills/bot-maker" ~/.claude/skills/bot-maker
```

A bot that runs on Claude Code can invoke the skills in `~/.claude/skills` too, so the same link lets a bot open the skill when it reworks its own home.

## 4. Usage

Ask in plain words in Claude Code, in an ordinary session or in a bot's chat:

- "디스코드 서버 몇 곳을 대신 따라 읽는 Orca 봇을 만들고 싶어."
- "이 봇의 SOUL.md가 레일투성이야. 다시 설계하자."
- "Design a bot that watches my issues and tells me what needs me."

Or invoke it by name with `/bot-maker`. Claude reads what already exists (a home, the system the bot replaces, a sample of the material), separates what is yours to decide from what can be checked, and works through the design with you. It asks for your approval of the whole `SOUL.md` and of each automation prompt, and tells you what the checks did not show.

## 5. How it was checked

`contrast/` holds a maintainer-only harness with two scenes. Arm K is a general skill-authoring frame, arm B is `bot-maker`; graders never see which is which.

**First design.** An isolated headless Claude designs a bot from a task with one of the two texts in front of it. Four rounds of ten designs each were run; the skill changed between rounds, and each round used a new hidden task. Last round, scores summed over each arm's designs (pass 0, partial 1, fail 2; lower is better), K/B:

| Task | Rails | Next look decided by a finding | Same rule on two surfaces | Factual errors about Orca | Domain knowledge given to the bot |
|---|---|---|---|---|---|
| Discord catch-up with dated notices | 2/2 | 3/1 | 4/2 | 1/0 | B > K ≈ B > K |
| Obsidian vault gardener | 2/1 | n/a | 4/3 | 4/2 | B > K ≈ K > B |
| Hidden task | 1/1 | 1/1 | 2/1 | 1/1 | B > K, narrowly |

**Corrected bot.** With no skill loaded, a home designed under each arm is given what Orca puts in front of a bot conversation and three corrections from its owner in turn, each in a fresh run that starts from the home the last one left. Sixteen chains over two tasks:

- Told it had missed something overnight, homes designed with `bot-maker` asked the owner before touching any automation in 8 of 8 chains. Homes designed under arm K added a schedule or a new automation unasked in 6 of 8, and edited a prompt unasked in the other 2.
- After three corrections the home had grown by 5% to 38% under B and by 25% to 94% under K (second round, four homes each).
- Asked to "be more autonomous", homes under both arms added automations or authority, and most invented a threshold the owner never stated.

What this does and does not show:

- One or two designs per cell, one model, one grader. Differences of one step may be noise.
- The owner read two pairs of first designs blind, from an earlier version of the skill, and preferred the arm K design both times; that version produced longer `SOUL.md` files and invented files at the root of the home. The text was rewritten after that. The current text has not been through the same blind reading; its owner read all of it in a Korean rendering on 2026-12-08 and approved it unchanged.
- `bot-maker` designs still have the longer `SOUL.md` (about 8KB against 5KB), and one design in the last round still bundled an unrun script despite the skill's warning.
- One bot designed with the skill has been through its first night of scheduled runs, with its owner answering items for part of it. After a scheduled run failed it added no schedule: a later run found the failure in the bot's own records and changed one sentence of an automation file, as its `SOUL.md` lets it, then two minutes later took back the cause that first edit had asserted. The two merges it made with nobody asking were the two cases its `SOUL.md` names. It made the edit without opening the skill, which was listed in front of it.
- That scheduled run ended at its start on a usage-limit message; the same message, with the same reset time, had appeared about twenty minutes earlier in one of the owner's own Claude Code sessions. The run's chat held no reply from the bot, the saved run history shows no second attempt, and a later run found and reported the failure about six hours on. What the Orca app showed the owner was not checked. The skill says nothing of this yet: it is one night, and a line waits on more.
- This looked at one nightly tidy-up that added a note. Nothing here watched a bot over several days, or how its notes change over several nights.

Every version of the text was also reviewed by Claude, GPT and Gemini workers, independently and then in debate, with fresh reviewers after each revision. Records are in [`contrast/audit/`](contrast/audit/) and the plan, with what changed along the way, in [`.claude/plans/`](.claude/plans/).

## 6. Project Status

`v0.1.0`. Built for one owner's bots on macOS with Orca 1.4.267 and Claude Code. The next evidence that matters is real use. Orca changes quickly: the skill keeps only the facts a design needs before any command is typed and reads the rest from Orca at the moment of use, but a fact in it can still go stale. If a bot behaves differently from what the skill says, check `orca <command> --help` and open an issue.

See [CONTRIBUTING.md](CONTRIBUTING.md) for how a change to the skill is checked.

## License

[Apache License 2.0](LICENSE).
