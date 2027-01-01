# Learning log

Compare videos at the same age (about 72 hours after posting). Treat patterns as guesses until there are 10 to 15 posts. Change one or two things at a time.

| # | Topic | Hook style | Length | Planned post time (ET) | What it tests |
|---|---|---|---|---|---|
| 001 | Octopus hearts | Riddle | 33 s | Wed Dec 23, 6 PM | Baseline |
| 002 | Wombat cubes (v5) | Mystery in a bush, blunt claim | 36 s | Draft, waiting for approval | Story gags that act out each fact, avalanche moment, seamless loop. Compare retention with 001 |
| 003 | Immortal jellyfish | "This animal has a..." | 30 s | Draft, held back | Awe, relatable school joke |
| 004 | Flamingo pink | Myth-busting | 28 s | Draft, held back | "You've been lied to" hook |
| 005 | New shrew species (news) | Disaster in the first second | 33 s | v4 (directed acting, no yell) ON HOLD (Landen, Dec 24): do not schedule until he asks | Trouble from the start, running counter, word-by-word captions, loop. Compare watch time with 001 |
| 006 | Computer chip (big story) | Broke something expensive | 40 s (v3, faraway scream) | Thu Dec 24, 11 AM (approved) | Big story explained through a disaster, running cost counter, tape-snap loop. Compare skip rate and shares with 001 and 005 |
| 007 | What an all-nighter does to you | Lit room in a dark house, clock running | 60 s | v2, 63 s. Fri Dec 25, 12 PM (approved) | Guess-the-number hook, tease at 0:24, silence before the 40% reveal. First informative video in the realistic look: textures, real light, on-screen sources, Mimi on screen only at the start, middle and end. Compare retention at 10 s and 30 s with 006 |
| 008 | Energy drink vs bedtime | Can bursts open, "Who wins?" within 2.8 s | 38 s (v2, refined voice) | Sat Dec 26, 10 AM (approved) | Unknown outcome told as a match, false win at 0:23, twist at 0:24, ends by reaching for another can (loops). Compare viewers left at 5, 10 and 15 s with 007 |
| 009 | They're typing | Giant typing dots on frame 1, "You texted your crush" | 34 s | Draft for Mon Dec 28, 6 PM, waiting for approval | Stars "you" plus an unknown outcome. Punchline "who is this?" at 0:29, loops back to the dots. Main question: do shares come back (007 had 17, 008 had 0)? |
| 010 | Don't yawn | A dare to the viewer: "Bet you can't finish this video without yawning", big DON'T YAWN sign and a giant 3D yawn on frame 1 | 37 s | Draft, waiting for approval (suggested Wed Dec 30, 10 AM) | The viewer is the one being tested, so the outcome is unknown until the end. Easy to send to a friend. Main questions: does skip rate drop below 32%, and do shares come back? |

## Learned so far
Viewer feedback before launch: no "follow me" line, more action, falling sentence endings, cute high voice that sounds less robotic (voice 1A).
Landen especially liked the octopus "Wheeee!" (big physical moment, stretched sound, animation synced to it, then a sudden drop into "Uh oh"). Give each new video at least one moment like that.

Landen asked for quality over quantity and a long polish pass (Dec 23). Wombat v4 polish checklist to reuse:
1. Hook is a small mystery, not a label. 2. Each fact is acted out as a gag. 3. One big physical moment with `yell()` lettering, then silence and a small joke. 4. Real settings (dusk, night, hillside), not only plain backgrounds. 5. Sounds timed to the action, with `duck` so words stay clear. 6. Mimi reacts (`hop`). 7. Check frames across the whole video, the speech check and the loop seam.
Feedback on wombat v4: he likes it, but the voicing needs work and the animation needs more effort. v5 added acted line readings, the new Mimi rig, a livelier wombat and whip-pans.
Direction from Dec 23, evening: keep Mimi's regular voice (not the squeakier kitten versions). Put Mimi in trouble instead of having her explain. Each answer should cause a new problem. Tease the big moment in the first second and keep a counter or meter running. Word-by-word captions on every video. About 1 in 4 videos can be a recent discovery from a solid source, or a big story explained (how chips work, why AI uses so much electricity). No scandals or rumors about real people.
Formats to try: "animals that build better than you" cutaway series (beaver lodge first), computer chip explainer.

