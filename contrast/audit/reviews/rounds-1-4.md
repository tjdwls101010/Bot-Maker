# What an earlier three-model review found, and what was done

Two rounds came before you. Three reviewers (Claude, GPT, Gemini) reviewed the first draft independently and debated; then three fresh reviewers read the revised text and each also designed a bot from it. SKILL.md here is the text after both rounds. You saw neither; read these tables only after forming your own view of the text.

## Checked on the installed Orca by the author (treat as verified)

- `orca bot connectors --help`: "Run it from a bot's chat. GitHub and Linear act as the bot's owner (gh, orca linear); Slack is the bot itself (orca slack)."
- `orca automations show <id>` prints id, name, agent, enabled, "runs in", schedule/rrule, precheck and prompt; `--json` also has `resultsTo`.
- `orca automations runs [--id <automation-id>]` lists run history.
- On this machine a Claude Code bot's conversation records are at `~/.claude/projects/-Users-<user>--orca-bots-<name>/*.jsonl` for the home `/Users/<user>/.orca/bots/<name>` (each slash and dot becomes a dash), and the preamble in `vendor/orca-bot-system-prompt.md` was extracted from one. This is Claude Code's convention.
- Item mail "lands in the chat that owns item n … or the Home Chat once that chat is gone" (`vendor/orca-skills-reference-bots.md`, the "Mail about an item" row).
- Whether a standing permission in SOUL.md satisfies a Rule worded "only when your owner asks" is stated nowhere. One Rule does say "Unless SOUL.md says otherwise" (handing code work to a worker).
- `orca bot list --help`: "What each is for is the first paragraph of its SOUL.md."
- `orca automations create --help`: for a wait, "with --by and no --on it is a one-time reminder"; for a precheck, "exit code 0 continues, any other exit, error, or timeout skips the run".
- First-run instructions: "when the work should repeat, ask once in one line, and on yes create the automation" comes before "Then write SOUL.md".
- A skills folder inside a bot's home is not described in Orca's documents for the installed version.

## Findings and dispositions

| Finding | Disposition |
|---|---|
| "its files and skills" in the opening is unsupported | cut "and skills" |
| MEMORY.md row hid that the nightly tidy-up moves lines out of what is loaded | added |
| "a copy written into a file goes stale" repeated Live over copied | cut from the table |
| One row mixed files Orca rewrites with the injected Tools and Rules | split into two rows |
| Global CLAUDE.md row claimed more than its evidence (a Claude Code bot) | scoped to bots that run on Claude Code |
| `## Never` reason ("what they accepted") unsupported | replaced with "the delegation's starting scope" |
| Wait sentence implied every wait has a deadline | qualified; a wait with no deadline can end without running |
| Events: a matching event starts a run even for people who cannot ask the bot | added to the wakes paragraph, in the narrow form the source supports |
| "Four things wake a bot" ignored chat | "Besides someone talking to it" |
| "Order, depth and method … because it can change course cheaply": wrong reason, and clashed with "a preference the owner stated stays" | reason replaced with "the run sees the situation the design could only guess at"; "unless the owner has settled them" added; "in whatever form fits the work" replaced with "not a numbered procedure" |
| "A threshold with no source but the designer" ambiguous | rewritten: earns its place from something outside the designer; an invented one is a rail wherever it is filed |
| Name "Delegation that moves" ambiguous (all three agreed in debate) | renamed "Delegation is a starting scope" |
| `orca bot connectors` cannot be run from an outside session; identity differs between a reply where woken and service-native work | rewritten |
| A standing permission in SOUL.md may not lift one of Orca's per-action Rules | added, as an uncertainty to tell the owner |
| Delegation corrections were steered away only from "a new file", not from MEMORY.md | MEMORY.md named |
| Item sentence in Delegation repeated Orca's Rules | cut; the item-answer wake added to the surface table |
| "Which findings the owner wants followed up" invited an exhaustive list | rewritten as a boundary the bot can apply to a finding nobody listed |
| "Whatever the design leans on has to be a wake this bot has" restated the facts | cut |
| Old-system sentence misfiled under Finding over calendar and invited dropping state a recurring run still needs | moved to Working with the owner, with what a bot still does not keep |
| Live over copied implied CLI changes are sent into a running chat | rewritten around what Orca owns |
| "clearly better than the bot reading" gave no test for a checker or precheck | replaced with reach or same-every-run mechanical work; the precheck's silent skip tied to a failed read |
| "such as a commit message" assumed a git home | cut |
| Knowledge vs execution was a false binary and gave no place to look | rewritten; run history and conversation records named |
| "another bot on the same agent has nearly the same text" unsupported | cut |
| `~/.claude/projects/` path unscoped | scoped to Claude Code bots |
| "SOUL.md reads right as the first thing an unattended run sees" false and uncheckable | replaced with what SOUL.md must say for an unattended run |
| "each automation prompt" could gate prompts later runs write | "each automation prompt this design adds or changes" |
| Wake confirmation mixed availability, saved rule and delivery | rewritten; `--json` for the destination |

## Second round (fresh reviewers, each designed a bot from the text)

| Finding | Disposition |
|---|---|
| The wait sentence hid the time-only wait, so a bot with no event source looked unable to set its own next look and the designer fell back to a fixed calendar | added: given only a time, a wait is a one-time reminder |
| "Some [Rules] say they yield to SOUL.md" overstated one Rule | rewritten without a count |
| The first paragraph of SOUL.md is what `orca bot list` shows other bots | added to the SOUL.md row |
| "a deadline after tomorrow's briefing needs nothing new" treated any later wake as cover, and treated the reporting rhythm as the discovery rhythm | rewritten: a wake covers a finding when it comes while the owner can still act; looking and reporting are separate rhythms |
| "a matching event starts a run" promised a run per event; later events on the same thread can join a run in progress | rewritten as eligibility: whether an event counts does not depend on whether its cause could ask the bot |
| The wake-check criterion only fit event automations | rewritten per kind of wake; says which remain unobserved |
| First run can create an automation before the approved SOUL.md goes in | first-run paragraph now says what the first run does and that what it set up is checked against the design |
| "only when something points it there" overclaimed for home files | "nothing loads them: a run reads one when it is pointed there or goes looking" |
| Precheck sentence implied a precheck that fails loudly is safe; any non-zero exit, error or timeout skips the run | rewritten: its own failure or timeout counts as the decision to skip |
| `orca bot connectors` parenthetical sat on the wrong clause | moved to the per-service identity clause |
| Records path said only slashes become dashes | "each slash and dot" |

## Rejected, with the reason

| Proposal | Why not |
|---|---|
| Cut `orca skills get orca-cli --reference …` because it names a skill | It is a command of Orca's own CLI that prints Orca's guide; the reviewer who proposed the cut withdrew it in debate |
| Replace the first sentence of SOUL is for every run with "Every bot conversation pays for the whole SOUL.md" | The paragraph's test is authority (every run reads it as instructions), not cost; the fact was folded into the sentence that states the test instead |
| Cut the mail sentence from the wakes paragraph | Two of three kept it: without it an outside designer does not learn that mail is a wake |
| State as fact that standing delegation operates within Orca's Rules | Orca states no precedence either way; written as an uncertainty |
| Add to Finding over calendar that the Rules must be checked before a run sets a follow-up time from a finding | Delegation is a starting scope already says Orca's Rules bound a run and that a standing permission may not lift one; repeating it per mechanism would put one rule in two places. The Rules also show a wait the bot decides on itself (pull-request follow-up) |
