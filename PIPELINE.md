# Shorts pipeline — how every scheduled run works

You are producing ONE YouTube Short for the channel and scheduling it via Metricool.
Work fully autonomously. Never fake a result: if a step fails and you cannot fix it, stop and report what failed.

## 0. Setup (fresh session)
```
cd /home/claude/shorts-media   # repo clone (git pull first)
./setup.sh
```
Rendering uses headless OpenGL (moderngl + EGL/llvmpipe), voice is Piper `en_US-ryan-high` (NORMAL pitch, no pitch shifting, `--length-scale 0.86`).

## 1. Pick a topic
- Read `topics.md`. Never repeat a topic or a close variant that is listed there.
- Good topics: everyday engineering/physics "why is X built like this" with a **problem → solution → new problem → solution** chain
  that can be shown with simple 3D primitives (boxes, cylinders, spheres, tubes, particles).
  Examples done: toilet tank float, sink P-trap, round plane windows + breather hole, rail expansion gaps / welded rail, skyscraper tuned mass damper.
- **Fact-check every claim with web search before writing.** Only state things that sources support. No invented numbers. No real brands/logos/characters drawn.

## 2. Script (style that works on this channel — keep it!)
- English, 11–13 short sentences, 25–32 s total (see 2c).
- Sentence 1 = cold-open hook that shows the payoff/danger first ("Heat did this to a train track…", "This giant ball is the only reason…").
- Then: "If you do X, Y happens." → problem → "The old fix? …" → **"Problem solved? Not even close." / "Not really."** → new problem
  → "So engineers did something (wild/insane)." → reveal → **"Wait. … right?"** → **"Nope." / "Exactly."** → trick explained → payoff → loop/CTA line
  ("Now you'll notice it every time.", "Next time you're up high…").
- Punchy, spoken, no filler.

### 2a. Plain language — everyone must understand it (owner request, 2026-11-30)
- Write like you're explaining it to a 10-year-old friend. Everyday words only.
- No jargon. If a technical term is the point of the video, say the plain version FIRST and the name once after it
  ("steel walls across the ship — engineers call them bulkheads"), then keep using the plain words. Never stack two terms in one sentence.
- Max ~12 words per sentence, one idea per sentence. No passive voice, no "which/whereby" clauses.
- Numbers only if they are vivid ("as heavy as 100 cars"); otherwise leave them out. No units like kV, MPa, %.
- Explain every "why" with an everyday comparison (ice cube tray, garden hose, shaking a soda can, pushing a swing).
- Read the script out loud in your head: if any word would make a kid ask "what's that?", replace it.
- On-screen pills use the same simple words (e.g. "WATER GETS IN", not "INGRESS"; max 3 words).

### 2b. More entertaining (owner request, 2026-11-30)
- Hook in the first 2 s with real stakes or a surprise the viewer can picture ("This tiny hole should sink the whole ship."). Talk to the viewer: "you".
- Make it feel like a story with a villain (water, heat, wind…) that keeps fighting back after each fix.
- Add ONE light joke / playful line per video (e.g. "The water had other plans.", "Engineers were not amused."). Keep it short and clean.
- Exaggerate the visuals: when something fails, show it big (big splash, dramatic tilt, wobble, crash) with a matching funny/strong sound effect.
- Every sentence needs visible motion or change on screen — no static shots. Use more punch-ins on the key word and a quick pop/whoosh for every pill.
- Keep it fast: aim for 35–45 s; cut any sentence that doesn't move the story.
- End with a loop line or a simple question that invites comments ("Would you have trusted those doors?").

### 2c. Built for short attention spans (owner request, 2026-12-02) — overrides 2/2b where stricter
- **Length: 25–32 s, 11–13 sentences, max ~9 words each.** Cut setup sentences ruthlessly; if a sentence only explains, merge or drop it.
- **First frame = the most dramatic moment** (the failure at full size: chimney mid-wobble, ship tilting, track kinked), already moving,
  with the first caption word on screen at 0.0 s. Sentence 1 ≤ 8 words. No establishing shot, no calm start.
- **Open loop in the first 4 s:** sentence 2 teases the payoff ("The fix looks totally useless.", "And the fix is even weirder.")
  so viewers stay to see it. Re-hook at ~50% with "Wait." / "But here's the catch." and a pattern interrupt.
- **Something changes on screen every ~1 s:** sentences longer than ~1.3 s get a second camera keyframe/hard cut mid-sentence
  (split the shot or add a punch-in on the key word). Never hold the same framing > 1.5 s.
- **Pattern interrupt every ~5 s:** alternate glitch, white flash, quick zoom, colour shift, or a 0.3 s freeze on the key word.
- **Exaggerate failures 2×** vs. before (bigger tilt/wobble/splash, camera shake), always with a strong SFX.
- **No dead air:** TTS `GAP = 0.06` (template default), breakdown before the reveal ≤ 1.2 s, SFX on every cut and pill.
- **Big centre pills** for the 3–5 key beats (problem, "NOT EVEN CLOSE", reveal, "NOPE/EXACTLY", payoff), placed so they never cover the subject.
- **Seamless loop:** the last sentence should flow back into the first (e.g. ends "…and that's why" → first line), and the last shot
  should look close to the first shot so the replay feels continuous. The ending must not slow down; cut on the last word + 0.4 s.

