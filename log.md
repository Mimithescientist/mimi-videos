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
octopus, wombat, immortal jellyfish, flamingo, Miipuvuchi shrew, computer chip, all-nighter, energy drinks, crush texting

- 009 3D v2 (Dec 27): user asked for "It's sam. from bio." back as its own spoken beat, and for text bubbles that sit inside the phone screen (slim, flush with the glass, never hanging over the edge). 36.6 s. Waiting on his yes to post.

- 009 3D v2 SCHEDULED: Sun Dec 27, 10:18 AM ET (user said "post this in 8 hours"). First video with 3D shots, and first one built around "you" to test shares. Compare with 007 and 008.
