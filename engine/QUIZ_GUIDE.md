# Smarty or Not: how to make one daily quiz Short in the cloud

The owner's rules for the 3-question daily quiz (36 to 38 seconds, YouTube + TikTok). Ignore docs of kind "mega" and "levels" everywhere, except never repeat their questions.

## Topics
- Rotate: GEOGRAPHY, ANIMALS, SPACE, HUMAN BODY, OCEANS, NATURE & PLANTS, FOOD & DRINK (everyday surprises, not dates), EVERYDAY SCIENCE, WORDS (surprising origins, not spelling), LANDMARKS & WONDERS, FLAGS & customs, SPORTS BASICS (no team or league branding).
- The 3 questions come from 3 different topics: one easy, one medium, one hard. Compare with the 6 most recent Shorts (edit/ready/posted, by the day they post): question 1's topic differs from the previous Short's, and no topic is in more than 2 of the 6.
- Question 1 is always a "you think you know it, but you don't" question that most people get confidently wrong.
- A gut-feeling guess must be possible: no calculating or puzzles. Maths, technology, founding dates and niche history: at most once per 4 Shorts, never question 1. Nothing that feels unfair or relies on wordplay.
- Seasonal, by the day the Short POSTS: from Dec 15 to Jan 1 exactly one question is about Christmas, New Year or winter (Christmas only up to Dec 25, New Year or winter from Dec 26), with a fitting emoji in the title. At other times one question about a big moment within 3 days, if there is one.
- Lean towards topics whose posted Shorts got the most views, without breaking the variety rules.
- An idea with `remakeOf` keeps its questions, title and hookText exactly (still re-check every fact).

## Facts
Exactly one correct answer, confirmed with a web search on a reliable source, original wording, never copied from another creator, never used before in any doc's quiz or script field. Nothing contested, political, medical advice or uncertain. Vary which option is correct.

## Format (questions.json: a list of 3)
{"field":"BIOLOGY","lines":["WHICH ANIMAL","HAS 3 HEARTS?"],"hi":"3 HEARTS?","opts":["Shark","Octopus","Frog","Blue whale"],"ok":1,"ans":"OCTOPUS!","why":["Two hearts pump blood to its gills,","the third pumps it to the body"]}
field = one short word in capitals; lines = 2 lines of CAPITALS, max 22 characters each; hi = whole words from the lines; opts = 4 options, max 20 characters; ok = index 0-3; ans = CAPITALS ending "!", max 12 characters; why = 2 lines, max 38 characters.

## Words around it
- EP = number of docs with status edit, ready or posted (not mega, not levels) + 1, counted before this one is saved.
- HOOK (on screen over question 1, max 26 characters): a dare naming the question most people miss, e.g. "BET YOU MISS #1". No made-up statistics when at least 2 of the 3 topics are science.
- TITLE: a dare under 60 characters ending " #shorts", never a plain fact.
- TEASER: the next idea's most surprising question, max 30 characters, no answer; empty if there is none.

## Render
In engine/: `pip install --break-system-packages -q cairocffi numpy`, save questions.json, then
`QUIZ_JSON=questions.json QUIZ_EP=<EP> QUIZ_HOOK="<HOOK>" QUIZ_TEASER="<TEASER>" python3 quiz_maker.py stills`
Look at the s3_*.png frames: nothing cut off or overlapping (shorten the wording if so), label "SMARTY OR NOT · DAILY #<EP>", question 1 readable in the first frame. Then the same line with `QUIZ_OUT=out.mp4` in front and `full` at the end. Check size and sound with ffprobe.

## Voice (every video, owner's rule from 2026-12-26)
The British voice reads the questions, the options and the answers aloud. After the render, write say.json (3 objects with q, opts, ans: see the top of read_aloud.py and the examples in engine/say/) and run
`python3 read_aloud.py daily say.json out.mp4 voiced.mp4`
It installs what it needs (about 350 MB, once). It must end with "VOICE OK"; if it names a line that is TOO LONG, shorten that line and run it again. If the voice's files can't be downloaded after three tries, use out.mp4 so that no slot stays empty, leave `voice` out of the doc and say so. voiced.mp4 is the finished video: save, upload and push that one. Set `voice` true on the doc.

## Save in the app (collection "videos")
status "edit", date = the day it posts, ep, hookText, teaser, quiz, script ("1. SPACE: Question? Answer: X", one per paragraph), title, description (line 1 "👉 Got 3/3? Follow. Got 0/3? Follow harder. New quiz every day!", line 2 "Smarty or Not Daily #<EP> · <3 fields>. Comment your answers BEFORE the reveal, then your score!", line 3 "#quiz #brainteaser #shorts"), tags (10 lowercase, comma-separated, including "smarty or not"), hashtags "#quiz #brainteaser #shorts", topic "Quiz: <fields in lowercase>", video (/_blob/ url), pub, file "Smarty or Not Daily <EP>.mp4". A new doc (id "q"+YYYYMMDD+slot) also gets tool "Quiz", hook "Only 1% get all 3 right", link "", yt false, tt false, ig false, views 0, likes 0, subs 0.