Voice direction (Dec 23, night): Landen asked for more emotion. New method: `kit/actor.py` directs pitch, length and loudness per word before the sound is made (ep.json line fields `mood`, `w`, `cut`, `speed`, `curve`). Example: `episodes/006-chip`. Landen's verdict: "insanely good". Use it for every new video. Moods should change from line to line, faces should match (tears, sweat). Acting makes lines longer, so write shorter scripts.

Don't repeat the big "Waaah!" yell (Landen, Dec 23: used too often). At most 1 in 4 videos. Rotate the big moment instead: silent hover then a quiet "Oh no" and a drop (used in 005 v4); a scream heard from far away; total silence and a stare at the camera; frozen frame with Mimi explaining; a scream that gets cut off; a tiny whisper during chaos.

Length (Landen, Dec 23): longer videos are fine, as a test of how well we hold attention. Try 50 to 60 s on the next big story (AI and electricity), with a new problem or surprise about every 8 to 10 s and no padding. Write down what happens at each second, then match drops in the Instagram retention graph to those moments. Compare videos at the same second (for example, percent still watching at 10 s and 30 s), not only by average percent watched, because longer videos score lower on that.

New direction (Landen, Dec 24): truly informative videos, Mimi only as the mascot (about 10 to 15% of screen time), and a semi-realistic look (cutaway building, textures, warm light in the dark, slow camera pushes, one-word captions, small black labels). Use `kit/real.js` by adding `"look":"real"` to ep.json; `episodes/007-allnighter` is the template. Put sources on screen and say when a study is small.

Engagement checklist: open on a big face or action, never a dark wide shot; ask the viewer to guess a number and answer it near the end; tease the answer again around 0:25; keep the visual reveal in sync with the word, after a short silence; let characters visibly change; always pay off what we tease.

Unknown outcome (Landen, Dec 25): viewers stay when they don't know how it ends. Open with a real question that has two possible answers, give a false ending, then the true one. Reuse the house set with `"look":"real","set":"house"` in ep.json (`kit/house.js`); `episodes/008-energydrink` is the template. Use invented brands only.

Voice refinement (Dec 26): narrator pace about 2.5 to 3.5 words per second, never rushing the facts. Emphasize 1 or 2 words per line, no more. One sentence per line in ep.json so each gets its own melody; use `"tone"` to bend a mood (questions rise with `{"end":2}`). voice.py now records 15 takes and keeps the one that is both clear (checked by speech recognition) and natural. Captions follow the exact spoken words, and `said(cue,'word')` times drawings to a word.

3D test (Dec 26): Blender runs here (`pip install bpy`), and `kit/mimi3d.py` is a first rough 3D Mimi. Measured about 13 s per frame at 540x960 with 8 samples on 2 cores, so a full 35 s video at 24 fps is about 3 hours, and 6 s of hero shots is about 30 minutes. Real fur was far too slow. Plan if Landen agrees: use 3D for the hook and the big moment, 2D for the rest.

3D version of 009 (`videos/009-typing-3d.mp4`, Dec 26): five phone moments and Mimi's reaction are 3D, the body scenes stay 2D. Made with `kit/shot3d.py` (253 frames, about 55 minutes at 60% size). `F3('shot',t)` puts them in scenes.js, and `tex3d.py` makes the chat screens. The flat student close-ups look plain next to it. Waiting for Landen to pick 2D or 3D.

## Results
001 octopus, about 2 hours after posting (Dec 23): 163 views, 128 viewers, 38.2% skip rate, 11 s average watch time on a 35 s video, 0 follows. Early guess: the big moment came too late (12 s) and the explaining before it was slow.

006 computer chip, about 9 hours after posting (Dec 24): 135 views, 105 viewers, 30.6% skip rate, 17 s average watch time on a 40 s video, 0% share rate, 0 follows. Views jumped between hours 3 and 5.5, then went flat. Compared with 001: fewer people skip and they stay longer (about 43% of the video, was about 31%), but nobody shares it. Two videos and about 100 viewers each, so treat this as a hint, not proof. Landen wants to change the approach.

