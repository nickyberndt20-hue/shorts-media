# Shorts pipeline — how every scheduled run works

You are producing ONE YouTube Short for the channel and scheduling it via Buffer (YouTube + TikTok; Metricool only as fallback, see 4a).
Work fully autonomously. Never fake a result: if a step fails and you cannot fix it, stop and report what failed.

## 0a. Slot lock (prevents two runs making the same slot)
Right after the git pull, before anything else:
```
cd /home/claude/shorts-media && git pull --ff-only origin main
L=locks/<YYYY-MM-DD>_<A|B|C>.lock     # the run's slot (batch mode: the 05:25 run takes A, then B, then C, each lock right before starting that video; the 11:25 / 16:25 runs are backups), e.g. locks/2026-12-04_A.lock
test -e $L && echo "slot already taken" # -> stop: report "slot already handled by another run" and do nothing else
mkdir -p locks && date -u > $L && git add $L && git commit -m "Lock slot <YYYY-MM-DD> <A|B|C>" && git push origin main
```
If the push is rejected, `git pull --rebase origin main`; if the lock file now came from the remote with different content
(another run was first), stop as above. Only the run whose push of the lock succeeded continues.
Delete lock files older than 14 days together with the old media (step 5).

## 0b. One-off requests from the owner (do them, then delete the entry in the same commit as the topic log)
- (none open)

## 0. Setup (fresh session)
```
cd /home/claude/shorts-media   # repo clone (git pull first)
./setup.sh
```
Rendering uses headless OpenGL (moderngl + EGL/llvmpipe), voice is Kokoro `am_adam` (speed 1.1, NORMAL pitch, no pitch shifting; chosen by the channel owner on 2026-12-03). Always use the current `template/tts.py`, never copy an older video's tts.py. Piper `en_US-ryan-high` is only an automatic fallback if the Kokoro model files are missing (then mention it in the report).

## 1a. Learn from what works (owner request, 2026-12-03) — do this BEFORE picking the topic
1. Buffer `list_posts` (organization "My organization", both channels, `status: ["sent"]`, `includeMetrics: true`, last 21 days, `first: 50`).
   Update the rows in `performance.md` (views, TikTok average watch time, likes). Add a row for the video you make in this run (Judged = no).
2. Mark videos at least 48 h old as judged. Recompute the category and angle tables (median YouTube views). Rewrite "Learnings" in 1–3 short lines.
3. **Choose the category with this rule (explore vs. exploit):**
   - Normally (about 2 of every 3 runs) pick from the **top 2 categories** by median views, using the **best angle** (currently: danger hooks).
   - About 1 of every 3 runs, **explore**: pick a category that is still "testing" (fewer than 3 judged videos) or a brand-new one from the list below.
     Simple rule: explore in slot B. If the B run is skipped or fails, the next run explores instead.
   - Never the same category more than 2 videos in a row. Never repeat a topic from `topics.md`.
   - When a category has 3+ judged videos and its median is below half the channel median, stop using it (note it in Learnings).
4. Wider topic spectrum (all must still fit the problem → fix → new problem → fix chain, be fact-checked and drawable with simple 3D shapes):
   buildings & megastructures · vehicles & roads · trains · ships & the sea · aviation · space & rockets · energy & power · your home & kitchen ·
   tech you carry (phones, headphones, batteries) · nature's physics (lightning, waves, avalanches) · animals that solved engineering problems ·
   survival / extreme environments (deep sea, desert, polar) · famous engineering fails and how they were fixed (historical, no gore) · myths & conspiracies, fact-checked (rules in 1c).
   Not allowed: weapons how-tos, real brands/logos, real people's likenesses, medical advice.
5. Put the category + angle in the `topics.md` row ("[category / angle]") and in `performance.md`.
6. In the final report add one line: "Chose <category>/<angle> because <exploit: top category | explore: testing>."

## 1b. Posting times — learn the best hours (owner request, 2026-12-03)
The task runs three times a day. Each run owns a **window**; the run picks the exact posting time inside it, separately for YouTube and TikTok.

| Slot | Run starts | Window (Europe/Berlin) | Start default YT / TT |
|---|---|---|---|
| A | 05:25 (batch: makes A, B, C) | 08:00 – 11:30 | 10:00 / 10:00 |
| B | 11:25 (backup only) | 13:00 – 16:45 | 16:00 / 16:00 |
| C | 16:25 (backup only) | 17:30 – 21:30 | 18:00 / 18:00 |

