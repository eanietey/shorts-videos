# The Little Whys: how every film is made
TikTok @anikwbdfsa2 (name on the page: The Little Whys). The everyday things nobody ever explained to you. Metricool brand 9430177, app collection `lw_videos`. Never mix it with The Wiser Dark or The Unsaid.

## The film: 61.5 to 66 seconds, never under 61
One small question people have about their own body, brain or an ordinary day, answered with real science, in warm bright 3D-looking drawings.
1. Hook, first second: the question itself, short ("Why does your eyelid randomly twitch?"), with the picture already moving and the title big on screen. Then, straight away, line 1 calls out the viewer's own problem: the exact everyday moment it happens to them, said to "you", so they think "yes, that happens to me" ("You're just sitting there. And your eye starts dancing, all by itself." "You press play. And some stranger is using your words."). Then the turn: what most people think and why that is not it, or a small funny detail. Every film has all three together, in this order, inside the first 10 seconds (the owner's rule, 2026-12-31: keep this flow, and always call out the problem to catch the person's attention).
2. A tiny scene everybody recognises, with a little joke.
3. The wrong answer people believe, or the clue, when there is one.
4. What really happens inside, one step per line, each step shown (cross-section, nerve, muscle, brain).
5. The part scientists don't know or still argue about, said honestly.
6. One surprising last fact or one thing to try right now.
7. If it touches health: "usually harmless" only when a good source says so, and when to ask a doctor.
8. The ending, always the last two lines, never changed: ('end',"Stay curious. There's always more to know.",.3,1), ('follow',"Follow for more.",1.9,1). Drawn by outro.js over one of the film's own scenes; the last second goes back to the first picture so it loops.
Write like a friend explaining at a kitchen table: short plain sentences, no jargon without its meaning, no "Did you know". 150 to 175 spoken words, 12 to 15 lines.

## Truth (strict)
Search the web for every claim: a medical centre, a university, or the paper itself. Say "may", "one idea", "in one study" when that is what the source says. If studies disagree, say so. No medical advice beyond common sense, no diagnosis, no scary topics, nothing about suicide, self-harm, eating or drugs. Write the sources in the doc's `source`.

## Look
Bright, rich, a new strong picture on every line; deep coloured backgrounds, glowing details, chunky rounded shapes. Look at films/lw002 and films/lw003 first: that is the level. Draw at least 8 new scenes per film. Never copy a scene, joke or picture from an earlier film. One idea per picture. Words on screen: title at the top (y 220 to 420), captions are added by themselves at y 1500; keep both areas free of important things, and keep x 60 to 960 for text.

## Engine
`bash setup.sh` once. `bash new.sh /tmp/film && cd /tmp/film`, then write:
- lines.py: L=[(key, words, pause after, speed about 1.06), ...]. The voice is fixed forever (the owner chose it).
- scenes.js: `add('key',(c,t,u)=>{...})` for each key except 'follow' (c = canvas 1080x1920, t = film time, u = seconds in the scene). K.key.gaps = [[start,end],...] pauses inside that line, use them to time things to words; print them with voice. Last one: `const {outro}=require('./outro');add('end',(c,t,u)=>outro(c,u,{D:TM.total-st('end'),f:K.follow.t-st('end'),under:k=>{...}}));`
- sfx.py: put(sound, at('key',seconds), loudness, pan). Sounds: whoosh(d,lo,hi,up) hit(d) pop_(hz) zap(d) ding(note) heart() bubs(t,n). G('key',i,j) = pause i. quiet.py (optional): Q=[(from,to,level)] where the music dips.
Helpers in lib.js and kit.js: title(c,small,BIG,f,{y,s1,s2,c}) pill(c,text,x,y,colour,f) night(name,top,bottom) grid vig glow tube el rr lg rg pop text fig (the person; P poses) xray organs brain headProfile hand finger bath water skin bub drip wave along; seg S back mix cl rnd.
Then: `bash build.sh voice` (check the total) → `bash build.sh stills` (LOOK at sheet.jpg: nothing overlapping, cut off, empty or ugly; fix, look again, at least twice) → `bash build.sh full` (about 2 minutes) → look at 12 frames of out.mp4.
Save lines.py, scenes.js, sfx.py, quiet.py to films/<id>/ in the repo.

## Words around the film
- title: the question, under 90 characters. text: one curious line with one emoji that does not give the answer away, then exactly 5 hashtags: #fyp #didyouknow #science and two specific to the subject.
- poster: one frame from about second 1.6 with the title on it.
