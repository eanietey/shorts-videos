# Relationship psychology films (working name: The Unsaid)
A separate brand. Never mix with Smarty or Not or The Wiser Dark. The owner's master plan (2026-12-23) applies to every film.
- 62 to 70 s, 1080x1920, 30 fps. One topic, 3 to 6 insights, one payoff, then always: "Understand people. Understand yourself. Follow for more."
- Look: two recurring, good-looking adults drawn with real faces, hair and clothes (A: long auburn hair, coral dress; B: dark curls, short beard, blue jacket). Full bodies with real shoulders, waists, hips and hands, softly shaded; never stick-like, the glowing thread, hearts as light, gradient skies that change with the feeling, five lights counting the signs. Objects act out the feeling. Never copy another creator's drawings, words or layout.
- Words: warm, calm, a little mysterious. "often", "can", "tend to"; never "this proves". Real studies only, named on screen; say when something is an everyday observation. No diagnosis words, no tricks to manipulate people.
- First frame: the full promise readable, something already moving. Line two gives a reason to stay.
- Voice, music and effects: sound.py (own voice blend; everything else made from scratch).
- Music: five original tunes in tunes.py take turns by film number (001 = tune 1 Almost Said, 2 Second Glance, 3 Read at 2am, 4 Closer, 5 Quiet Kind, 006 = tune 1 again). "tune": 1-5 in a story overrides it. Never add outside songs.
- Make one: write stories/NNN.json, then `STORY=... python unsaid.py voice`, `stills`, look, fix, `full out.mp4`, `cover cover.png`. Work in a folder outside the repo. New scenes go in unsaid.py as `def name(c,u,t,at,d)` plus `SC["name"]` and `SKY["name"]`.
- Keep text and buttons between y 180 and 1520 so TikTok's own buttons do not cover them.