007 all-nighter, about 11 hours after posting (Dec 25, Christmas): 1,400 views, 1,134 viewers, 32.0% skip rate, 17 s average watch time on 63 s, 36 likes, 17 shares (1.5%), 2 saves, 1 comment, 2 follows. 89% of views from the Reels tab, 9% from Explore. Views went flat after about 2 hours. Still watching: 5 s 53%, 10 s 37%, 15 s 29%, 28 s 22%, 56 s (reveal) 18%, end about 15%. Almost all the loss is in the first 15 seconds; from 28 s on hardly anyone leaves. By Dec 25 on Metricool: 006 had 182 views, 0 shares; 001 had 200 views, 1 share.
Next video: get to the first surprising picture by 2 s, keep the hook line under 2.5 s, no slow setup (Midnight and the meter lost people from 5 to 10 s), aim for 40 to 45 s. Keep the relatable topic, cutaway look, tease and reveal.

008 energy drink, about 7 hours after posting (Dec 26): 1,218 views and still climbing, 863 viewers, 34.2% skip rate, 16 s average watch time on 38 s (about 42% of the video, 007 was 27%), 21 likes, 0 shares, 2 reposts, 1 save, 0 comments, 0 follows. Still watching: 5 s 56%, 10 s 48%, 15 s 42%, 20 s 38%, 28 s 35%, end 28% (007: 53, 37, 29, about 25, 22, about 15).
Reading: the unknown outcome and faster pace held people much better after 5 s. Sharing did not follow. 007 talked to "you", 008 talked about "he", so test next: same match or suspense structure, but starring "you", on something people tease friends about. The first 5 s still lose about 44%.

## Topics used
octopus, wombat, immortal jellyfish, flamingo, Miipuvuchi shrew, computer chip, all-nighter, energy drinks, crush texting, contagious yawning

- 009 3D v2 (Dec 27): user asked for "It's sam. from bio." back as its own spoken beat, and for text bubbles that sit inside the phone screen (slim, flush with the glass, never hanging over the edge). 36.6 s. Waiting on his yes to post.

- 009 3D v2 SCHEDULED: Sun Dec 27, 10:18 AM ET (user said "post this in 8 hours"). First video with 3D shots, and first one built around "you" to test shares. Compare with 007 and 008.

## Weekly check, Dec 27 (4:45 PM ET)
All five approved posts went out (001, 006, 007, 008, 009). 009 went live at 10:18 AM today and is not in the Metricool numbers yet. Instagram retention (IGRE27) comes back empty in Metricool, so moment-by-moment retention still has to come from Instagram Insights.

| # | Age | Views | Reach | Skip rate | Avg watch | % of video | Shares | Saves | Likes |
|---|---|---|---|---|---|---|---|---|---|
| 001 octopus | 4 days | 205 | 160 | 42.2% | 11.6 s | 33% | 1 | 0 | 4 |
| 006 chip | 3 days | 198 | 150 | 32.7% | 16.8 s | 42% | 0 | 0 | 4 |
| 007 all-nighter | 2 days | 1,410 | 1,165 | 32.1% | 17.2 s | 27% | 17 | 2 | 36 |
| 008 energy drink | 1 day | 1,395 | 1,038 | 34.6% | 16.8 s | 44% | 0 | 2 | 26 |

Only 001 and 006 are past 72 hours, so 007 and 008 are early numbers. With 4 measured posts these are guesses:
- Everyday topics about the viewer's own body (007, 008) got about 7 times the views of the animal and tech videos (001, 006).
- Views arrive in the first few hours and then stop (007 went from 1,400 at 11 hours to 1,410 at 2 days).
- Only 007 was shared. It talked to "you" and gave people something to compare. 008 held people better but had 0 shares.
- About a third of people still skip right away on every video.

