# How to make one DrSigma pixel video (read all of it, then build)

You own ONE video: folder `/home/claude/px/vid/<name>/`. Write only there (`film.py`, `snd.py`, images, `assets_local/`). Never edit shared files (`kit.py`, `sndlib.py`, `film3.py`, `mesh/*.py`, `scripts7.py`, `assets/`). If a shared thing is broken, work round it in your folder and say so in your report. Do not publish, push to git, touch the user's PC, or spawn agents. The machine has 2 slow cores shared by 7 builders: keep Python runs short, never leave loops running, bake sprites once and pickle them.

## Reference: this is the quality bar
The owner approved three videos as "very good, make them all like this". Look at frames of them FIRST:
`ffmpeg -ss 12 -i "/home/claude/px/DrSigma Flat Line v1.mp4" -frames:v 1 /tmp/<name>_a.png` (also try other times, and "DrSigma Oxygen 96 v1.mp4", "DrSigma DKA Potassium v5.mp4"). Then read `flat.py` and `co.py`: your film.py should be built the same way and be just as dense, lit and alive.

## Style rules (from the viral playbook, all hard rules)
- 1080x1920, 30 fps, drawn at 270x480 (VW,VH) and scaled x4 nearest. World canvas is 300x520 (W,H); `view(im,cx,cy,zoom)` is the camera and returns (frame, p) where p(x,y) maps world to screen for label pointers. Zoom at least 1.10 so the edges never show.
- FIRST SECOND: something physical changes on screen before 0.5 s (a fall, a burst, a snap). No title card, no empty opening. The hook question is on screen as a label while it is spoken.
- One patient. One place we travel into. Cut or camera move every 2 to 4 s. Something always moves (idle breathing, blood cells, drips, dust). Never a static frame longer than 0.4 s.
- One score or gauge the viewer can follow where the storyboard names one.
- The tempting wrong answer appears as a cream `card()` and gets crossed out with `cross()`.
- Captions are the typed cream labels: `LB(v,t,start,end,'LINE ONE','LINE TWO',pointer_or_None,accent[,y])`. MAX 17 characters a line, CAPITALS, plain words, 2 lines at most, one label at a time, key phrase of the moment and not the whole narration. They sit at y=366 by default (bottom). Must work on mute: a viewer without sound must follow the story from pictures + labels.
- Safe zone: nothing important below screen y=440 (logo is at y=450) or above y=24. Labels must not cover the thing being talked about: move with the y argument (for example 40 or 300) when needed.
- End frame leads back into the first frame (loop). No logo card, no website, no "follow".
- Real anatomy only: use ray-traced sprites (below), never cartoon blobs for organs, hands or faces. Women wear a hijab. No gore, no graphic wounds: internal views are clean and anatomical.
- No music, no melody, no beat. Sound design only.
- Medical accuracy is absolute. The narration is fixed and checked: do not add claims, numbers or drugs on screen that are not in it or in the lesson text `/home/claude/px/lessons/<NNN>.txt`. If you believe the narration has an error, say so in your report.

## Shared kit: `from kit import *` (chdirs to /home/claude/px, so use absolute paths for your own files)
- Easing/colour: `ss(t,a,b)` smoothstep 0..1, `lp(a,b,k)` lerp, `cl` clamp, `keys(t,[(time,(cx,cy,zoom)),...])` camera path, `hx('rrggbb ...')` palette, `ramp(value01,palette,dither)` ordered-dither shading, `noise(h,w,scale,seed)`, `B8` Bayer, `polyd(X,Y,pts)` distance to a polyline (+param), `bez(pts,n)`, `cells(...)` tissue texture (see art.py), `_b(im,x,y,r,pal,line)` shaded ball, `M.blob(im,cx,cy,rx,ry,pal,line,seed,fn,rot)`, `X_`,`Y_` coordinate grids (H,W).
- Text: `txt(im,xy,str,font,col,anchor)`, fonts `VT(32)`/`VT(48)` (use 32 or 48, 16 is too small) and `SK` (tiny, only for instrument labels).
- `label/LB`, `card(v,q,line1,line2,y)` returns box, `cross(v,q,*box)`, `stat(v,t,t0,'60','PRESSURE',col,x,y)` number chip, `mosaic`, `cuts(v,t,C,['cue',...])` pixel transitions at scene changes (call last), `flash`, `shake(q,amp)`, `edge(v,col)` danger frame, `film(v)`+`perf(v,t)` old-film look.
- Medical props: `heart(im,t,'beat'|'fib'|'still',squeeze,dx,dy)` real beating heart on a chest x-ray backdrop `CH`, `panel_ecg(im,t,lambda T:'n'|'fib'|'flat'|'cpr',bad)`, `hands`, `HA,HMk` hand sprite (fingers to upper left), `syringe(im,x,y,plunged)`, `bed(t,...)`/`BED` bedside, vessel scene pieces `ST` (artery background, lumen y 96..196, wall below), `rb`,`RB`,`M.spr` red cells, `IA/ID` muscle cell interior, `mem/MK` membrane. co.py has a room with a heater, a house, oxygen molecules.
- `bgd(palette,seed,glow=(x,y,r))` soft backdrop.
- Sprites: `d=asset('lungs')`; `put(im,d['im'],d['m'],x,y,scale,rot,al,tint)` pastes it centred; `apix(d,(x,y,z))` body metres to sprite pixels. In `assets/` (pickles): lungs, belly (liver+colon+small bowel+appendix), colon_app (close-up of caecum with inflamed appendix), brain_side, brain_front, eye, man (torso+head), headm_r/f/l (man, right/front/left), headf_r/f/l (woman in hijab). 270 px wide.
- New ray-traced sprites: `/home/claude/px/mesh/organ.py`. Run in a separate script, pickle the result into your folder. `from organ import *; d=sprite([(file,regex,palette,style),...],w,h,ext=metres_tall,cen=(x,y,z),yaw,pitch,roll,deform=fn(v,name))`. Files in `mesh/hra/`: lung trachea bronchus larynx eye colon sbowel liver pancreas spleen skinm skinf hair brow hijab browf brain cord bladder pelvis uterus placenta knee. `names('eye')` lists the parts, so you can pick, hide, recolour (palettes in `P_`) or deform single parts (swell the appendix, collapse a lung, shift the heart). All male parts share ONE body frame in metres (x left+, y up, z front; head top .91, heart (.008,.49,.03), appendix about (-.06,.05,.05)), so sprites with the same cen/ext line up exactly. Use `aon=24`; a 270x420 sprite takes 1 to 3 s. For animation bake 8 to 24 frames of a deform and cycle them. For a cut-away or cross-section (eye angle, bowel wall, skull layers) paint it by hand with cells/ramp/polyd at the same richness: layered tissue, bevel light from upper left, dark outlines, highlights, tiny moving detail.
- Light always from the upper left; dark near-black outlines (20,3,10); deep backgrounds, saturated organs; dithering everywhere, no flat fills, no smooth gradients, no antialiasing.