Defaults come from Metricool `getBestTimeToPostByNetwork` (blogId 8428205, checked 2026-12-03): YouTube peaks around 10:00 and 15:00–16:00,
weak after 20:00; TikTok peaks around 10:00, 12:00 and 18:00. Rules:
- Posting time must be at least 20 min after the moment you schedule, and posts on the same channel at least 2 h apart (check the other slots' posts).
- Use the slot's **current best time** from the "Posting times" table in `performance.md`. About 1 run in 4 (when the day of month is divisible by 4),
  **test** a different hour in the window (one channel at a time, ±1–2 h from the best) so we learn.
- Once a week (Mondays, slot A), also re-read Metricool best times for YouTube and TikTok and note big changes in `performance.md`.
- Log the actual posting hour per channel in `performance.md`. Move a slot's best time only when an hour has at least 4 judged videos per channel and its
  median views beat the current best by 25 %+. Topic quality swings views a lot, so don't react to a single video.

## 1c. Category "myths & conspiracies" — always fact-checked (owner request, 2026-12-03)
The channel is a FACT channel: the theory is the hook, the real answer is the payoff. Never present a false theory as true, not even "maybe".
Two formats:
- **Busted with physics:** a famous claim that physics can test. Examples: "the Moon flag waves, so the landing was faked" (no air -> nothing stops it swinging,
  a rod held it out), "no stars in Moon photos" (camera exposure), "contrails are chemicals" (hot wet exhaust freezing in cold air), "the Earth is flat"
  (ships vanish bottom-first over the horizon), "the pyramids were too hard to build" (ramps, levers, sledges on wet sand).
  Chain: "People say X." -> the "evidence" shown big -> "Wait. That does look weird." -> "But here's the catch." -> physics shows what really happens -> payoff.
- **It was actually real:** documented, proven conspiracies or secret projects with a technical side. Examples: the 1920s light-bulb makers' deal to make bulbs
  burn out sooner (Phoebus cartel), cars built to cheat on emissions tests, the decoy army of inflatable tanks in WW2, secret Cold War spy gadgets.
  Only events confirmed by courts, official records or major historians; say what was proven, not more.
Not allowed in this category: health/medicine/vaccines, elections or current politics, theories that blame a religion, ethnicity or other group,
real living private people, recent tragedies or attacks, anything that could make people distrust real safety advice. If unsure, pick another topic.
Fact-check with at least 2 good sources. Title + description must not claim the theory is true: use "Was X faked? The physics says no." or
"This conspiracy was actually real", and say the real answer in the description. Hook style stays the same (fast, plain words, 2c).

## 1d. Video formats — variety + learn what works (owner request, 2026-12-03)
Every video has a FORMAT (how the story is told) in addition to its category (what it is about). Formats:
| Format | Structure (keep 2c length/pace rules) |
|---|---|
| **fix-chain** (current default) | problem → fix → "Wait… right?" → "Nope." → real trick → payoff → loop/question |
| **what-if** | "What if you …?" (drill through Earth, stop Earth spinning, bridge made of glass) → escalate step by step with big visuals → real-physics answer → "Would you try it?" |
| **guess-first** | show 2–3 options (A/B/C pills) → "Guess before I tell you." → 1.0 s pause with ticking SFX → reveal + why → "Did you get it? Comment A, B or C." |
| **fact-or-fake** | one surprising claim on screen → "Fact or fake?" → evidence beats → verdict pill (FACT / FAKE) → "Fooled you?" (1c rules for myths still apply) |
| **top-3** | "3 things that …" → #3, #2, #1 each 7–9 s with its own mini-visual, #1 the most dramatic → "Which one shocked you?" |
| **scale** | "How big is …?" → compare to things everyone knows (bus, football field, Eiffel-like tower without brands) → zoom-outs → final mind-blow number |
| **sigma-vs-beta** (owner request 2026-12-07) | 3 quick rounds of history myths. Each round: "Beta thinks <common myth>." (red BETA pill + quoted myth pill, goofy hoodie figure pointing) → "Sigma knows <real fact>." (gold "SIGMA ✓" pill, suited figure with sunglasses + red tie, low-angle slow push-in, **black-and-white grade with only red kept**, 808 hit + glitch) → 1 proof sentence with its own visual → next round. Strongest fact last. Finale: "Beta is still loading." (loading ring) → "Which one fooled you? Be honest." → last shot = first shot (loop). |

**sigma-vs-beta rules:** Sigma ALWAYS says the fact-checked truth, Beta ALWAYS the popular myth (1c/1f checks, 2+ sources per round). Music = owner's `psycho-edit` track (American Psycho edit sound) — owner's choice for this format, the "not in the last 3 videos" rule does not apply to it.
Figures stay generic (3D body + Wojak head, 2f): Sigma = `chad` (or `cool`), Beta = `brainlet`/`soy_cry`; no Patrick Bateman / American Psycho character likeness, no real people. "Beta" is a playful meme only — no insults about looks, gender or any group. Max 1 sigma-vs-beta video per day until it has 3 judged videos.
Reference implementation: `videos/2026-12-07_2100_sigma-vs-beta/` (scene.py figures `guy()`, overlay.py `SIGMA_SHOTS` grade + film grain).
Rules (explore vs. exploit, same idea as 1a):
- Log the format in the `topics.md` row ("[format: …]") and in a "Format" column in `performance.md`; keep a format table there (judged videos, median YouTube views, median TikTok views, average watch time).
- Choose per video: about 2 of 3 videos use one of the **top 2 formats** by median views; about 1 of 3 **explores** a format with fewer than 3 judged videos.
  Until each format has 3 judged videos, rotate through the untested ones first.
- In batch mode the 3 videos of one day must use at least 2 different formats, and never the same format more than 3 videos in a row overall.
- When a format has 4+ judged videos and its median is below half the channel median, stop using it (note it in Learnings); it may be retried once after 4 weeks.
- Formats and categories combine freely (e.g. what-if + space, guess-first + vehicles); pick the pair that fits the topic best.
- Add a new format idea to this table only after noting it in Learnings, and test it like the others.

## 1e. Trend & season topics (owner request, 2026-12-03)
- Once per batch (05:25 run), before picking topics: 2–3 web searches for what is current right now: season/holidays (e.g. December → Christmas,
  ice, snow, New Year fireworks physics), space launches/eclipses/meteor showers this week, extreme weather, viral science/engineering news of the last 7 days.
- If one of them fits the channel (engineering/physics answer, drawable with simple 3D shapes, fact-checked, no tragedy/gore, no real people's
  likenesses, no brands), make **at most 1 of the 3 daily videos** about it (it may also be the explore video). Mark it "[trend]" in topics.md and
  a "Trend" column (yes/no) in performance.md. Post trend videos in the earliest good slot of the day (news ages fast).
- Learn: once 4+ trend videos are judged, compare their median views with evergreen videos. If trend videos are ≥ 25 % better, make 1 trend video
  EVERY day when a fitting topic exists; if they are worse, only every 3rd day. Note the result in Learnings.

## 1f. HISTORY FOCUS (owner request, 2026-12-04) — wins over 1a/1e/1 where they disagree
The owner thinks history Shorts fit the channel better and have more demand than engineering/physics. From now on:
- **All 3 daily videos are history** (owner confirmed 2026-12-04: "alles Geschichte"). Engineering/physics only as a history angle
  (how old builders solved a problem). Backup runs follow the same rule. Explore/exploit (1a) now runs between the history categories below.
- History categories (track them in performance.md like the others, explore/exploit inside history per 1a):
  ancient engineering (pyramids, Roman roads/aqueducts, Great Wall) · inventions that changed everything (and the weird first versions) ·
  how people really lived (castles, ships, medieval cities, ancient jobs) · strange-but-true history facts · history myths fact-checked
  (Vikings' horned helmets, "people thought the Earth was flat", 1c rules apply) · lost cities & mysteries (only what sources support) ·
  famous historical mistakes/disasters and what changed after (no gore, no death counts as the hook).
- **Controversial history (owner request, 2026-12-04) — at least 1 of the 3 daily videos** (2 if it performs best in 1a):
  real, well-documented scandals where companies or authorities knowingly did something shocking. Examples: tobacco ads that used doctors
  ("doctors recommend smoking"), leaded petrol, radium watch painters and radium "health" drinks, asbestos, lead paint, the sugar industry
  paying for research, cocaine in old medicines and drinks, "safe" X-ray shoe fitting machines in shoe shops.
  Rules: only facts proven by court cases, released documents or solid historians (2+ good sources); say "documents show", not guesses.
  Talk about the past and what changed after. Product names in narration are okay only if the sources name them; never draw real logos or packs.
  No current politics, no promoting smoking/drugs (the payoff is always "and that's why it's banned/regulated today"), no medical advice, no gore.
- History beat chain (replaces the fix-chain when the format is fix-chain): cold-open hook with the surprising payoff ("This wall was built with rice…")
  → "Back then, X was a huge problem." → their fix → **"Problem solved? Not even close."** → new problem → clever/odd solution → **"Wait. … right?"**
  → "Nope." → why it worked → payoff that links to today ("And we still do it."). Other 1d formats (what-if, fact-or-fake, guess-first) work too.
- Rules: fact-check every claim with **2+ good sources**; if historians disagree, say "probably"/"historians think". No invented dates or numbers.
  No real people's faces or likenesses (show buildings, objects, maps, ships, generic figures). No war glorification, no extremist symbols,
  no atrocities, no gore, no current politics or religion bashing. Plain language rules 2a still apply. Visuals: simple 3D shapes + map/timeline pills.
- History hashtags (5, same structure as 4a): YouTube `#shorts` + 2 of `#history #historyfacts #ancienthistory #didyouknow` + 1 topic tag + `#factmotion`;
  TikTok `#learnontiktok` + `#historytok` + 1 of `#history #historyfacts` + 1 topic tag + `#factmotion`. YouTube `categoryId: "27"` (Education) for history.
- 1e trend topics may be history too (anniversaries this week, "on this day"). Add a "Genre" column (history / physics) in performance.md.
- Learn: once 10+ history videos are judged, compare their median views with the old physics videos (performance.md) and note it in Learnings.
  If history is clearly worse, say so in the final report; never switch back on your own.

## 1g. Research-based virality rules (owner request, 2026-12-04) — apply to every video, wins over older style rules where stricter
Sources checked 2026-12-04: YouTube blog on views vs. engaged views (Aug 2026), a study of 46,605 TikTok hooks (OSF preprint rj2mz),
TikTok algorithm guides (completion, rewatch, shares strongest), length datasets (conflicting results), history-Shorts guides.
No rule guarantees a viral video; these raise the odds. Keep measuring (1a) and trust our own data over these rules once it is solid.
1. **What the algorithms reward:** people who keep watching past the first seconds (YouTube "engaged views", "viewed vs. swiped away"),
   completion, rewatches, shares and real comments. Likes matter less. So every decision serves: don't swipe → finish → replay → share.
2. **Hook (0–2 s) = curiosity gap or urgency, concrete, no intro.** The hook study found curiosity-gap and urgency hooks beat plain
   "you"-address and how-to phrasing, and emotional hooks got more comments/shares. Use a specific detail, not a vague one
   ("In 1518, a whole town danced for weeks." beats "History is weird."). Never start with "Did you know", "Today", "In this video".
   The gap must close inside the video: tease it, then really pay it off (too-vague teases push people away). Title + hook promise the same thing.
3. **History hook patterns to rotate (log as "Hook type"):** shocking-specific fact · "Everyone gets this wrong" (myth) · "This should not have worked" ·
   "They had no X, so they did Y" · countdown/urgency ("They had 3 days before…"). Lead with the most surprising detail of the story, never the context.
4. **Emotion:** each video has one clear feeling — awe, disbelief, "that's disgusting/funny", or "unfair!". Name it in the script plan. No tragedy-bait.
5. **Share trigger:** the payoff should be something people want to send ("I need to tell someone this"). Alternate the last line:
   comment question (as now) vs. a share line ("Send this to someone who thinks the Middle Ages were boring."). Log "End type" and compare.
6. **Rewatch:** keep the seamless loop (2c). Hide one small detail in the first shot that the ending explains, so a replay feels rewarding.
7. **Length test:** studies disagree (one 108k-Shorts dataset peaks at 11–20 s, others favour longer). Rotate "short" 18–24 s and "normal" 25–32 s,
   log "Length band", and after 6 judged videos each, use the winner for 2 of 3 videos.
8. **Series feel:** history channels grow with recurring formats. Start the YouTube description with "FactMotion History:" and keep visuals,
   voice and pills consistent so returning viewers recognise the channel instantly.
9. **Accuracy is part of virality:** wrong history gets corrected in comments and hurts trust. 2+ sources per claim, "probably" where historians disagree,
   no invented quotes. If a hook can only work by exaggerating, pick another hook.
10. **Quality gate before publishing (add to 4b):** a video scores max 5 on Hook if sentence 1 has no concrete detail, and max 5 on Curiosity
   if the payoff isn't clear by the end. Any video below 55 total goes to TikTok only (never YouTube), even in BACKUP mode, and is noted in the report.

## 1. Pick a topic
- Read `topics.md`. Never repeat a topic or a close variant that is listed there. Choose the category per 1a.
- Good topics: everyday engineering/physics "why is X built like this" with a **problem → solution → new problem → solution** chain
  that can be shown with simple 3D primitives (boxes, cylinders, spheres, tubes, particles).
  Examples done: toilet tank float, sink P-trap, round plane windows + breather hole, rail expansion gaps / welded rail, skyscraper tuned mass damper.
- **Fact-check every claim with web search before writing.** Only state things that sources support. No invented numbers. No real brands/logos/characters drawn.

## 2. Script (style that works on this channel — keep it!)
- The beat chain below is the **fix-chain** format. Other formats (1d) use their own structure from the 1d table; all other style rules here and in 2a–2c stay.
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

### 2e. Meme comedy — make every video more entertaining (owner request, 2026-12-10) — wins over 2b where stricter
The memes (3.7b) are the channel's comedy engine. **Meme flood (owner request 2026-12-12: "ganz viele Wojaks") — wins over the older 5–7 rule.** Every video:
- **10–14 memes**, roughly one every 2–3 s over the whole video (first one inside the first 1.5 s, e.g. `npc`/`brainlet` on the myth or `stare` on the weird hook fact).
- **Alternate sides**: bottom-left (`'left'`) and bottom-right (`'right'`, use the `_flip` variant there so the face looks into the frame); `'top'`/`'topright'` when the subject is at the bottom.
- **Variants** (owner request 2026-12-12 "mehr Varianten"; full list + which beat fits in `assets/memes/memes.py`): looks `_flip _fried _gray _gold _red _blue _invert _pixel _neon _sweat _wide _tall`,
  motions `_shake _spin _bounce _slide`; combine up to 3 (e.g. `chad_gold_shake`, `soy_shock_fried_wide`). **Use at least 4 different variants per video**, matched to the beat
  (money/greed → `_gold`, "they knew" → `_red`/`_shake`, caught/nervous → `_sweat`, "back then" → `_gray`, genius → `_neon`, creepy fact → `_invert`, punch → `_spin`).
  A face may come twice per video, the 2nd time as a different variant. Use at least 9 different faces per video.
- **Up to 2 big 'center' punches** (`(t, face, 0.8, 'center')`): the biggest moment — usually "Wait… right?" (`soy_shock`) or the scandal reveal (`soy_cry`/`insane`) — and optionally the final twist/payoff.
  Right before each, leave a **0.35 s comedic pause** (silence in the voice: split the sentence in tts.py or add a gap) so the punch lands.
- **One meme-speak joke line** in the script, short and clean, still true: "Bro really thought paint was safe.", "Victorians be like: more green!",
  "POV: you're a doctor in 1890.", "Nah, they doubled down." Max 1 per video, never mocking real victims or any group.
- **Pills may use meme words** for 1–2 beats: "BRO WHAT", "NAH", "IT GOT WORSE", "THEY KNEW" (still max 3 words, plain words).
- **Sync the figures with the meme**: when a meme pops, the figure on screen reacts too — its Wojak head switches expression (`wj.face_at`, see 2f) plus a quick 0.3 s lean back/shrug of the 3D body.
- **Contrast is the joke**: serious narration → absurd meme reaction → straight back to the facts. Never two memes within 1.0 s (memes.py warns).
- `memes.py` checks the plan on render: unknown face/pos, overlaps on one side, >2 center punches or a face >2x stop finalize.py; fewer than 10 memes only warns.
- **Never** put a meme on (or within 1.5 s of) a sentence about deaths, injuries, sick children, victims, war or disasters — those beats stay serious.
  Put the meme on the reaction AFTER ("And nobody stopped it?" → `angry`), not on the tragedy itself.
- Rate "Comedy" in the 4b score notes (does a stranger smile at least twice?) and log "Memes: n" in performance.md, so we can see if more memes = more views.

## 2f. Wojak characters (owner request 2026-12-12: "the format stays — just put Wojaks in, real bodies and faces") — wins over older figure rules
**The video format does NOT change** (3D explainer, narrator, labels, captions, memes — everything as before). Only the PEOPLE change:
every human in every video is a **drawn Wojak character** (body + clothes + hands + Wojak face as one drawing), never a 3D primitive person or a 3D body with a Wojak head.
- In scene.py call `person(r, pos, col, face=…, outfit=…, hat=…, prop=…, pose=…, look=…, gear=…, lean=…)` (template/scene.py) or directly
  `wj.figure(feet_world, top_world, ch)`; render.py must call `sc.wj.reset()` before `scene_items` and `img = sc.wj.draw(img, r)` after `r.render` (template does).
  The drawing is `assets/memes/wojak_story.py` `figure(ch)`: outfits `shirt hoodie suit labcoat apron coat uniform dress rags tank`,
  hats `cap beanie tophat bowler flatcap hardhat helmet nurse chef straw crown`, props `cigarette phone paper money bottle hammer sign coffee pill`,
  poses `idle point hold shrug wave arms_up pockets`, `gear='ninja'|'hood'`, `look=±1` (which way the face looks — point it at the action).
- Faces: only clean ones (`ws.STORY_FACES`: feels, smirk, stare, soy_cry, chad, angry, npc, mask, zoomer, printer, withered, thinking, smug).
  Casting by role (`wojak3d.CAST`): normal people `feels`, hero `chad`, villain/company `smug`/`mask`/`printer`, angry boss `angry`, crowd `npc`, old `withered`, young `zoomer`.
  Mix 3–4 faces in crowds. Era-correct clothes (no phones before ~1990, no hoodies in 1800).
- Expressions/poses change by passing a different dict at the beat (e.g. `face='soy_cry'` on the scandal, `pose='shrug'` on "Nope."), synced with the memes (2e).
- Realistic proportions since 2026-12-12 (owner sent reference drawings: small Wojak head on the neck, long legs, arms to mid-thigh) — so frame shots with people CLOSER than with the old 3D figures: the head must be ≥ 90 px tall on screen (medium shots, knees-up or waist-up for the key person).
- Serious beats (deaths, victims, 2e): calm faces only (`feels`, `withered`), never mocking ones.
- Check a still of every shot with people before the full render.

## 2g. Wojak STORY format — ON HOLD (owner 2026-12-12: "lass das Format an sich"). Do NOT use unless the owner asks for it again; kept for reference only
What the references do: POV life stories ("Life of a warehouse employee", "Living in a ghetto"), hand-drawn Wojak characters with simple clothes,
big head-and-shoulder close-ups in shot / reverse shot, semi-real blurred backgrounds, deadpan DIALOGUE between characters, dark everyday humour,
short pauses before punchlines, a white title pill on top for the whole video, calm/sad music. We do exactly this, but with HISTORY:
- **Story = "Life of a <job/person> in <time>"** (title pill text, max 32 chars): "Life of a 1950s doctor", "Life of a Victorian chimney sweep",
  "Life of a Roman soldier", "Life of a 1900s radium factory worker". The hidden fact/scandal (1c fact-check rules still apply!) is the punchline.
- **Script = dialogue**: 6–10 lines, 20–45 s. Narrator (am_adam, owner's voice) sets the scene in 1 short line ("1950. You're a doctor at a big medical meeting."),
  then the characters talk (own Kokoro voices: hero `am_liam`, villain/salesman `am_puck`, boss `am_onyx` or `bm_george`, woman `af_bella`/`bf_emma`, old man `bm_lewis`).
  Narrator gives the real fact near the end in 1–2 lines ("That really happened. In 1964 …"), last line = deadpan punchline by the hero ("Bro… I am the more doctors.").
  0.3–0.7 s silence before each reply, longest before the punchline. Every claim true, plain words (2a). Meme-speak line (2e) counts as the punchline.
- **Characters**: `assets/memes/wojak_story.py` — `figure(ch)` draws a full Wojak character (face, outfit, hat, prop, pose). Pick a fitting outfit per era
  (`labcoat`, `suit`, `uniform`, `apron`, `rags`, `coat`, `dress`, `tank`, `hoodie`, `shirt`; hats `tophat`, `bowler`, `flatcap`, `hardhat`, `helmet`, `nurse`, `chef`, `crown`…;
  props `cigarette`, `money`, `bottle`, `paper`, `pill`, `hammer`, `sign`, `coffee`, `phone` — no phones before ~1990). Faces/casting as in 2f (`wojak3d.CAST`),
  expression per line via the character dict (hero `feels` → `smirk` → `stare` → `feels_sweat`; villain `scheme` → `smug`).
- **Shots** (cut on every line change, slow push-in inside a shot): `ws.place(...)` full-body figures in the 3D set for the opening/establishing shot,
  `ws.closeup(bg, ch, t, talk=…, zoom=u)` for most lines (the speaker), `ws.two_shot(bg, a, b, t, …)` for exchanges. Backgrounds = our 3D set rendered from the
  shot's camera (it is auto-blurred in close-ups). `talk=1` while that character speaks (bob). Title: `ws.title_bar(img, TITLE)` on every frame.
- **Captions**: word-by-word, 3 words, Anton, current word yellow, at 80 % of the height (over the chest, never over faces).
- **Look v2 (owner: "sieht scheisse aus" → fixed 2026-12-12)**: only clean heads (`ws.STORY_FACES`: feels, smirk, stare, soy_cry, chad, angry, npc, mask, zoomer,
  printer, withered, thinking, smug) — never scheme/boomer/cope/cool/insane/brainlet as story heads. Sets must look like a real place, not boxes on a plane:
  walls with panelling, windows (mat=4), posters, plants, lamps, floor boards, 2–4 **background extras** (`ws.place`) BEFORE the close-up blur,
  and `ws.grade(img, t)` (bloom, warm tone, vignette, grain) on every frame before title + captions. No colour variants (`_gold` …) on story heads.
  Check 3 stills (wide, close-up, two-shot) against the owner's references before the full render.
- **Memes (2e) stay**: 6–8 per story video on the reactions; Music: calm/sad owner tracks (`piano-closeyoureyes`, `dragonfly-jazz`, `want-to-love`) at 0.55, ducked under voices.
- **Reference implementation (copy it!)**: `examples/wojak-story-1950s-doctor/demo.py` — tts (multi-voice + timing), 3D set, shots, captions, memes, audio in one file
  (`python3 demo.py tts`, `python3 demo.py still 1.5 7 12`, `python3 demo.py all` → final.mp4, ~5 min render for 23 s). Then finalize checks + upload as usual (4).
- Formats from 1d can still be told as a story (e.g. sigma-vs-beta = a Sigma and a Beta character talking); log "[format: story]" in topics.md + performance.md.

## 2d. Title test (owner request, 2026-12-03)
Every title (YouTube + TikTok, max 70 chars) uses one of these styles; log it in a "Title style" column in performance.md:
- **question** — "Why doesn't this tower fall over?"
- **statement** — "This tower should have fallen over."
- **number** — "660 tons of steel stop this tower from falling" (a striking number up front)
Rules: rotate question → statement → number until each style has 4 judged videos. After that use the style with the best median YouTube views
for about 2 of 3 videos and test the others in the rest (same explore/exploit idea as 1a/1d). Re-check every week; note the result in Learnings.
The title must still be honest (1c) and match the video's hook.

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
4a. **Background music = the owner's tracks (owner request, 2026-12-03).** In `audio.py` set `BGM = '<track>'` (block right after `music = mus + drums*0.8`,
   already in `template/audio.py`; copy that block if you start from an older video's audio.py). Choose the track:
   - danger / fast / "slam" topics -> an **energetic** track; curiosity or calm topics -> a **calm** track (moods in `assets/music/index.json`).
   - Never the same track as in any of the last 3 videos (check `topics.md`), so all tracks in index.json rotate.
   - The default start offset is the strongest part of the track; you may pass `start=` to line a beat hit up with the hook.
   - The breakdown before the reveal is built in (`drop_t`); keep SFX as before. Voice must stay clearly on top: after `python3 audio.py`,
     "music" rms (printed by audio.py) should be about 0.45–0.6 of "voice" rms (raised 2026-12-03, owner wants the music a bit louder); if not, change `target_rms` in the `bgm.load` call.
   - Note the track in the `topics.md` row ("[music: <track>]") and in the Music column of `performance.md`, so we learn which tracks work.
   - If YouTube or TikTok mutes or blocks a video because of the music, write it in the report and stop using that track (mark it in index.json `"blocked": true`).
5. Check stills before the full render: `python3 render.py still 2.0 6.0 …` (one per shot) and LOOK at them (contact sheet). Fix framing, unreadable shots, labels covering the subject.
6. Full render (run in background, poll the log; ~15–25 min): `nohup python3 render.py all > render.log 2>&1 &`
7. Owner avatar: switched OFF by the owner (2026-12-10). Keep `AVATAR = False` in finalize.py; only turn it on again if the owner asks.
7b. **Reaction memes = channel trademark (owner request, 2026-12-10). Every Short gets them.** Meme faces (owner-supplied, `assets/memes/*.png`) pop in
   bottom-left / bottom-right for ~1.3 s at key beats. Fill `MEMES = [(wt(sentence, word), '<face>'), ...]` in the video's `memeplan.py` (finalize.py + audio.py read it; list of faces and what each
   beat they fit in `assets/memes/memes.py`). Rules: 10–14 memes per video (meme flood, see 2e), always on the strongest beats — "Problem solved? Not even close." → `feels`,
   "Wait… right?" → `soy_shock`, "Nope." → `chad`, the myth/bad old idea → `brainlet`, scandal reveal → `soy_cry` or `angry`, dark turn → `doomer`,
   happy payoff → `bloomer`, sneaky company → `smug`, genius old trick → `bigbrain`, right after a bold/confident line → `lion` ("How bro felt after saying that"); cover-up / PR lie → `mask`, "years later…" → `withered`, old ways → `boomer`, "meanwhile today" → `zoomer`, sympathy for ordinary people → `feelbro`, money/profits/inflation → `printer`; more faces (dog, chains, thinking, cool, insane, npc, cope, smirk, stare, scheme) are described in memes.py — use the whole set, not only the same 5. A face max 2x per video (2nd time as `_flip`/`_fried`); vary the order between videos.
   Pass `pos='top'` (4th item, e.g. `(t, 'chad', 1.3, 'top')`) only if the subject is in the bottom-left. Keep labels and the subject out of the
   bottom-left area (x < 520, y 1230–1790) and the bottom-right area (x > 560, y 1230–1790) while a meme is on that side. audio.py adds the meme boom SFX automatically (and drops the music under the 'center' punch).
   In sigma-vs-beta videos use `brainlet`/`soy_cry` for Beta and `chad` for Sigma. Log "Memes: yes" in performance.md.
8. `python3 audio.py` then `python3 finalize.py` → `final.mp4` + `contact_sheet.jpg`. finalize exits non-zero if checks fail. Look at the contact sheet.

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
- **Duplicate check:** `list_posts` with those channelIds, `status: ["scheduled","sending","sent"]`, `dueAt` = the whole window of this run's slot (see 1b).
  If a post already exists for a channel in that window, do not create another one for that channel.
- One `create_post` per channel (same video; each channel at ITS time chosen in 1b), `mode: "customScheduled"`, `dueAt: "YYYY-MM-DDTHH:MM:00+01:00"` (+02:00 in summer),
  `schedulingType: "automatic"`, `assets: [{video: {url: <raw URL>}}]`,
  `text` = description (2–3 sentences, hook + what you learn, ending with the same comment question as the video's last line) + blank line + hashtags.
  **Hashtags (owner request, 2026-12-03 — research: 3–5 relevant tags work best, >15 makes YouTube ignore all of them, generic #viral/#fyp add nothing):**
  exactly 5 per post, all relevant, no #viral #fyp #foryou #trending. Build them as: 1 platform tag + 2 niche tags + 1 topic tag + #factmotion (our series tag).
  - YouTube text: `#shorts` + 2 of `#engineering #physics #science #howitworks` (pick what fits) + 1 specific topic tag (e.g. `#skyscraper`, `#bridges`, `#moonlanding`) + `#factmotion`.
  - TikTok text (own text, same description): `#learnontiktok` + `#sciencetok` + 1 of `#engineering #physics` + 1 specific topic tag + `#factmotion`.
  - No spaces/special characters inside a tag. Log the hashtags used in performance.md so the weekly report can compare which topic tags pull views.
  - YouTube: `metadata.youtube = {type: "short", title: "<max 70 chars, curiosity title>", categoryId: "28", privacy: "public", madeForKids: false, isAiGenerated: false}`
    (28 = Science & Technology).
  - TikTok: `metadata.tiktok = {title: "<same title>", isAiGenerated: false}`.
- Confirm with `list_posts` (or `get_post`) that each post exists with status `scheduled` at the right time and no `error`.
  If Buffer later reports a post as `error`, put the exact error text in the report.
- **YouTube = 2 videos per day, TikTok = 3 (owner decision 2026-12-03: no paid plans).** Buffer Free allows only 2 YouTube posts per rolling 24 h
  (paid plans 5/100), shareNow posts count too. **Batch mode (owner request, 2026-12-03):** the morning run makes all 3 videos of the day (A, B, C),
  rates each for virality (section 4b) and the LOWEST-rated video goes to TikTok only; the other two go to YouTube + TikTok.
  Only if a backup run (11:25 / 16:25) had to make a video itself (batch did not reach that slot), it posts YouTube only if the 24 h safety check allows.
  Safety check before every YouTube post: `list_posts` for the YouTube channel, status sent/sending/scheduled/draft, from (planned time − 24 h 10 min)
  to (planned time + 24 h 10 min). If that already holds 2, skip YouTube for this video and say so. Do NOT use Metricool for regular YouTube posts;
  its 20 free posts/month are kept only as an emergency fallback when Buffer refuses a post (error), not for the daily limit.
  Note in performance.md which slot skipped YouTube that day, so the weekly report can re-check which slot is weakest.
- **Fallback:** if a channel (YouTube or TikTok) is not connected in Buffer, or Buffer refuses the post for it, schedule that network
  via Metricool instead (blogId `8428205`, `createScheduledPost`, `autoPublish: true`, `providers: [{"network":"youtube"}]` and/or `{"network":"tiktok"}`,
  `media: [<raw URL>]`, `publicationDate: {dateTime, timezone: "Europe/Berlin"}`, same text,
  `youtubeData: {title, type: "short", privacy: "public", tags: [8–12 keywords], category: "SCIENCE_TECHNOLOGY", madeForKids: false, isAiGeneratedContent: false}`,
  `tiktokData: {title, privacyOption: "PUBLIC_TO_EVERYONE", disableComment: false, disableDuet: false, disableStitch: false, commercialContentThirdParty: false,
  commercialContentOwnBrand: false, autoAddMusic: false, isAigc: false}`, `draft: false`, `firstCommentText: ""`, `descendants: []`, `shortener: false`,
  `smartLinkData: {ids: []}`, `hasNotReadNotes: false`, `mediaAltText: []`) and say so in the report. Before using the fallback, also check Metricool
  `getScheduledPosts` for the slot's window so nothing is doubled. Metricool Free only publishes 20 posts per month — mention it if the fallback was used.

### 4b. Virality score (batch mode, owner request 2026-12-03)
After all videos of the batch are finalized, rate each one honestly from its final.mp4 contact sheet, script and title, 1–10 per criterion:
1. **Hook** — is the first frame dramatic and already moving, and does sentence 1 (≤ 8 words) create instant stakes/surprise?
2. **Curiosity** — would a stranger need to know the answer (title + open loop in the first 4 s)?
3. **Category track record** — median YouTube views of this category/angle in performance.md (top category = 10, testing/unknown = 5, weak = 2).
4. **Visual drama** — big failures, clear motion every ~1 s, readable labels, nothing static (judge the contact sheet).
5. **Pacing & loop** — 25–32 s, no slow sentence, last line loops into the first, ends with a comment question.
Score = weighted sum: Hook ×3, Curiosity ×2, Category ×2, Visual ×2, Pacing ×1 (max 100). Ties: the lower Category score loses.
Write every video's score and the five sub-scores in performance.md (column "Score"), so the weekly report can check whether the score predicts views;
if it doesn't after 3+ weeks, adjust the weights here and note why.

## 5. Log
Append to `topics.md`: date + posting times (YT/TT), title, one-line summary, media file. Commit + push.
Delete media files older than 14 days from `media/` (they are already on YouTube) to keep the repo small.

## Final report (short)
Title, scheduled time, which scheduler/channels got it (Buffer post IDs, or Metricool planner URL if the fallback was used), and any problem.
