# Mimi the Scientist

Short animated science videos for Instagram @mimi_thescientist. Everything in this repository is public.

- `videos/` finished videos. Link format: `https://raw.githubusercontent.com/Mimithescientist/mimi-videos/main/videos/FILE.mp4`
- `episodes/NAME/` script and timing (`ep.json`) and drawings (`scenes.js`)
- `kit/` shared engine, voice, sound, render and speech-check tools
- `log.md` what each video tested and what was learned

## Setup on a fresh machine
```
pip install --break-system-packages kokoro-onnx soundfile pyworld sherpa-onnx playwright
mkdir -p ~/.mimi && cd ~/.mimi
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
curl -fsSL -o k.onnx $B/kokoro-v1.0.onnx && curl -fsSL -o v.bin $B/voices-v1.0.bin
curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj && mv sherpa-onnx-whisper-base.en asr
```
Also needs ffmpeg, Chrome or Chromium, and the Poppins font.

## Making an episode (run from the repository root)
1. Write `episodes/NAME/ep.json`: one entry per spoken line, `s` is the scene number. Copy an existing one.
2. `python3 kit/voice.py episodes/NAME` prints cue times. `C[i]` is when cue i starts, `S[n]` when scene n starts.
3. `python3 kit/sound.py episodes/NAME`
4. Write `scenes.js`: `const sc=[...]`, one `(t,g)=>{}` per scene. `t` is seconds into the scene, `g` seconds overall. Helpers are in `kit/engine.js`: `mimi`, `octo`, `title`, `pop`, `bub`, `bg`, `burst`, `cube`, `face`, `limb`, `el`, `rr`, `T`, `P`, `cam`, `sh`.
5. `python3 kit/render.py episodes/NAME still 1 4 8 ...` then look at `work/sheet.jpg` and fix problems.
6. `python3 kit/render.py episodes/NAME video videos/NAME.mp4`
7. `python3 kit/listen.py videos/NAME.mp4` to confirm every line is understandable.

## Style rules
- 25 to 35 seconds, 1080x1920. Hook in the first 2 seconds. Text between y=250 and y=1500, x=80 to 1000.
- Mimi: orange tabby, lab coat, teal goggles. Same voice settings every time (in `kit/voice.py`).
- Two or three real facts, a visual gag in most scenes, and a joke ending.
- Never ask people to follow. Audience is about 12 to 18, so keep it age-appropriate.
- Check every fact against at least two reliable sources. Say "scientists think" when it isn't settled.
- Original characters only. Mimi stays cute and kid-friendly in look, voice and tone.
- Mimi's voice (`kit/voice.py`): one pure voice recorded at normal speed, lifted 3.4 semitones, almost no processing. Every line is recorded several ways and the most natural take is kept, scored with DNSMOS (`pip install speechmos librosa`). Do not bring back voice blends, slow recording or heavy EQ: they measured as more robotic.
- Write related sentences as ONE line in ep.json (`"n":2`, `"cap":[first,second]`) so she says them in one breath. Avoid lots of isolated two-word lines.
- Extra `sfx`: `beeps` (until cue N) and `flat` for a heart monitor.
- Loop option: end on a line that leads into the first one, match the last frame to the first, and set `"loop": true` in ep.json.
- Tactile sounds in ep.json `sfx`: `tock` (add a pitch), `run` (rising tocks: count, spacing, start note), `squish`, `cork`. Time them to the action.
- `yell(text,t,start,y)` draws a stretched shout with waving letters. In ep.json, `swoop` (seconds) and `mel` (melody) make the matching sound, `muffle` muffles a line, and `duck` (0 to 1) lowers effects under speech.
- More `sfx`: `rumble`, `crash`, `drum` (each with a length), `buzz`, `ding`, `rustle`, `cricket`.
- Mimi rig: `mimi(x,y,size,g,mood,{look:[x,y],tilt,hop,sq})`. Moods are in `POSE` in engine.js: point, wow, think, shrug, cheer, proud, scared, lean, secret, wave, tube. She eases between them, so change mood with the action and give her something to look at.
- Voice acting: every line in ep.json needs an `act`: normal, excited, deadpan, curious, secret, worried or proud. Contrast between neighbouring lines matters more than any single one.
- `const PAN={2:'left',5:'up'}` in scenes.js turns on whip-pan transitions into those scenes.
- Captions: `const CAPS={y:360,skip:[cue]}` in scenes.js. Use `cap` in ep.json when the caption should differ from the spoken text (numbers).
- `OVER(t,i,lt)` in scenes.js draws on top of every scene, for example a running counter. `bitten(n,w,h,draw)` takes bites out of a drawing. More `sfx`: `crunch` (count) and `skitter` (length).

## Acting (use this for new episodes)
Give a line `"mood"` (panic, nervous, gleeful, awe, shocked, flat, dazed, curious, proud, story) and direct key words with `"w": {"million": [4.5, 1.6, 0.3]}` = semitones up, how much longer, extra loudness. `word#1` means the second time a word appears. `"cut": 7` starts a new caption cue after word 7 (counting from 0). `"curve"` draws a shout's melody. Needs `pip install onnx`. The first run builds two model files in `~/.mimi`.

## 3D Mimi with a real mouth
`python3 kit/yawn3d.py SHOT episodes/NAME/work/f3 FIRST LAST 55 8` (needs `pip install bpy`). Run the episode's `tex3d.py` first, it writes the timing file. `FR=0,30,60` in front renders only those frames, for a quick look. About 15 s per frame on 2 cores.
