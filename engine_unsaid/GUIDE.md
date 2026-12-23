# The Unsaid: how every film is made
TikTok @theunsaid836. Short animated films about relationships and what people feel but don't say. Metricool slot 9195284, app collection `un_videos`.
A separate brand: never mix it with Smarty or Not or The Wiser Dark. The owner's master plan (2026-12-23) applies to every film.

## The film: 63 to 69 seconds, never under 62 (TikTok only pays over one minute)
1. Hook, line 0, spoken in the first second: the exact promise of the video, numbered when it is a list ("Five signs someone misses you, but won't say it."). It is also the title on screen (`hook`: three short rows).
2. Line 1: one reason to stay to the end, true for this film ("The fourth one is easy to mistake for nothing.").
3. Optional 3 second scene that names a feeling people recognise.
4. Four or five insights (`n`: 1, 2, 3...). Each: name it in under 9 words, show it in one concrete everyday moment, then one line that makes people send it to a friend ("It was never about the egg.").
5. Payoff scene: honest and warm. One sign proves nothing, or what to do with it. End on one small brave action or one new way to see it.
6. The signature, always the last scene, never changed: "Understand people. Understand yourself. Follow for more." (`type` sign, copy it from any story).
About 170 to 190 spoken words, 7 to 9 scenes. Short sentences, concrete things (a phone, a chair, a cup, a charger). Warm, calm, a little mysterious.

## Truth and care (strict)
- "often", "can", "tends to". Never "this proves", never "always". Never invent a study, a number or an expert.
- At least one real study per film, checked on the web first (the abstract or a university page). `src` on that scene shows authors and year on screen. Say only what it found, in modest words. What is only an everyday observation must not sound like research.
- Never teach tricks to manipulate, test, follow or check up on someone. Never treat jealousy or control as love. No diagnosis words (narcissist, toxic, avoidant, bipolar). No revenge, no "make them regret". No sex, nothing about minors. No self-harm, suicide, abuse or violence as a topic. Nobody is told to leave or stay.
- Signs work for any gender. Say "someone", "they". Never copy another creator's script, list, characters or layout; learn topics only.

## Look
- Two recurring people: A (long auburn hair, coral dress) and B (dark curls, short beard, blue jacket); F is A's friend (black hair, green dress); G(i) are grey strangers. Real bodies and faces, never stick-like. Never redesign them.
- The glowing gold thread between hearts, hearts as light, a dusk gradient per scene that fits the feeling, five lights counting the signs. Objects act out the feeling.
- First frame: the whole promise readable, faces visible, something already moving.
- Text and buttons between y 180 and 1520. Captions sit at y 372 and 472: keep pictures below y 520.

## Engine
`git clone --depth 1 https://github.com/eanietey/shorts-videos && cd shorts-videos/engine_unsaid && bash setup.sh` (about 1 minute). Then `mkdir /tmp/film && cd /tmp/film`, `export STORY=<engine>/stories/NNN_name.json`, and with `<engine>/v/bin/python <engine>/unsaid.py`:
1. `voice` makes narration, music and effects and prints the length. Under 62.5 s: add a line that is worth hearing; over 69 s: cut one. Never stretch pauses.
2. `stills` (one picture per caption) or `stills 0 1 2 ...` writes sheet.jpg. LOOK at it: at least two rounds, and always 0, 1 and 2 seconds, and the middle and end of every scene.
3. `full out.mp4` renders in about 4 to 5 minutes (foreground, 600000 ms timeout). 4. `cover cover.png 1.9`.
story: {"title","speed":1.09,"hook":["row","row","gold row"],"scenes":[{"type","n","src","sfx":[[line, seconds, kind, loudness]],"lines":[{"t":"spoken","cap":["row one","row *two*"],"pause":.3}]}]}
- `cap` holds exactly the words of `t`, in rows of at most about 24 characters; *gold* on one or two words, each with its own stars, punctuation inside the stars; ’ not '. Lines 0 of the hook scene and the whole sign scene have an empty cap.
- pause .30 inside a scene, .40 at its end, sign scene .17, .24, 1.0. The payoff scene must be the last before sign.
- sfx kinds: pop, low, chime, thump, knock, whoosh, tick; loudness .04 to .15. No effect without a meaning.
- The voice is fixed (the owner approved it at speed 1.09). Never change it. Never use a paid generator or outside music.
- Music takes turns by film number by itself (001 Almost Said, 002 Second Glance, 003 Read at 2am, 004 Closer, 005 Quiet Kind, 006 = the first again). "tune": 1-5 overrides it when the feeling needs it.

## Pictures
Ready scenes and what happens on which line (0 = first line of the scene): unsaid.py: hook, leak (heart behind bricks), gaze, near (chairs), mirror (cups), words (question, lantern), wall, crowd. scenes_b.py: h_miss, typing (type 0, delete 1, send 2), sends (1 items, 2 bubble), photo, asks, watch, reason, hello, h_quiet, chatdrop, pillars, edit, waiting, misread, door, h_attr, aura, phonedown, posture, slowsmile, kind, calm, choose, h_friend, textfirst, soon, news, past, lonely, water.
Every film must feel new: **at least five of its scenes must be newly drawn for that film**, including the hook scene, and never more than two scenes that appeared in the last five films. TikTok does not push or pay for videos that look like copies of each other.
New scenes go in custom.py in the film folder: `def name(c,u,t,at,d): ...` then `SC["name"]=name; SKY["name"]=(top,middle,bottom)` (c = cairo context 1080x1920; u = seconds in the scene; t = film time; at(i) = start of its line i; write times as if the voice were a little slower, the engine speeds them up). Read scenes_b.py first and copy its habits. Helpers: P_(c,x,height,A or B or F or G(i),t, look, lookv, smile, brow, blush, tilt, lean, sit, shade, glowh, hl/hr = hand positions in body heights from the shoulder, bl/br = which way the elbow bends, **hold_r/**hold_l) with GY = the ground; sp (small phone), big (big phone, body(w,h)), msg, bubble, dots, cloudt, polaroid with memory, bench, table, cup, chairs, moon, thread, heart, glow, floor, rr, txt, mix, ss (smooth step), back (pop).
Good things to draw next: an umbrella given away, two trains, a lift, a kitchen at night, a suitcase, a bus stop, a dance floor, a seesaw, a lighthouse, a bridge being built plank by plank, footprints, a key, a candle shared, a swing, a long table, a mirror, a plant, a map, a puzzle, a record player, a window across the street. Never heights with someone at the edge, blades or pills.
After the film: save story as stories/NNN_name.json and custom.py as stories/NNN_name.custom.py, and commit both with the video.

## Words around the film
- title: the promise, under 70 characters, sentence case, no emoji, no hashtag.
- text (the TikTok caption): one line that makes people curious or smile, one easy question to answer in the comments, then "Follow for more." and on a new line exactly five hashtags: #psychology #relationships, two about this film's topic, #fyp.
