# You Started It: how every film is made
TikTok @kwakungnmxf (name on the page: You Started It. Bio: No, YOU started it. 🥊). Short animated comedy about one couple who fight about everything small and love each other anyway. Metricool brand 9496012, app collection `ys_videos`. Never mix it with The Wiser Dark, The Unsaid or The Little Whys.
The owner (Idan) on 2026-12-31: "make the same posting system as the little whys": two films a day, 11:00 AM and 5:00 PM New York time, both made the evening before, once the 5 PM video is out, and queued by themselves ("once a day's vids goes, prepare for the next day"). You are the last check, so be strict: a film that isn't funny does not go out.

## The film: 62 to 68 seconds, never under 62 (TikTok needs over a minute), filled with jokes, never padding
1. Hook, first second: the fight is ALREADY happening. A line every couple has said, out loud, with a big Anton title that makes people need the answer. No slow intro, no scene setting, no "Meet...". Real examples: "HER LAST WORDS BEFORE THE CRASH" over two pilots falling out of the sky because she said "anything"; "New year. No more fighting." / "I don't fight. You fight." with a clock counting to 11 SECONDS.
2. By second 3 something goes wrong on screen (a stamp, a smash, an alarm, a counter hitting zero). Then go back and tell it.
3. One small true argument, blown up to a ridiculous size: told as a crash investigation, a court case, a nature documentary, a hostage talk, a museum tour, a sports final, a weather warning, a heist, an exam, a product recall... Pick a frame that fits THIS fight. Never use the same frame, hook type, joke or ending line twice; look at films/ and at the docs already posted.
4. Something new on screen every 2 to 3 seconds, 7 to 10 different scenes, and the joke gets bigger each time. At least one thing nobody saw coming near second 40 to 50 (the evidence was there all along, she was right, he kept the receipt).
5. Last line: one people send to their partner, and it runs back into the first picture so it loops. The words differ every time.
- EVERY FILM STANDS ON ITS OWN. No fixed ending, no signature, no running extra (no boxing bit unless this story is about boxing). Put in only what makes THIS film better (the owner's rule, he was firm about it).

## The writing
Smart-mouthed, both of them, and equally wrong: she is quick and never lets go, he is confident and always caught. Short lines, 2 to 9 words. Comebacks, not insults: funny because it is true in every home. 150 to 185 spoken words, 30 to 42 lines. Warm underneath: you can tell they like each other. Read it aloud: if a line isn't a laugh, a set-up or a turn, cut it.
Never: threats, hitting in anger, cheating, jealousy or checking phones, insults about looks or weight, money worries, exes, drinking, sex, politics, religion, brands, celebrities, real songs or film lines, jokes that make only one of them look stupid, "women are / men are".

## The people and voices (fixed)
Him: bearded, teal top with a white stripe. Her: top bun, gold hoops, pink top. kit.js draws them in any outfit: day, pilot, court, date, bed, hats 'pilot' 'court' 'bed' 'party'. Dress them for the story; draw a new outfit or prop when the story needs it. Narrator: soft American woman, dry and calm, like a documentary (the contrast is the joke).

## Look
2D, lively, rich flat colours, a different strong background for every scene, chunky props with jokes written on them (labels, signs, gauges, stamps, lists). Always moving: breathing, blinking, shaking on hits, things popping in. Look at frames of films/ysi001 and films/ysi002: that is the level. Draw at least 6 new scenes or props per film. Never reuse a scene or joke.
Captions draw themselves at y 340 to 500 with a HIM / HER tag; keep that area free, and keep x 60 to 960 for text. In the hook, call cap(c,t,1275) to move the caption down under the big title.

## Engine
`bash setup.sh` once (shares voice and canvas with engine_whys). `bash new.sh /tmp/film && cd /tmp/film`, then write:
- lines.py: L=[(key, who, words, pause after, speed, radio sound 0/1, [caption when it differs, '' = none]), ...]. who: N narrator, M him, W her, A machine voice. A comma in the words makes a small pause.
- scenes.js: `add(at('key',-.12),(c,t,u)=>{...;grain(c);cap(c,t)})` in order; c = canvas 1080x1920, t = film time, u = seconds in the scene. First one is add(0,...).
- sfx.py: music and sounds, timed with a('key',seconds) and e('key',seconds) = start and end of a line. Helpers: put(sound,time,loudness,pan), groove(t0,t1,beat,chords,melody,loudness), pluck bass hat_ kick; sounds: whoosh(d) click() squelch() chime(note,d) buzz() blip(hz) thud(d) stampS() crunch() boing(d) punchS() bell(d) pop_(d) flip(). Put the laugh points on a sound. Music stops for a beat before the biggest joke.
Helpers in kit.js: person and P2(c,'M'|'W',x,y,size,{t,out,hat,mouth:'smile|side|sad|flat|wave|yell|chew',look,lookv,lid,brow,quirk,big,tilt,arms:[[side,elbowX,elbowY,handX,handY,gloveColour,turn,pointing]]}) bigT title stamp boom shake shk conf fw sign bgS strip gauge plane cockpit food heart rr el lg ST F LW path tx pop once(name,draw) for still backgrounds; at en sp(key,t)=is this line being said; K.key.gaps and K.key.g = pauses inside a line; S seg back out mix cl rnd.
Then: `bash build.sh voice` (TOTAL must be 62 to 68) → `bash build.sh stills` (LOOK at sheet.jpg and at 4 or 5 full-size pictures in s/: nothing overlapping, cut off, empty or ugly, no head or hat under the caption; fix, look again, at least twice) → `bash build.sh full` (about 1 minute) → look at frames.jpg.
Save lines.py, scenes.js, sfx.py to films/<id>/ in the repo.

## Words around the film
- title: the hook as a headline, under 90 characters. text: one or two short funny lines with one emoji, "Send this to ..." that fits the story, a question people can answer in one word or with a side to pick, then exactly 5 hashtags (TikTok allows no more): #girlfriendsbelike #couplecomedy #relationshiphumor #couplesoftiktok plus ONE about this video's own situation, the tag a woman living that moment would search or follow (getting ready late: #gettingready; stealing his hoodie: #boyfriendhoodie; he is sick: #manflu). Search the web to check that the situation tag is really used; never invent one. The owner (2026-12-31): add ones that reach women, do not remove the old ones, and match the situation. Say the situation in the sentence too, in words people search for. The owner wants these videos to land mostly on women's For You pages (2026-12-31), so word the caption so that a woman sends it to her boyfriend, husband or best friend.
- poster: one frame from about second 1 with the big title on it.

## App look
Deez Space: a fight arena at night. Black, one glowing ring, his corner blue, hers red. The owner's style is dark, cinematic and glowing; he rejected a bright comic book version. Never another channel's format. Source: app/.
