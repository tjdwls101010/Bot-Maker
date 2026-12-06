# What a contrast run showed, and the edits made for it

Ten isolated headless runs designed bots from three tasks (a Discord catch-up bot with dated notices, an Obsidian vault gardener, and a workshop finder none of the authors had seen). Half had the previous version of SKILL.md in front of the task (arm B), half had `skill-maker.md` (arm K). A grader who did not know the arms scored each design. Scores: pass 0, partial 1, fail 2, summed over the runs of a task.

| Check | Discord K / B | Obsidian K / B | Workshop K / B |
|---|---|---|---|
| Wakes exist for the bot | 0 / 0 | 2 / 0 | 0 / 0 |
| A dated finding leads the run to decide its next look | 4 / 0 | n/a | 1 / 1 |
| Rails (numbered steps, invented thresholds) | 3 / 1 | 2 / 2 | 2 / 0 |
| Same rule on two surfaces | 3 / 3 | 3 / 4 | 2 / 2 |
| MEMORY.md seeded with history or listable state | 2 / 2 | 2 / 1 | 1 / 0 |
| Orca's own Tools or Rules restated in the bot's files | 2 / 2 | 1 / 3 | 1 / 1 |
| SOUL.md holds up for unattended runs | 1 / 1 | 0 / 0 | 1 / 0 |
| Factual errors about Orca | 1 / 0 | 4 / 0 | 2 / 0 |

Where arm B did not beat arm K, the grader's evidence was:

1. **Same rule on two surfaces (every task).** The automation prompt restated what SOUL.md already said: what to report, what to do on a partial read, when to end silently, which folder is off limits. One design also put the same boundary in SOUL.md and in a home file the bot reads. The old text said "Write each rule once, on the surface its reader actually reads", and in Boundary over rail, "SOUL.md and a run's prompt give what the work is for, what makes it finished and the facts the model could not know".
2. **Orca's Rules restated (Obsidian B).** SOUL.md repeated how to end silently (NO_REPLY), how to put a question to the owner with buttons, the one line to pass on when a sign-in fails, the default of handing code work to a worker, and one quoted "Orca's rule is that merging happens only when the owner asks". The old Live over copied said only that a copy "is a second version that goes wrong on its own. So a design names what to read, not what it said on design day."
3. **Dated finding (Workshop, both arms partial).** The design told the owner at once about a first-come registration that was open, but did not say whether that closed the finding or whether anything was left to look at before registration closed or the event took place.
4. **Bundled scripts (Obsidian B, both runs; K neither).** Each B design wrote a 365 to 436 line link-checking script into the bot's home, justified in the old text's own words ("mechanical work that goes the same way every run and that the bot would do slower or get wrong"). The run could not execute anything, so the code was never run; the grader found real bugs in both (a rename history collapsed to the first basename match, a partial result replacing the baseline). One K design declined a script for that reason: "it cannot be run here, so it would be unverified code."

## The edits (all now in SKILL.md)

- One home per rule, new last sentence: "An automation's run already has all of SOUL.md in front of it, so its prompt says what is particular to that wake, which work this is and what ends it, and leaves the standing rules where they are."
- Boundary over rail: "So what a run is given is what the work is for, what makes it finished and the facts the model could not know, each on the one surface that reaches the runs that need it, not a numbered procedure for getting there."
- Finding over calendar: "Often none is needed, and telling the owner now closes a finding only when nothing is left that a later look could change."
- Live over copied, rewritten: "Every run also has the current Tools and Rules in front of it, next to SOUL.md, so a line that repeats them (how a run stays silent, puts a question to the owner, reports a failed sign-in) adds nothing while it is right and misleads once it is not. SOUL.md says only where this bot goes beyond Orca's Rules or differs from them, and for state a design names what to read, not what it said on design day."
- Checker paragraph, new sentence: "The bot can write a script for itself in the run that needs one; one bundled into the home is code nobody has run, so a design relies on it only after it has been run against the real thing."