## 3. Build the video
```
mkdir -p videos/<YYYY-MM-DD>_<HHMM>_<slug> && cp template/*.py videos/<...>/ && cd videos/<...>
```
1. `tts.py`: replace the `S = [...]` list with the script, run `python3 tts.py` → `voice.wav`, `timing.json` (prints sentence times).
2. `scene.py`: rewrite for the new topic. Keep the framework from the template (`wt()`, `NAMES` one shot per sentence, `SHOT_T`, `shot_of`, `camera()` with punch-in + impact shake, `IMPACTS`, `GLITCH`, `SHADOW`, `scene_items`, `particles`, `arrows`, `anchors`).
   Look at `template/scene.py` (skyscraper) and `examples/rail/scene.py` (rail) for patterns. Materials in `gl3d.py`:
   `mat=1` tiles, `2` hull panel with heatmap, `3` frosted glass, `4` sky dome, `5` gravel, `6` glass facade windows; `alpha<1` = transparent (use `order`).
3. `overlay.py`: rewrite the `LABELS` list (anchored pills `L(...)` and big centre pills `BIG(...)` timed to words via `wt(sentence, word)`).
4. `audio.py`: keep the beat/music + helpers; replace the topic-specific sound events block (before `mix = voice`). Breakdown/riser should drop into the reveal.
5. Check stills before the full render: `python3 render.py still 2.0 6.0 …` (one per shot) and LOOK at them (contact sheet). Fix framing, unreadable shots, labels covering the subject.
6. Full render (run in background, poll the log; ~15–25 min): `nohup python3 render.py all > render.log 2>&1 &`
7. `python3 audio.py` then `python3 finalize.py` → `final.mp4` + `contact_sheet.jpg`. finalize exits non-zero if checks fail. Look at the contact sheet.

## 4. Upload + schedule
```
cp final.mp4 /home/claude/shorts-media/media/<YYYY-MM-DD>_<HHMM>_<slug>.mp4
cd /home/claude/shorts-media && git add media videos/<...>/*.py topics.md && git commit -m "Short: <title>" && git -c push.negotiate=true push
curl -sI https://raw.githubusercontent.com/nickyberndt20-hue/shorts-media/main/media/<file>.mp4 | head -1   # must be 200
```
(Do NOT commit shots/, wav files, stills.) Then Metricool `createScheduledPost`:
- `blogId`: `8428205`, timezone `Europe/Berlin`, `date` = slot time today (08:00, 13:00 or 21:00, ISO with +01:00 / +02:00 in summer).
- `info`: `autoPublish: true`, `providers: [{"network":"youtube"}]`, `media: [<raw URL>]`, `publicationDate: {dateTime: "YYYY-MM-DDTHH:MM:00", timezone: "Europe/Berlin"}`,
  `text` = description (2–3 sentences, hook + what you learn) + blank line + 5–8 hashtags (#shorts first, then topic tags like #engineering #physics #howitworks),
  `youtubeData: {title: "<max 70 chars, curiosity title>", type: "short", privacy: "public", tags: [8–12 keywords], category: "SCIENCE_TECHNOLOGY", madeForKids: false, isAiGeneratedContent: false}`,
  `draft: false`, `firstCommentText: ""`, `descendants: []`, `shortener: false`, `smartLinkData: {ids: []}`, `hasNotReadNotes: false`, `mediaAltText: []`.
- Confirm with `getScheduledPosts` that the post exists at the right time.

### 4a. TikTok too (owner request, 2026-12-02)
- Every Short also goes to TikTok, in the SAME `createScheduledPost` call (same video, same slot time).
- First call Metricool `getBrandSettings` and look at brand 8428205's `networksData`. If it contains a TikTok entry:
  - `providers: [{"network":"youtube"}, {"network":"tiktok"}]`
  - add `tiktokData: {title: "<same as YouTube title>", privacyOption: "PUBLIC_TO_EVERYONE", disableComment: false, disableDuet: false,
    disableStitch: false, commercialContentThirdParty: false, commercialContentOwnBrand: false, autoAddMusic: false, isAigc: false}`
  - `text` is used as the TikTok caption too (it already has hook + hashtags; keep it under ~2,000 characters).
- If TikTok is NOT connected in Metricool: post to YouTube only as before, do not fail the run, and add one line to the final report:
  "TikTok not connected in Metricool (brand 8428205) — posted YouTube only."
- If Metricool rejects the post because of the TikTok part, retry once with YouTube only and report the exact TikTok error.
- Duplicate check (step 3 of the task): count a slot as taken if a YouTube post is already scheduled within 30 min of it.

## 5. Log
Append to `topics.md`: date/slot, title, one-line summary, media file. Commit + push.
Delete media files older than 14 days from `media/` (they are already on YouTube) to keep the repo small.

## Final report (short)
Title, scheduled time, Metricool planner URL, and any problem.