## Timing
`/home/claude/tts/vo_<name>.json` holds [word,start,end]. Right now it is a DRAFT (fake timings) so you can build scenes at once. The real voice arrives later: run `./prep.sh <name>` (prints "not ready yet" until it is). It replaces the draft with true word times.
In film.py get cues by phrase, never hard-code seconds:
```
from kit import *
import kit
C,DUR=cues('<name>',dict(why=('so why',0,-.06), look=('look inside',0,-.08), ...),tail=1.0)   # phrase in lowercase, letters/digits/% only; (phrase, nth occurrence, offset seconds)
def frame(t):
    if t<C['look']: ...
    ...
    return cuts(v,t,C,['look','next',...])
if __name__=='__main__': main('<name>',frame,DUR,sys.argv)
```
The recogniser may write numbers as digits ("41", "t10", "39") and mis-hear a word: after prep.sh read the json and fix the phrases. Keep your phrases to ordinary words.
If the tightened voice is over 58 s, say so in the report.

## Commands (run from /home/claude/px, set PYTHONPATH=/home/claude/px)
- `python3 vid/<name>/film.py still 0.1 0.5 3.2` -> vid/<name>/st.png; `... sheet 32` -> sheet.png (contact sheet). LOOK at every picture with the Read tool, zoomed in (crop and scale up) and be harsh.
- `python3 vid/<name>/film.py full` -> raw.mp4 (queued behind a lock; may wait for others). Aim for ONE full render: check sheets of 40+ frames first. If a frame takes over 80 ms, cache static layers.
- Sound: copy the pattern of `snd_flat.py`/`snd_co.py` into `vid/<name>/snd.py`: `import sndlib as L;L.load('<name>','film');globals().update({k:v for k,v in vars(L).items() if not k.startswith('__')})` ... `done('/home/claude/px/vid/<name>/mix.wav',wet_ranges)`. Every visible event gets a matching sound; label typing sounds are automatic; `cut(t)` at every scene change. Percussive and natural textures only, nothing that plays a tune.
- `./finish.sh <name>` -> video.mp4 (adds logo and sound). `./check.sh <name>` -> transcribes it and prints loudness (want about -14 LUFS, peak about -1.5).
- Cover: `ffmpeg -ss <best hook moment> -i vid/<name>/video.mp4 -frames:v 1 -q:v 3 vid/<name>/cover.jpg`.

## Caption: `vid/<name>/caption.txt`
Same shape as `/home/claude/drsigma-social/lessons/001-flat-line/caption.txt`: the hook as a question to the reader, one plain-language explanation, the rule, "Now try this one:" with ONE open question (do not answer it), one line to send it to someone specific, then credits and 5 hashtags starting #EMREE. No em dashes, no website. If you used any organ or skin/head sprite add: "Anatomy models adapted from the HuBMAP Human Reference Atlas, CC BY 4.0". Write it with the Write tool.

## Order of work
1. Look at the reference frames, read flat.py (frame function) and your lesson text. 2. Write film.py scene by scene, stills after each scene. 3. When the real voice is there, prep, fix cue phrases, re-check every label against the words. 4. Self-review on a 40-frame sheet AND on 8 full-size frames: hook readable in 1 s? anatomy real and correctly placed? label overlap? any dead second? anything a doctor would laugh at? Fix. 5. snd.py, full, finish, check, cover, caption. If the voice is not ready when you are, wait with `sleep 240` calls (foreground), up to 100 minutes.
Report back in under 150 words: length, loudness, what each scene shows, anything you are unsure about. Do not claim something looks right unless you looked.
