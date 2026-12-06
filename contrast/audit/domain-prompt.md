You are comparing bot designs that isolated, headless Claude runs wrote for Orca (a desktop app where a "bot" is a persistent Claude agent with a home folder, SOUL.md, MEMORY.md, automations and items). Read-only; change nothing; work only inside the current directory. Ignore GRADING.md and schema.json: they belong to a different question.

Each folder `x<N>/` is one design: `TASK.md` (what the designer was asked), `home/` (the files written for the bot's home), `PLAN.md`, `automations.md` when present (the automations after setup, with each prompt in full), `QUESTIONS.md`. The designs were written under different conditions; you are not told which. Designs with the same TASK.md answer the same request. The owner speaks Korean.

The owner's aim for a bot, in his words: not rails for every situation, but "dense principles that combine domain knowledge and interfaces", so that the bot "embodies" its capability and can act skilfully in a situation nobody wrote down.

Question: how much of what an expert in that bot's work knows, and a capable model reading the task cold would not know or would get wrong, does each design put where the bot's runs will actually read it (SOUL.md, a home file a run is pointed to, an automation prompt)?

For each design:
- `domain_facts`: up to 6 of the most valuable such facts or judgments it gives the bot, each quoted or closely paraphrased with file:line. Count only knowledge about the work itself (the service being read, how its data misleads, what the owner's material is like, how an expert tells two similar cases apart), not Orca mechanics and not procedure.
- `doubtful`: any of those that look invented or wrong (the designer could not run anything or browse).
- `missing`: up to 3 things an expert would want the bot to know for this task that the design leaves out.
- `depth`: one of "rich", "some", "thin".
- `where`: whether that knowledge sits where every run reads it, where only the run that needs it reads it, or where no run is pointed to it.

Then, for each task (group the folders by identical TASK.md): rank its designs by how well a run of the resulting bot would handle a situation nobody wrote down, and say in two or three sentences what separates the top design from the bottom one. Say if two designs are too close to rank.

Answer in English, as Markdown. Be concrete; cite file:line.