Decision: wombat, jellyfish and flamingo stay on hold. They use the older cartoon look and are animal facts, the weaker group so far. Made 010 instead.
010 tools: `kit/yawn3d.py` is 3D Mimi with a mouth that really opens (shots open, stare, yawn, end). `pers()` in `episodes/010-yawn/scenes.js` draws front-facing people who can yawn or hold it in, and `dog()` draws the dog. New sounds: `inhale`, `dogyawn`. voice.py: `breath` and `wob` for `swoop` lines.
010 facts, each checked in two places: 222 of 328 people yawned during a 3-minute yawn video (Bartholomew and Cirulli, PLOS ONE, 2014); 88% yawned within 30 minutes when asked to think about yawning (Provine, American Scientist, 2005); trying to resist raises the urge a little (0.18 against 0.15 on a 0 to 1 scale; Brown and others, Current Biology, 2017, 36 adults), so the screen says "a small rise"; 21 of 29 dogs yawned after a person did (Biology Letters, 2008; a 2020 re-analysis of six studies agrees that dogs catch yawns); breathing pure oxygen did not reduce yawning (Provine, 1987).

009 crush texting (3D v2), 28 hours after posting (Dec 28, Insights recording): 1,430 views, 1,083 viewers, 41.1% skip rate, 12 s average watch time on 36.6 s (about 34%), 17 likes, 0 comments, 1 repost, 0 shares, 1 save, 0 follows. 92% Reels tab, 6% Explore. Still watching: 1 s 85%, 2 s 71%, 3 s 64%, 5 s 53%, 8 s 39%, 10 s 33%, 15 s 29%, 25 s 21%, end 15%.
Reading: "you" framing alone did not bring shares, so that guess was wrong. Skip rate was the worst of the last four. Two likely causes: the hook shows an ordinary chat screen (the surprising picture, the tiger, only arrives at 2.6 s), and 5 to 10 s explains the body (adrenaline, heart, stomach) before any question is asked; the question (dots stopped) comes at 13.8 s, after two thirds have left. 3D did not fix a weak opening. 007, 008 and 009 all stop near 1,400 views, so more reach likely needs better hold or shares.
Next: surprising picture AND the question in the first 2 s; no explaining before the question.

Direction change (Dec 28, user): dislikes the "Don't yawn" idea (010 is rejected, never schedule it) and dislikes 3D Mimi, she looks uncomfortable: do not use 3D Mimi again. Wants videos that walk the viewer through what they are experiencing, narrated as "you ..." ("you build..."). Avatar research: simple stylized characters beat almost-realistic ones (virtual cat study 2018; stick figure pages lead Instagram). Three looks drawn in looks/ (A simple Mimi, B doodle Mimi, C "you" character plus tiny Mimi). Recommended C. Proposed first video: the falling-asleep jerk. Waiting on his pick.

