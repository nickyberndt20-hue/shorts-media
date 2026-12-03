# Shorts pipeline — how every scheduled run works

You are producing ONE YouTube Short for the channel and scheduling it via Buffer (YouTube + TikTok; Metricool only as fallback, see 4a).
Work fully autonomously. Never fake a result: if a step fails and you cannot fix it, stop and report what failed.

## 0a. Slot lock (prevents two runs making the same slot)
Right after the git pull, before anything else:
```
cd /home/claude/shorts-media && git pull --ff-only origin main
L=locks/<YYYY-MM-DD>_<HHMM>.lock      # the publishing slot, e.g. locks/2026-12-02_0800.lock
test -e $L && echo "slot already taken" # -> stop: report "slot already handled by another run" and do nothing else
mkdir -p locks && date -u > $L && git add $L && git commit -m "Lock slot <YYYY-MM-DD> <HHMM>" && git push origin main
```
If the push is rejected, `git pull --rebase origin main`; if the lock file now came from the remote with different content
(another run was first), stop as above. Only the run whose push of the lock succeeded continues.
Delete lock files older than 14 days together with the old media (step 5).

## 0b. One-off requests from the owner (do them, then delete the entry in the same commit as the topic log)
- **AURA VIDEO (owner request, 2026-12-03) — do this as the NEXT Short instead of a normal explainer.**
  Use the owner's sound `assets/aura/sound.m4a` (30.0 s, already cut; beat map in `assets/aura/beats.json`:
  short build 0–2.48 s, **big drop at 2.48 s**, ~148 BPM feel, strong hits listed in `strong_hits`). After this video, delete `assets/aura/` and this entry.
  - Style = "aura edit": **no voice-over (skip TTS)**, the sound is the ONLY audio (optionally a whoosh/impact SFX on the drop, quiet).
    Dark, cinematic, near black-and-white (desaturated, crushed blacks, film grain, slight vignette), slow-motion camera moves,
    heavy contrast, light rays / dust particles / glow. Feels epic and mysterious, not explanatory.
  - Concept: **"Engineering's quiet legends"** — 4–6 hero shots of engineering parts from earlier videos, each introduced like a character
    with a big, wide-letter-spaced title + small subtitle, e.g. `THE BALL` / `- aka tuned mass damper`, `THE SPIRAL` / `- aka helical strakes`,
    `THE WALL` / `- aka watertight bulkhead`, `THE CONE` / `- aka coned train wheel`, `THE WEDGE` / `- aka elevator safety gear`.
    Reuse/adapt the 3D models from those `videos/*/scene.py` folders. Each hero gets one dramatic moment (the ball swings against the sway,
    the wedge bites the rail with sparks, etc.).
  - Timing: 0–2.48 s = slow, dark tease (silhouette of the first hero, title not yet shown); **hard cut + white flash exactly on the drop**;
    after that cut on the beats/strong hits (a shot change ~every 0.8–1.6 s, flashes/zooms on strong hits), each title pops in on a strong hit.
    Last ~3 s: all heroes in quick 0.4 s flashes, end card `ENGINEERING` / `- aka the reason you're alive`, cut on the fade at 30 s.
  - Video exactly 30.0 s, 1080×1920, same render pipeline; `finalize.py` checks that need voice/timing can be skipped for this one.
  - Title e.g. "Engineering parts with insane aura", description 1–2 sentences + hashtags `#shorts #aura #engineering #edit #physics`.
    Log it in `topics.md` as an aura edit (not a new topic).
  - Note for the report: the sound comes from someone else's TikTok edit; mention any copyright/Content-ID claim if Buffer or YouTube reports one.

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
(Do NOT commit shots/, wav files, stills.)

### 4a. Schedule with Buffer (owner decision, 2026-12-02 — Buffer replaces Metricool as the main scheduler)
Buffer Free has no monthly post cap (only max 10 scheduled posts per channel at a time), Metricool Free publishes only 20 posts/month.
- `get_account` → organization **"My organization"** (`6b0f98806cf90edc0bf2e801`), timezone Europe/Berlin. Use its `currentTime` for "now".
- `list_channels` (that organization) → take the channel IDs whose `service` is `youtube` and `tiktok`. Never guess IDs.
  Known (2026-12-02): YouTube "FactMotion" `6b0f99748541f09ecb15ea7b`, TikTok "factmotion01" `6b0f995b8541f09ecb15e921` — still confirm with list_channels.
- **Duplicate check:** `list_posts` with those channelIds, `status: ["scheduled","sending","sent"]`, `dueAt` = slot ± 30 min.
  If a post already exists for a channel in that window, do not create another one for that channel.
- One `create_post` per channel (same video, same slot), `mode: "customScheduled"`, `dueAt: "YYYY-MM-DDTHH:MM:00+01:00"` (+02:00 in summer),
  `schedulingType: "automatic"`, `assets: [{video: {url: <raw URL>}}]`,
  `text` = description (2–3 sentences, hook + what you learn) + blank line + 5–8 hashtags (#shorts first, then topic tags like #engineering #physics #howitworks).
  - YouTube: `metadata.youtube = {type: "short", title: "<max 70 chars, curiosity title>", categoryId: "28", privacy: "public", madeForKids: false, isAiGenerated: false}`
    (28 = Science & Technology).
  - TikTok: `metadata.tiktok = {title: "<same title>", isAiGenerated: false}`.
- Confirm with `list_posts` (or `get_post`) that each post exists with status `scheduled` at the right time and no `error`.
  If Buffer later reports a post as `error`, put the exact error text in the report.
- **Fallback:** if a channel (YouTube or TikTok) is not connected in Buffer, or Buffer refuses the post for it, schedule that network
  via Metricool instead (blogId `8428205`, `createScheduledPost`, `autoPublish: true`, `providers: [{"network":"youtube"}]` and/or `{"network":"tiktok"}`,
  `media: [<raw URL>]`, `publicationDate: {dateTime, timezone: "Europe/Berlin"}`, same text,
  `youtubeData: {title, type: "short", privacy: "public", tags: [8–12 keywords], category: "SCIENCE_TECHNOLOGY", madeForKids: false, isAiGeneratedContent: false}`,
  `tiktokData: {title, privacyOption: "PUBLIC_TO_EVERYONE", disableComment: false, disableDuet: false, disableStitch: false, commercialContentThirdParty: false,
  commercialContentOwnBrand: false, autoAddMusic: false, isAigc: false}`, `draft: false`, `firstCommentText: ""`, `descendants: []`, `shortener: false`,
  `smartLinkData: {ids: []}`, `hasNotReadNotes: false`, `mediaAltText: []`) and say so in the report. Before using the fallback, also check Metricool
  `getScheduledPosts` around the slot so nothing is doubled. Metricool Free only publishes 20 posts per month — mention it if the fallback was used.

## 5. Log
Append to `topics.md`: date/slot, title, one-line summary, media file. Commit + push.
Delete media files older than 14 days from `media/` (they are already on YouTube) to keep the repo small.

## Final report (short)
Title, scheduled time, which scheduler/channels got it (Buffer post IDs, or Metricool planner URL if the fallback was used), and any problem.
