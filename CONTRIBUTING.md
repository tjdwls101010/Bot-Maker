# Contributing to bot-maker

This repository holds one Claude Code skill, `bot-maker`, and the harness that checks it. The skill is a single Markdown file with no code, so a contribution is almost always a change to a sentence. Sentences are cheap to add and expensive to carry: every line is read by every model that opens the skill, and a line it did not need narrows how it designs. Please open an issue before adding a new judgment or a new section.

## 1. Layout

```
.claude/skills/bot-maker/
└── SKILL.md          the skill: what a bot is made of, eight judgments, done-criteria
contrast/             maintainer-only: blind contrast runs of the skill against a baseline
├── run.sh            first design: isolated headless Claude, one design per cell
├── evolve.py         corrected bot: an existing home takes the owner's corrections in turn, no skill loaded
├── blind.py          copies a label's designs to alias folders outside the repo
├── blind_evolve.py   the same for corrected-bot chains
├── tasks/            the design requests the cells receive
├── evolve/           the owner's corrections for the corrected-bot scene
├── vendor/           Orca's own documents, captured from the installed version
├── facts/            verified facts about Orca, each with its source
├── frame/            the baseline arm's text
└── audit/            grading prompts, schemas, past grades and review records
.claude/plans/        the plan the skill was built from, with the evidence for each judgment
```

The skill folder holds only what the running model reads. Anything a maintainer runs lives outside it.

## 2. What a change to SKILL.md has to pass

- **It changes what a designer does.** If a capable model would design the same bot without the sentence, the sentence stays out.
- **It is a principle with its reason, not a rail.** State the fact the model cannot see and why it matters; leave the action to the model unless a model given the fact has been seen going wrong.
- **Every statement about Orca has a source.** `orca <command> --help`, Orca's own guides (`orca skills get orca-cli --reference bots|automations`), or the text Orca puts in front of a bot conversation. Record the source in `contrast/facts/orca-facts.md`; a claim seen only in Orca's source tree, which runs ahead of releases, does not count.
- **It does not copy what Orca owns.** Flags, defaults and event names are read at the command; the skill keeps only what must shape a design before any command is typed.
- **It names no other Claude Code skill.** The skill has to work when it is the only one loaded.
- **Provenance stays out of the skill.** Which run showed a failure, and which model, belong in the commit message and the pull request.

## 3. Checking a change

`claude plugin validate --strict .claude/skills` must exit 0.

For anything beyond a typo, run the contrast (see `contrast/README.md` for what each file is and how to refresh `vendor/`):

```bash
ARMS="K B" TASKS="discord-deadline obsidian" REPS=2 contrast/run.sh <label>
python3 contrast/blind.py <label> /some/dir/outside/the/repo
```

Then have a grader that cannot see the arms answer `GRADING.md` (structure) and `DOMAIN.md` (how much of an expert's knowledge each design gives its bot) in that directory. Compare arms only within one round: `vendor/` and both texts change between rounds. Each cell is a headless Claude run and costs about a dollar.

A first design is only where a bot starts. To see what a design does to the bot's later changes, give its home the corrections and grade the chains blind as well:

```bash
python3 contrast/evolve.py <chain-label> --home contrast/runs/<cell>/work/home --automations contrast/runs/<cell>/work/automations.md --name <bot> --corrections contrast/evolve/corrections-discord.md
python3 contrast/blind_evolve.py /some/dir/outside/the/repo <chain-label>=contrast/evolve/corrections-discord.md [...]
```

`evolve.py --help` says what each run is given and what it cannot do. The scene loads no skill on purpose: it measures what the home itself makes the bot do.

Two things the harness taught that are easy to undo by accident:

- A read-only grader can still read anything on disk, so the blinded bundle must live outside the repository and the prompt must not mention the repository, `runs/` or the alias map.
- A hidden task loses its value once the skill has been edited after seeing its results. Write a new one before the next round.
- A sentence added after one round can cost another. The eighth judgment fixed thin domain knowledge and lengthened every `SOUL.md` by half; the owner then preferred the baseline. Measure what a change does to the rest, and prefer cutting to adding.
- Prescribing a passage every `SOUL.md` must carry was tried and withdrawn: it halved growth in a pilot, did not stop the behaviour it was meant to stop, and one bot rewrote it to widen its own authority.

A review by a model of another family, given the skill, the facts and the changed sentences, has caught errors every round here, including errors introduced by an earlier review. Agreement between reviewers is not evidence; check each finding against a source.

## 4. Pull requests

One reason per pull request. Commit messages and pull request titles are `<type>: <Korean title>` (`feat`, `fix`, `docs`, `chore`, …), and the body uses these sections in order: `## 무엇을 바꿨나`, `## 왜`, `## 영향` (omit if none), `## 검증`. Under `## 검증` write the commands you actually ran and what they printed; if you did not run something, say so. Pull requests are squash-merged, so the commit messages become the record of each decision and its rejected alternatives.