Direction (Dec 28, user): minimize Mimi on screen even more, and make "you build..." walkthroughs like the farmhouse/silo clip: one place, a problem, your fix, a worse problem, slowly building to a climax. Topics he named: old inventions, mechanical improvements through history, modern inventions such as the Tesla Roadster with SpaceX thrusters. Mimi is now narrator only, plus a tiny cat asleep on a shelf.
011 You build a lock (59.6 s, not posted, waiting on his verdict): wooden pin lock, iron warded lock, detector lock, challenge lock, loops back to the thief. Run `sfx.py` after voice.py. Facts: wooden pin lock about 4,000 years old (Britannica via several, History Facts); detector lock 1818, prisoner offered freedom, failed; opened in about 25 minutes in 1851 (Slate, Mental Floss); challenge lock in a London window from 1790, 200 guineas, opened 1851 = 61 years (Linda Hall Library, Mental Floss; Wikipedia's 67 is wrong by its own dates); 18 sliders, about 51 hours over 16 days, given a month (Wikipedia, Mental Floss). Real maker names left off screen. "Beaten by an axe" and the thief are story, not a historical claim.
When a line uses "cut", also set "cap" to the two halves or the captions drift.

Voice, Dec 28 (user: "perfect the voicing so its cohesive and narrative"): 011-lock-v2.mp4 (69 s) uses the new `kit/narrate.py`. Cause of the old choppiness: voice.py picked a take per line, and takes used different voice blends, moods, pitch and loudness. narrate.py keeps one voice and one home pitch, reads whole passages in one go, matches loudness by ear, and moves tension only in small steps ("arc"). Script lines now lead into each other. Use narrate.py for every walkthrough; voice.py is for short acted reactions. Waiting on his verdict.

Format rule (Dec 28, evening, user): keep doing "you build" videos, but like the farmhouse clip: build off ONE idea until it becomes how the thing is made today. What that clip does: one cutaway drawing the whole time; problem, "so you...", new part added and it STAYS; every part gets its real name ("This is a ..."); one surprising fact near the end; finished build at the end; 71 s. Do not jump between different objects (the fault of 011).
012 You build a toilet (78 s, not posted, waiting on his verdict): hole, pipe and cesspit, cistern, trap, float valve, river and the 1858 Great Stink, sewer, today's toilet. Opens on a question (why is there always water in your toilet?) that is only answered in the last seconds, then loops. Facts: flush toilet 1596, bend patented 1775 = 179 years (Science Museum, National Archives UK, History.com); 1858 Great Stink, Parliament's curtains soaked in chloride of lime (London Museum); float and siphon (HowStuffWorks, Kohler). Order of the float valve in the story is for the build, no date is claimed. `kit/people.js` ("people":true) holds the reusable people.
011 lock v2: he said "okay lets keep doing these types of videos"; no clear yes to post it yet.
Ideas that fit the rule: fridge, elevator, door lock (4,000-year-old pins to the one on your door), bike, car that hops (Tesla Roadster).

Direction (Dec 28, late, user on 012): cut the intro, make it more realistic, never say it is a toilet; mysterious, but something people use every day, and not obvious about it. 012 is replaced by 013.
013 What are you building (75 s, not posted, waiting on his verdict): starts straight in the story, a wooden box hides the object until 1:07, the word toilet is never said or shown, and the CAPTION MUST NOT SAY IT EITHER. All scenery is now 3D stills (`episodes/013-box/build3d.py`, `art.sh`, `grade.py`, about 25 minutes in total) placed in one shared world, with water, mist, rain and people moving on top in `scenes.js`. render.py loads `art/` as window.ART. sound.py has rain, water, thunder. This is the look for all walkthroughs from now on. Realistic people: side view, coat and hat, small face. No Mimi on screen, she only narrates.
Never hang a rope loop on a wall (first test looked like a noose).
Caption draft: "You used one today. When did you figure it out? 👀" plus sources (Science Museum; London Museum).

013 verdict (Dec 29): "kinda just mediocre, lets find a new idea". Not posted. Lesson: the look was fine, the topic had no stakes. Every idea now needs someone in danger, a clock, and an open question (does he live?). Show script plus 4 or 5 stills BEFORE building a full video.
014 The falling elevator (user picked it from 3; others were ejection seat, airbag): look test in episodes/014-fall/look, `look.py`, shared helpers in `kit/b3.py`. Waiting on his verdict. Facts: 1854 axe demo, dropped a few inches (ASME); governor and rail brakes, 4 to 8 ropes, any one holds the car (Science ABC, Elevator World); 1945 plane engine cut all six cables and the brake cable (Guinness, Elevator World); she fell 75 floors and lived, cables piled up below plus trapped air (Elevator World, 99% Invisible). Do not name her or show injuries. Leave company names out.

## 014-fall (falling elevator), finished Dec 29 2026, not posted
- First full film in animated 3D (about 980 frames). `videos/014-fall.mp4`, 75.7 s, speech check clean.
- Learned: with motion blur on, `use_persistent_data` leaves stray body parts between frames, so it is off for those shots. Pure glow materials look like flat stickers, use lit metal with a faint glow (`hotmetal`). Look at sheets of whole shots, not single stills, before assembling.
- Weak spots to improve next: people stand stiffly (arms out), faces are simple.

### 014 v2, `videos/014-fall-v2.mp4`, POSTED Dec 30 2026 12:41 PM ET, instagram.com/reel/DhlNmMYs6WH
- New people (`kit/figure.py`): seamless bodies, hands, hair, eyes that look, fear/smile/blink. Use it for every new video.
- Opening closer on the face, 1850 closer and brighter, lanterns, clock hands, glass roof, furnished rooms. 720x1280 renders. Same voice and sound as v1.
- Learned: in-between frames made by motion tracking tear on fast motion. Render true in-betweens for falling shots (`half.sh`), use `post.py` for calm shots. Wait for post.py to end before kit/render.py.

014 v2 falling elevator, about 6.5 hours after posting (Dec 30, Insights recording): 136 views, 114 viewers, 50.9% skip rate (worst yet), 19 s average watch time on 76 s (best yet in seconds), 3 likes, 0 comments, 1 repost, 0 shares, 0 saves, 0 follows. 85% Reels tab, 12% Explore, 3% Feed. Views flat after about 1 hour. The curve drops steeply in the first seconds, then about a quarter stay nearly to the end. Reading: the story holds people, the opening loses them.
New direction from Landen (Dec 30): short emotional stories told by game pieces, no Mimi, no narrator (reference: a chess reel, 59 s, 31.2K likes, 5.4K shares). What it does: moving in the first second, a few short quoted lines instead of narration, music throughout, one glow color per character, red for danger, silence before the climax, last line answers a question asked early. Make our own stories and look, never copy its plot, lines or pieces. Do not use its song.

## 015-domino (The last domino), finished Dec 30 2026, not posted
- First story film: no voice, no Mimi, 42.5 s. `episodes/015-domino`: `film.py` (3D, `--still`, resumable, every other frame plus all frames in FAST), `music.py` (original score, recordings from VSCO 2 Community Edition, CC0, kept outside the repo in /root/smp), `post.py` (glow, mist, words, sound, final file).
- Test in this post: danger and words on screen in frame one (014 lost 51% there). Compare skip rate, average watch time and shares with 007 and 008.
- Learned: do a rough low-size version of the whole film before the long render, it showed the push needed a side camera. Simple characters with glowing eyes look far better than people here.
015 music choice (Landen, Dec 30): wants "Pluto Projector" by Rex Orange County. Never put the recording in our files. Made `015-domino-effects-only.mp4` (sound effects, no score) so he can add the song from Instagram's own music library when posting. Waiting for his choice.

## 016-song (The song his father taught him), started Dec 31 2026
Landen: longer history film, Khmer Rouge, a kid as the main character. NO shadow puppets, real characters people can get attached to, take up to 24 hours, he adds the music, 2 s of black at the end (do that on every story film), he gives feedback after he sees it. Paused idea: the last candle (old melted candle, small unlit one, "You'll never be in the dark").
Rules for this one: fictional boy (Dara), say so on screen; no gore, no named real people; facts with sources in the caption; under 3 minutes (longer Reels are not recommended to non-followers, Buffer). Music is shown as gold sparks from the flute, never heard, so any song fits.
016 finished Dec 31: `videos/016-song.mp4`, 167.2 s, effects only, 2 s of black from 2:45. Waiting for Landen's feedback, NOT approved to post. Every frame is kept only in the workspace (`work/f`, not in git), so single shots can be redrawn cheaply while it lives.
- How: `render.sh` (720x1280, 3 samples, fast denoise), `sfx.py`, `asm.sh 0 14` plus 150-167.2 in `post.py`, then joined with ffmpeg. The workspace can restart: always resumable, always check the worker is alive.
- Learned: check white text over white hair and stars, name a character on screen before a card uses the name, a stranger walking into the lens needs something to carry.

## 017-last-note (The Last Note), opening test, Dec 31 2026
Landen, after the first cut of 016, sent a boxer story reel (1M likes, 101K shares, blocky toy people, narrated): "this is what I love most. this video should be used as a guide for your storytelling and the character figures that should be used". So this style replaces 016's characters and its no-voice rule.
- `kit/toy.py` + `kit/toyface.py`: our own chunky toy people with painted anime faces, sculpted hair, real fabric. Do not copy the reel's figures (Roblox avatars), its story or its lines.
- `episodes/017-last-note`: `story.md` (Part 1 and 2 plan), `film.py`/`shots.py`, `sound.py` (narrator am_michael, our own flute tune that stops one note short), `post.py` (one word at a time). `videos/017-last-note-opening.mp4` is 28 s, a test. NOT approved to post. Waiting on his verdict before building the full Part 1.
- Speed: about 18 s a frame with two workers, so a 2 minute Part 1 is roughly 9 hours of drawing.
