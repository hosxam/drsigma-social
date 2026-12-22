# How to write a DrSigma video script

You write narrations (and short storyboards) for 40 to 50 second pixel-art medical videos: posted on Instagram, TikTok, YouTube and Facebook, and later a card inside the matching lesson. Listeners: medical interns and curious normal people. FIRST read `scripts7.py`, `scripts_b2.py` and `scripts_b3.py` in /home/claude/px completely: the owner loves these. Match that voice exactly. Then read `STORY2.md` for the storyboard style.

## The voice
- A calm, warm senior doctor telling a friend one surprising thing. Short spoken sentences. Plain words first, the medical name once, after we already understand it. Dry humour is fine, slang is not.
- 145 to 170 words. Never over 172 (it must fit 45 seconds).
- Line 1 is the hook: one concrete person or object, one contradiction, ends in a question (or a flat statement that begs one). Improve the hook idea you are given if you can.
- Then: go inside, the mechanism step by step (this is the heart: something physical happens that can be SEEN), the consequence, the tempting wrong answer knocked down, the rule (what to do), and a last line that echoes the first line so the video loops.
- One idea per video. Leave out anything that does not serve it. No lists of side facts.
- Vary it: not every script may use "So don't...", "Look inside", "Now watch". No two of your scripts may open or close the same way. Change who the patient is (age, sex, place), and what the metaphor is.
- Written for a speech engine: digits as words ("three point two", "twenty eight weeks"), abbreviations with dots if spelled out ("R.H.", "D.K.A.", "C.T."), avoid brackets, slashes, symbols, semicolons and words that are hard to say; commas and full stops make the pauses. No em dashes or en dashes anywhere.
- No website, no "follow", no "in this video", no drama about death for its own sake. No real people, no patient identities. Sensitive topics (suicide, abuse, sexual health, psychiatry) are told with respect; for suicide and self-harm never describe a method, and end on what helps.

## Accuracy (absolute)
- Every medical claim must be in the lesson file you are given (its [FACT]/[TRAP]/[CONTRAST] lines), or be basic physiology any textbook states. The lesson already follows UAE guidance first: when it gives a UAE number, use that one. If you need a claim the lesson does not carry, check it with WebSearch/WebFetch against a guideline or MSD Manual, CDC, NHS, NICE, WHO (never Wikipedia, WikEM, blogs) and note the source; otherwise leave it out.
- No invented numbers or statistics. No absolute words ("always", "never") unless the lesson supports them. A simplification must still be true to a specialist.
- If the hook idea or the rule you were given is wrong or misleading compared with the lesson, fix it and say so in "note".

## Output: one file per video, /home/claude/px/scripts/<NNN>.json (NNN = the three-digit video number), written with python json.dump:
{"no":NNN,"lesson":LLL,"name":"oneword","title":"YouTube title, the hook in at most 85 characters","text":"the narration, blank-line-free, lines separated by \n","story":"storyboard, 90 to 150 words","facts":["each medical claim -> the lesson line id or source URL that supports it"],"note":""}
- name: 5 to 12 lowercase letters, unique and telling (other writers work in parallel: avoid the plain disease name, pick the image, e.g. "sockbowel", "deadbattery").  Names already taken: see `ls scripts/names.txt`.
- story: Hook (what physically happens in the first 0.4 seconds), the one place we travel into, the steps of the mechanism as pictures, one score or gauge that can be followed, the cream card(s) that get crossed out, left/right or anatomy details that must be right, how the end leads back to the first frame. Women wear a hijab, no gore, no graphic wounds, no nudity, internal views are clean and anatomical, no known characters.

## Before you finish
Run a check on your files with python: valid JSON, word count 145 to 172, no "—" or "–", no digits in text, first sentence differs between scripts. Read each script aloud in your head once more and cut every sentence that is not needed. Return under 80 words: how many are written, any hook or rule you had to correct and why.
- Use only a private temp folder named after your list (other writers share /tmp). Add the needed safety exception (emergency, pregnancy, children, when to go to hospital) when a listener acting on the rule could be harmed.
