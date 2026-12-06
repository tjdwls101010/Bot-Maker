# What a second contrast run showed, and the edit made for it

Ten isolated headless runs designed bots from three tasks (a Discord catch-up bot with dated notices, an Obsidian vault gardener, and a public-data API triage bot none of the authors had seen). Half had the previous version of SKILL.md in front of the task (arm B), half had `skill-maker.md` (arm K). Graders did not know the arms.

On structure, B was level with or ahead of K: wakes that exist, a run deciding its next look from a dated finding, fewer numbered procedures and invented thresholds, fewer factual errors about Orca, fewer rules written on two surfaces, no unrun scripts bundled.

A second blind comparison asked a different question: how much of what an expert in the bot's work knows, and a model reading the task cold would not, does each design put where the bot's runs read it?

| Task | K designs | B designs | Blind ranking |
|---|---|---|---|
| Discord | rich, rich | thin, thin | K > K > B > B |
| Obsidian | rich, rich | some, thin | K > K > B > B |
| API triage | rich | some | K > B |

What the grader said separated them:
- Discord: the K designs "equip a fresh run to understand a deadline hidden in a poster, changed in a reply, or expressed in another time zone" (Discord's timestamp markup, a native poll's own expiry differing from the prose, relative dates resolved from the posting day). A B design "recognizes that deadlines change but gives a run little help finding one outside ordinary message text".
- Obsidian: a K design "gives the better basis for deciding whether an unfamiliar finding is damage at all"; with a B design "a fresh run has to supply its own test for whether a link is broken or a file is unused".
- API triage: the K design "gives a run a way to reason through a previously unseen incident by locating the emitter, checking the true error time, and recognizing misleading response bodies"; the B design "improves the verdict categories and handles unreadable notices and later rechecks explicitly, but supplies less evidence for choosing a verdict".

So the previous SKILL.md produced bots that were better arranged and knew less. `skill-maker.md` opens with "A skill earns its place by carrying the difference between what a capable model does by default and what an expert in the work would do, together with the reasons behind that difference", and under Principle over rail says to "write what the model cannot see, however specific". The previous SKILL.md had only, in its opening, "A bot given the reasons and the real shape of its work reaches its owner's judgment in a situation nobody wrote down", and in Boundary over rail "the facts the model could not know".

## The edit (now in SKILL.md)

A new first judgment, and the count changed from seven to eight:

"- **Expertise over instructions.** What makes a bot good at its work is what an expert in that work knows and a model meeting it cold gets wrong: how the material misleads, what tells two similar cases apart, where this owner's material departs from the usual, each with its reason. A design that settles wakes and boundaries and leaves this out gives the bot nothing to judge with in the situation nobody wrote down. Draw it from the owner and from the real material (the service itself, the files, what earlier runs got wrong) rather than from what such work is usually like, and mark what you could not check as a guess for the owner to confirm, because every run follows a confident wrong fact in SOUL.md. It lives where the runs that need it read it: in SOUL.md when every run leans on it, in a home file a run is pointed to when only one kind of work does."

Also added to the paragraph on what the home keeps: "…and MEMORY.md is no exception: seeded with when the bot was made or how it is scheduled, it starts stale."
