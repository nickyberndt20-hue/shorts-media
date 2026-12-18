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

## 0c. TWO-WEEK TEST 2026-12-19 to 2027-01-01 (owner decision, 2026-12-18) — wins over EVERY other section where they disagree
Why: views fell. YouTube median: physics-era videos ~1,720 (17 videos) vs. history ~1,230 (20 videos); the only 10k+ pipeline hits were Moon flag and
elevator cable. TikTok: 10 of 21 videos with >= 12.5 s average watch time passed 3,000 views, only 1 of 18 below that. Rules changed on 12-10, 12-12
and 12-14, so nobody could tell what works.
1. **2 videos per day, slots A and C. No slot B.**
   - **One physics / "what happens if" video:** elevators, planes, bridges, space, cars, electricity, home. Category rules 1a.4; `categoryId: "28"`
     and the physics hashtags from 4a.
   - **One history video:** myth or controversial history (1f rules); `categoryId: "27"` and history hashtags.
   - Alternate by date: even day of month = physics in A, history in C; odd day = history in A, physics in C.
2. **Both use the brand (2i).** For physics the lie is a belief that films, school or the internet really spread
   ("Movies lied to you about falling elevators."). The "lied" must be true (1c); no real lie angle = pick another topic.
3. **Familiar things only:** the viewer must already know the object or story before the video starts (diamonds, elevators, the Moon landing, Napoleon).
   No niche topics (Stonehenge theories, Tea Act, desert ice houses). No explore categories and no guess-first format during the test.
4. **Length 20-24 s, 8-10 sentences** including the fixed first sentence, the verdict and the fixed last sentence. Cut a whole beat, do not speed up
   the voice. One problem, one twist. Anything over 25 s must be shortened before rendering. 1-2 archive photos instead of 1-3.
5. **Posting:** both videos go to TikTok (A 10:00, C 18:00). **YouTube gets exactly 1 video per day, the one with the higher score (4b), at about 18:10**,
   via Buffer. Buffer accepts only 1 YouTube post per day. Metricool only if Buffer refuses that one post with an error. No 2nd/3rd YouTube post.
   - First list the YouTube channel's scheduled/sent posts for that day: if one exists, do not add another.
     2026-12-19 is already taken (mouthwash, 18:15), so that day's videos are TikTok only.
   - Never publish the old YouTube drafts (lead paint, iron maiden) on your own.
   - No posting-time tests (1b) during the test.
6. **Comment replies:** when the owner puts a viewer comment in 0b, it replaces that day's history video ("Replying to ..." style, TikTok and YouTube as normal).
   These did well: 6,055 and 3,980 TikTok views, third one 753. Runs cannot read comments themselves; never invent one.
7. **FREEZE:** look, voice, memes, brand, hook and ending rules stay as they are. Do not add, drop or tune style rules, formats or score weights
   until the test is evaluated.
   After 2027-01-01 keep following 0c until the owner decides.
8. **Logging:** mark every row "Test: 12-19" plus genre (physics/history) and exact length. Evaluation: see "Two-week test" in performance.md.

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
Figures stay generic simple shapes: no Patrick Bateman / American Psycho character likeness, no real people. "Beta" is a playful meme only — no insults about looks, gender or any group. Max 1 sigma-vs-beta video per day until it has 3 judged videos.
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
- **(Paused 2026-12-19 to 2027-01-01, see 0c: 1 physics + 1 history per day.)** All 3 daily videos are history (owner confirmed 2026-12-04: "alles Geschichte"). Engineering/physics only as a history angle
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
- **Length: 25–32 s, 11–13 sentences, max ~9 words each (0c test: 20–24 s, 8–10 sentences).** Cut setup sentences ruthlessly; if a sentence only explains, merge or drop it.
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
The memes (3.7b) are the channel's comedy engine. Every video:
- **8–10 memes** (2026-12-14: owner wants the wojaks big and in the foreground; the punchy pop + full boom stay — "they weren't annoying"),
  spread over the whole video, ~1.6 s each, alternate left/right, story characters 2.0–2.8 s (first one inside the first 3 s, e.g. `npc`/`brainlet` on the myth or `stare` on the weird hook fact).
- **1–2 big 'center' punches** (`(t, face, 0.8, 'center')`, at least 6 s apart) on the biggest moments — usually "Wait… right?" (`soy_shock`) or the scandal reveal (`soy_cry`/`insane`).
  Right before it, leave a **0.35 s comedic pause** (silence in the voice: split the sentence in tts.py or add a gap) so the punch lands.
- **One meme-speak joke line** in the script, short and clean, still true: "Bro really thought paint was safe.", "Victorians be like: more green!",
  "POV: you're a doctor in 1890.", "Nah, they doubled down." **2 per video** (2026-12-14), never mocking real victims or any group.
- **Pills may use meme words** for 1–2 beats: "BRO WHAT", "NAH", "IT GOT WORSE", "THEY KNEW" (still max 3 words, plain words).
- **Sync the 3D figures with the meme**: when a meme pops, the figure on screen reacts too (head snap, jaw drop / shrug, quick lean back) — a 0.3 s exaggerated move.
- **Contrast is the joke**: serious narration → absurd meme reaction → straight back to the facts. Never two memes (or meme + gag) start within 1.2 s.
- **Wojak story cast (owner uploads 2026-12-14):** ~640 extra wojaks (owner: use ALL of them, pick freely from the whole library) in `assets/memes/lib/` (names + what each fits: `lib/lib.json`;
  hand-named: rage_*, soy_*, chad_*, brainlet_*, wj_*, cry_*, big_*, npc_*, grug*, boomer*, zoomer*, craig*, hist_*, alien, cat, dog2, buff, astronaut;
  auto-named by folder: doomer_*, mask_*, fem_*, char_*, tpl_* (templates), fant_* (fantasy characters), wj_supernat_*, wj_wojaks_* (with backgrounds)).
  Search lib.json for a fitting face (`grep -i pirate assets/memes/lib/lib.json`) and vary faces between videos — don't always use the same 20.
  Faces marked "respectful character" in lib.json only represent people of that region/era, never as the joke.
  Every video uses **at least 4 library faces** and casts **2–3 story characters**: a wojak that plays a person/group in the story, shown with a
  name tag when they first appear — 5th item: `(t, 'wj_doctor', 2.4, 'right', '1890 DOCTOR')`, `(t, 'rage_boardroom', 2.4, 'right', 'THE COMPANY')`,
  `(t, 'grug_chad', 2.4, 'left', 'ROMAN BUILDER')`, `(t, 'soy_tv', 2.0, 'right', 'CUSTOMERS')`. Tags: generic roles, max 14 characters, no real
  people's names, no brand names. When the same character comes back, use their face again with a fitting reaction from the same family
  (e.g. the company: `rage_boardroom` → `rage_ceo_cry` when caught) — story characters are the exception to "no face twice".
  New positions: `'right'` (right side above the captions) and `'topright'`; keep the subject and labels out of that area while it is on screen.
  Old-time people → `hist_*` characters (2nd owner upload): `hist_spartan`, `hist_king` (ancient), `hist_knight`, `hist_knight_armor`,
  `hist_guard`, `hist_soldier`, `hist_monk`, `hist_farmer` (medieval), `hist_renaissance` (1500s), `hist_pirate`, `hist_pirate2`, `hist_1700s`,
  `hist_aristocrat` (rich/nobles/factory owners), `hist_oldman`, `hist_cowboy` (1800s); plus `grug*` (stone age), `chad_roman`, `big_athens`,
  `wj_doctor`, `boomer*` (1950s), `craig` (workers); reactions `wj_toldyou`, `wj_sweat`, `wj_happysad`, `wj_punch`;
  myth believers → `npc_*`, `brainlet_*`, `soy_*`; investigations → `wj_detective`. Count them in the 8–10 memes.
- **Comedy gags (2026-12-14): 3–4 per video** in `GAGS` in memeplan.py (`assets/memes/gags.py`, sounds added automatically), mixed with the memes:
  `(t, 'circle', '<anchor>')` red circle + arrow on the silly detail ("look at this tiny thing") · `(t, 'zoom', (x, y))` dramatic snap zoom on the
  "Wait… right?" or the absurd object · `(t, 'text', 'BRUH')` meme text / emoji sticker (`'BRUH'`, `'💀'`, `'😭'`, `'🤡'`, `'BRO???'`, `'NOT AGAIN'`).
  Use each kind at least once. No gag in sentence 0 or the last sentence (brand bar, 2i), not over the verdict card, never on tragedy beats.
- **Never** put a meme on (or within 1.5 s of) a sentence about deaths, injuries, sick children, victims, war or disasters — those beats stay serious.
  Put the meme on the reaction AFTER ("And nobody stopped it?" → `angry`), not on the tragedy itself.
- Rate "Comedy" in the 4b score notes (does a stranger smile at least 3 times?) and log "Memes: n" in performance.md, so we can see if more memes = more views.

### 2f. Brutal hook + Wojak verdict + loop ending (owner request, 2026-12-12) — every video, wins over 1d/1g/2b/2c/2e where they disagree
The format and the 3D/Wojak-meme look stay exactly as they are; this only sharpens the first second and the last seconds.
**A. Brutal hook (0.0–1.5 s)**
- Sentence 1 = the single most shocking, concrete claim of the whole story, ≤ 8 words, no context, no date-first openers.
  Good: "Doctors were paid to sell you cigarettes." / "This Christmas snow was pure asbestos." Bad: "In the 1930s, people…", "Here's a weird fact".
- Write **3 hook candidates** in the script plan, score each (concrete detail? emotion: disbelief/outrage/"wait what"? would a stranger stop scrolling?)
  and use the best. Log the other two in the topics.md row as "[alt hooks: …]" so we can reuse them.
- **Meme at 0.0–0.2 s:** the first MEMES entry starts at `wt(0, 0)` (≤ 0.2 s), face `stare`, `insane`, `smirk` or `brainlet` (whatever fits the claim).
  The first frame is already the most dramatic shot (2c) — no calm start.
- Sentence 2 still opens the loop (2c), e.g. "And they knew it." / "It got so much worse."
**B. Wojak verdict = the signature ending (replaces the final comment question / share line of 1d, 1g.5 and 2b; guess-first keeps its "Comment A, B or C")**
- Second-to-last sentence is always the verdict question about the most debatable decision in the story:
  **"Chad move or soyjak move?"** (company/inventor/people in the story) — for myth videos aim it at the myth-makers or believers
  ("Selling this myth for 100 years: chad move or soyjak move?"). Keep it ≤ 9 words incl. the question.
- Put the card in `memeplan.py`: `VERDICT = (wt(<verdict sentence>, 0), <until the end of the video, ~2.2–2.8 s>, 'chad', 'soy_shock')`.
  Right face may be `soy_shock`, `soy_cry` or `brainlet`; custom labels only if they fit better, e.g. `('GENIUS', 'SOYJAK?')` (max 2 words each).
  The card covers the centre (y 560–1260): no other meme, centre pill or label in that time; the `chad` face here does not count for "no face twice".
  audio.py and finalize.py read VERDICT automatically (two meme booms + the card).
- Description and the TikTok text end with the same verdict question. Log "End type: verdict" in performance.md.
**C. Loop ending**
- The **last sentence is a bridge into sentence 1**, so the replay sounds like one continuous sentence:
  "…either way, it all started because" → (loop) "Doctors were paid to sell you cigarettes." Read last + first sentence together out loud: it must make sense.
- The last shot uses the same camera and framing as the first shot (copy shot 0's camera keys), so the cut back is nearly invisible.
- Cut on the last word + **0.15 s** (not 0.4 s); no fade-out of music or picture at the end.
- In 4b "Pacing & loop" scores max 5 if last + first sentence do not read as one sentence.
- Measure: log "Hook type" (as 1g.3) and compare TikTok average watch time + YouTube views of 2f videos against the older ones after 6 judged videos;
  note the result in Learnings.

### 2g. Entertainment science (owner request, 2026-12-12) — every video; adds to 1g/2c/2e/2f, never overrides 2f
Based on studies the owner asked for: curiosity & memory (Loewenstein 1994 information gap; Kang 2009; Gruber 2014 Neuron), sharing & emotion
(Berger & Milkman 2012, 7,000 NYT articles), stories (Green & Brock 2000 narrative transportation), suspense (Zillmann affective disposition theory),
spoilers (Leavitt & Christenfeld 2011), optimal surprise (Berlyne's inverted U; music-complexity studies), fun vs. meaning (Oliver & Raney 2011;
Bartsch & Hartmann 2015), humour (McGraw & Warren benign violation), film pacing (Cutting 2010, 1/f shot rhythm), video engagement
(Guo 2014, 6.9 M edX sessions), unfinished tasks (Ghibellini & Meier 2025 meta-analysis). Format, look, memes and the 2f hook/verdict/loop stay as they are.
1. **Feed the curiosity, don't starve it (information gap).** A tiny bit of the answer makes people hungrier; zero info or the full answer kills it.
   Sentence 2 or 3 drops ONE concrete half-clue ("The fix involved… urine.", "It was in every shoe shop.") without explaining it.
   Curiosity state also makes viewers remember the whole video better, so the gap must stay open until ~70 % of the video.
2. **The hook may spoil the outcome — the pull is the HOW.** Spoiled stories were enjoyed MORE in studies. So 2f's brutal hook can state the shocking
   result outright; the open question is how/why it happened. Never hide the topic to create mystery.
3. **High-arousal emotions only.** Shared content evokes awe, outrage ("unfair!") or anxiety/tension; sad or calm "deactivating" content spreads less.
   Positive awe spreads best overall. Pick ONE: awe ("they did THAT without machines?"), outrage-at-the-past ("and they knew"), or tension
   ("it should have collapsed"). Write it in the script plan as "Emotion: …". Sad beats stay short, serious and meme-free (2e) and are followed
   right away by an outrage/awe beat, never left as the mood.
4. **Give the viewer someone to root for.** Suspense needs a character the viewer likes plus a real threat. Every story gets one generic person or group
   (no real likeness): "a shoe shop kid", "the factory girls", "one stubborn engineer", "a ship's cook". Introduce them by sentence 3–4, show what they
   risk, then show what happened to them. Villains are the company/idea/nature, never a group of people (1f rules).
5. **One real surprise, in a familiar frame.** People like stimuli in the middle: not too predictable, not chaotic. Keep the series structure the viewer
   knows (hook → problem → "Not even close" → reveal → verdict) and put exactly ONE genuine twist inside it (the "Wait… right? Nope." beat).
   Don't stack 3 twists — the best one gets lost.
6. **Let the viewer feel smart (competence).** Just before the twist, give the viewer half a second to guess ("You'd think they stopped. Right?").
   The payoff line should leave them able to explain it to a friend ("Now you know why…" or a fact they can repeat) — that is what gets shared.
7. **Jokes = harmless rule-breaking.** Funny = something is wrong/absurd but safe to laugh at. The safe distance in history is time: laugh at the absurd
   old decision or the myth ("Victorians: more arsenic wallpaper!"), never at victims or anything still painful. This is why 2e's "no meme on
   deaths/victims" rule exists — a violation that isn't benign is just upsetting.
8. **Story > list.** Being pulled into a story needs attention + mental pictures + feeling. Every sentence must be easy to picture (concrete objects,
   places, actions), and causes link the beats ("so… but… so…"), never "also… and also…". top-3 videos still connect their items with one thread.
9. **Natural cut rhythm (1/f), not a metronome.** Film pacing that holds attention mixes short and longer shots, with neighbours of similar length,
   rising toward the climax. Keep 2c's "never hold > 1.5 s", but vary shot lengths between ~0.5 s and 1.5 s: quicker cuts into the twist and the
   verdict, one slightly longer 1.2–1.5 s shot right after the twist to let it land. No fixed 1.0 s grid.
10. **Fast, personal voice.** The most engaging lecture videos had fast talkers and an informal, personal feel. Keep Kokoro `am_adam` at speed 1.1 and
   the "you" address; never add slow narrator sentences or formal phrasing ("It is worth noting…").
11. **Fun AND meaning.** Fun (light, easy) and appreciation (thought-provoking) are two separate drives; the best history Shorts give both in 30 s:
   meme fun in the middle, one meaning beat near the end ("And that's why your paint has no lead today."). The meaning beat comes right before
   the 2f verdict, not instead of it.
12. **Open loops work by pulling people forward, not by memory.** The "unfinished tasks are remembered better" claim (Zeigarnik) failed in a 2025
   meta-analysis; the urge to finish what was started did hold. So every open loop must be resolved on screen — an unresolved tease feels like a cheat.
**Script plan checklist (write it in the plan, 1 line each):** Emotion · Character · Half-clue (sentence 2/3) · The one twist · Guess moment ·
Meaning beat · Shot-length plan (short/long pattern). Log "2g: yes" in performance.md; after 6 judged 2g videos compare TikTok average watch time and
YouTube views with the last 6 pre-2g videos and write the result in Learnings (keep only what our own numbers support).

### 2h. J-cuts (owner request, 2026-12-14) — every video; adds to 2c/2f/2g
The voice of the next sentence starts ~0.28 s BEFORE the picture cuts to its shot (J-cut). The story pulls the viewer over the cut
instead of every sentence feeling like a hard reset, which keeps people watching. Built into `template/scene.py`:
- After building `SHOT_T` (incl. any mid-sentence EXTRA cuts), ALWAYS run `SHOT_T, JWIN = apply_jcuts(NAMES, SHOT_T)` and keep `vis()`.
  Copy the whole J-cut block from the template if you start from an older video. `JCUT = 0.28` (0.2–0.35 is fine; 0 = off).
- Only cuts at sentence starts move; mid-sentence cuts stay on their word. Shot 0 (hook, 0.0 s) is never moved.
- **Hard cuts stay** on punch sentences ("Nope.", "Wait.", "Exactly.", "Bro…", "Nah" — `JCUT_HARD`): the cut lands ON the word as a pattern
  interrupt. Add more sentence indices to `JCUT_SKIP` if a beat needs a hard cut (e.g. the scandal reveal or the 'center' meme punch).
- Captions, pills on screen (`BIG`), memes and pops stay on the voice. Things that belong to the NEW shot use `vis(t)` automatically in the
  template: anchored labels `L(...)`, IMPACTS shake/flash + boom SFX, GLITCH + scratch SFX; the whoosh follows the picture cut.
  If you time a 3D event (object appears, figure reacts) to the first word of a J-cut sentence, wrap the time in `vis()`.
- Check one still inside a J window (e.g. `st(i) + 0.15`): old shot + new sentence's caption, nothing that belongs to the new shot yet.
- Log "J-cuts: yes" in performance.md; after 6 judged videos compare TikTok average watch time with the 6 before and note it in Learnings.

### 2i. BRAND: "THEY LIED TO YOU" (owner choice, 2026-12-14) — every video; wins over 1d/1g/2c/2f/2g where they disagree
FactMotion's personal brand (no avatar, no face): the channel is the one that exposes what you were lied to about.
Tone: cheeky, disbelieving, on the viewer's side against "them". Built into the template (`assets/brand/brand.py`, called by overlay.py + audio.py).
**A. Topics — every video needs a real "lie"**
- Only topics where someone really spread the false or hidden thing: companies/ads/authorities hiding a danger (controversial history, 1f)
  or a popular myth that books, school, films or old propaganda spread (myths, 1c). These are also our two best categories (performance.md).
- Other history categories only if they have such an angle ("You were taught the Romans used X — they didn't"). No lie angle → pick another topic.
- Accuracy (1c/1g.9) stays: "lied" must be true. Say WHO lied in sentence 2 or 3 ("Car makers knew.", "Victorian writers made it up.").
  Never invent a cover-up, never call an honest past mistake a lie, no current politics, no group blamed.
**B. Script frame (11–13 sentences; 0c test: 8–10)**
- **Sentence 0 = "They lied to you about <topic>."** — fixed wording, ≤ 8 words; <topic> concrete and visual ("leaded petrol", "Christmas snow",
  "Viking helmets"). The word after "about" is when the censor bar rips. For myths, "Movies lied to you about …" / "School lied to you about …" is allowed.
- **Sentence 1 = the brutal concrete claim** (takes over the 2f.A hook role: most shocking detail, 3 candidates, logged alt hooks).
- Sentence 2 opens the loop / says who lied. Then the normal chain (1f/1d), verdict (2f.B) as second-to-last sentence.
- **Last sentence = "Now you know. They hoped you wouldn't."** — fixed wording (replaces the 2f.C bridge sentence; the bar sliding back over the
  stamp + last shot = first shot is the loop, so the replay starts on the bar again). Cut on "wouldn't" + 0.4 s so the bar lands.
**C. Visuals + sound (automatic)**
- In the video's `overlay.py` set `BRAND_TOPIC = '<TOPIC>'` (caps, max ~14 chars, may be shorter than the spoken topic). The bar sits at y ≈ 520:
  no BIG pill or anchored label in sentence 0, until sentence 1 starts, or in the last sentence. Captions, memes and the first meme at ≤ 0.2 s (2f.A) stay.
- `VERDICT` duration now ends where the last sentence starts: `sc.st(len(sc.SENTS)-1) - <start>` (the card must be gone for the stamp).
- audio.py adds the sound logo at 0.0 s, the rip, the stamp and the bar swoosh; keep the voice on top (check rms as in 3.4a).
- Check stills: 0.0 s (bar), the rip word + 0.1 s (topic pill), "Now" + 0.1 s (stamp), last frame (bar). The last frame must match frame 0.
**D. Text + logging**
- YouTube title: use the "They lied to you about X" pattern or keep 2d titles, but every title must hint at the lie. Description starts
  "FactMotion — They lied to you about <topic>." (replaces "FactMotion History:"), ends with the verdict question; TikTok text the same.
- Hashtags: replace the topic tag with `#theyliedtoyou` every 2nd video (log which). Log "Brand: TLTY" in performance.md; after 6 judged brand videos
  compare YouTube views, TikTok watch time and new subscribers per week with the 6 before and note it in Learnings. Never drop the brand on your own.

### 2j. LOW-POLY PS3 LOOK (owner request, 2026-12-14) — every video
The 3D style is now low-poly "PS3 game": chunky faceted shapes, hard warm key light, glossy shine, rim light, bloom, punchy contrast,
warm highlights / cool shadows and light grain. It is switched on globally in `template/gl3d.py` (`LOWPOLY = True`): every sphere, cylinder,
cone and tube is built with few segments (`LP_ROUND`, `LP_RING`, `LP_TUBE`), the shader uses flat facet normals and `ps3_grade()` runs on every frame.
- Always copy the current `template/gl3d.py` (never an older video's). Build the scene as before; don't add extra segments to "smooth" things.
- Model with fewer, bigger shapes (a figure = box body + 7-sided head; a barrel = 8-sided cylinder): the facets ARE the style.
- Keep colours a bit stronger than before (the grade desaturates ~15 %). If a still looks washed out or a facet burns white, lower that item's `spec`.
- Log "Look: lowpoly-ps3" in performance.md; after 6 judged videos compare with the 6 before and note it in Learnings.

### 2k. REAL HISTORICAL IMAGES (owner request, 2026-12-14) — history videos, 1–3 per video
Real photos, old ads, posters, newspaper pages and paintings make history Shorts more believable ("documents show…"). Built in:
`assets/archive/archive.py` drops the image in like a printed archive photo (paper border, tilt, slow zoom, year tag, paper-slap sound).
- In memeplan.py: `PHOTOS = [(wt(4, 'bayer'), 1.8, 'media/heroin_ad_1900.jpg', '1900 AD')]` (optional 5th item = centre (x, y), default (540, 690)).
  1–3 per video, 1.4–2.2 s each, on the beat where the "proof" lands (the old ad, the real product, the newspaper headline, the real place).
- **Licence — only public domain:** Wikimedia Commons files marked "Public domain" / PD-old / PD-US-expired, Library of Congress items marked
  "No known restrictions", or anything published before 1929. No stock photos, no "free" images from random sites, no CC-BY-SA unless the
  description credits it exactly. Save the image as `media/<name>.jpg` and write `sources.md` in the video folder (file, source page URL, licence).
  YouTube description + TikTok text add one line: "Images: <source>, public domain."
- **Content:** objects, ads, packaging, documents, buildings, maps, period photos of everyday life. Historical people only in old (pre-1929)
  public-domain photos, never living people, never victims, injuries, corpses, war atrocities or medical horror — those beats stay without images.
  Real brand names/logos are fine here ONLY when they are part of the historical document the story is about (e.g. a 1900 Heroin ad).
- Finding images: web search (e.g. `site:commons.wikimedia.org "<topic>" 1900 advertisement`), open the file page, check the licence box, then
  download into media/. Tested 2026-12-14: the Commons API works with a plain User-Agent (`-A "FactMotionShorts/1.0 (educational history shorts)"`)
  but often answers 429 first — wait the Retry-After (~35 s) and retry once. Download via the thumbnail server
  (`https://thumb.wikimedia.org/wikipedia/commons/thumb/<a>/<ab>/<File>/960px-<File>`, URL from `prop=imageinfo&iiurlwidth=960`),
  upload.wikimedia.org originals are usually rate-limited. If it still fails, skip images for this video and say so in the report —
  never take an image whose licence you could not confirm. Reference: videos/example_2026-12-14_tlty (sources.md + PHOTOS).
- Layout: while a photo is on screen, no BIG pill or anchored label (the photo covers y ≈ 260–1120), and no `left`/`right` meme (they now sit at the same height); put the meme right before or after the photo.
- Check one still per photo (readable, not stretched). Log "Photos: n" in performance.md and compare after 6 judged videos.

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
2. `scene.py`: rewrite for the new topic. Keep the framework from the template (`wt()`, `NAMES` one shot per sentence, `SHOT_T` + `apply_jcuts`/`vis` (2h), `shot_of`, `camera()` with punch-in + impact shake, `IMPACTS`, `GLITCH`, `SHADOW`, `scene_items`, `particles`, `arrows`, `anchors`).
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
   on the left side directly above the captions for ~1.3 s at key beats. Fill `MEMES = [(wt(sentence, word), '<face>'), ...]` in the video's `memeplan.py` (finalize.py + audio.py read it; list of faces and what each
   beat they fit in `assets/memes/memes.py`). Rules: 5–7 memes per video (see 2e), always on the strongest beats — "Problem solved? Not even close." → `feels`,
   "Wait… right?" → `soy_shock`, "Nope." → `chad`, the myth/bad old idea → `brainlet`, scandal reveal → `soy_cry` or `angry`, dark turn → `doomer`,
   happy payoff → `bloomer`, sneaky company → `smug`, genius old trick → `bigbrain`, right after a bold/confident line → `lion` ("How bro felt after saying that"); more faces (dog, chains, thinking, cool, insane, npc, cope, smirk, stare, scheme) are described in memes.py — use the whole set, not only the same 5. No face twice in one video; vary the order between videos.
   Pass `pos='top'` (4th item, e.g. `(t, 'chad', 1.3, 'top')`) only if the subject's face is on both sides. Keep labels and the subject's face out of the
   meme area while a meme is on screen: `left` = x 50–500, `right` = x 460–910, both y 740–1185 (tall faces / name tags up to y 600).
   **TikTok safe zone (owner request 2026-12-19):** TikTok covers the bottom (y > 1440) and the right edge (x > 930) with its own text and buttons, so
   memes there were invisible. memes.py now places them above the captions; never move memes, tags, labels or anything important lower or further
   right, and pick the side (`left`/`right`) where the main subject is NOT. audio.py adds the meme boom SFX automatically (and drops the music under the 'center' punch).
   In sigma-vs-beta videos use `brainlet`/`soy_cry` for Beta and `chad` for Sigma. Log "Memes: yes" in performance.md.
7c. **Wojak verdict card + 0.0 s hook meme (2f):** fill `VERDICT` in memeplan.py and start MEMES with a face at ≤ 0.2 s. Check one still on the verdict sentence (card readable, nothing else in the centre).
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
- **(Paused during the 0c test: 1 YouTube post per day.)** **Always 2 YouTube posts per day (owner request, 2026-12-12) — wins over the skip rule above.** Two posts a day under a rolling 24 h limit leave no slack,
  so the times creep ~15 min later every day (16:00 → 16:15 → …) until the evening post no longer fits. Fix:
  1. Safety margin is **3 min** (not 10): planned time ≥ (time of the YouTube post two posts back, use its `sentAt` if sent) + 24 h 3 min.
  2. **Reset with Metricool:** if the 24 h check would block the second YouTube post of the day, or push it after 21:30, do NOT skip YouTube:
     schedule that one YouTube post via Metricool (fallback settings above, YouTube only, at the slot's best time; TikTok stays on Buffer).
     Metricool posts don't count against Buffer's limit, so the next day both Buffer YouTube posts can go back to the best times (16:00 / ~19:00–20:00).
     First check Metricool `getScheduledPosts` for this month: if 18 or more posts were already used, skip YouTube for that video instead and say so.
  3. Log in performance.md when a Metricool reset was used. The report must say "YouTube today: 2" (or why not).
- **(Paused during the 0c test.)** **3rd YouTube Short via Metricool on as many days as possible (owner request, 2026-12-12).** The batch's lowest-scored video (until now TikTok only)
  also goes to YouTube via Metricool on days the free budget allows; other days stay at 2. Metricool Free publishes only 20 posts per calendar month.
  1. Budget: track every Metricool post in the "Metricool posts" table in performance.md (date, video, reason: third / reset / fallback).
     **Keep 2 posts per month in reserve** for resets and emergencies → up to 18 third posts per month.
  2. Spread them evenly: post a third YouTube video today only if `third posts used this month < round(18 × day_of_month / days_in_month)`
     AND `all Metricool posts this month ≤ 17`. (December 2026: 1 already used on 12-03, so ~17 more are possible.)
     If a reset (point 2 above) already used Metricool today, no third post today.
  3. Quality gate still applies: a video below 55 points (1g.10) never goes to YouTube.
  4. Time: the morning window, slot A best time (default 10:00, ~11:00–12:00 if needed), at least 2 h away from the Buffer YouTube posts.
     Metricool posts don't count for Buffer's 2-per-24 h, so the Buffer times stay as planned. Use the fallback settings above (YouTube only,
     `providers: [{"network":"youtube"}]`, category `EDUCATION` for history, same title/description/hashtags as the video would get on Buffer).
     The video's TikTok post stays on Buffer as before.
  5. Confirm with Metricool `getScheduledPosts` that it is scheduled. Report "YouTube today: 3 (1 via Metricool, n/20 used this month)" or "2 (budget)".
  6. Measure: after 2 weeks compare total YouTube views per day on 3-video days vs. 2-video days, and the third video's views vs. the channel median;
     write it in Learnings. If 3-video days aren't better, say so in the report (don't stop on your own; the owner decides).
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
2. **Curiosity** — would a stranger need to know the answer (title + open loop in the first 4 s)? Max 6 if the 2g checklist misses the half-clue,
   the character or the single twist, or if the emotion is low-arousal (sad/calm).
3. **Category track record** — median YouTube views of this category/angle in performance.md (top category = 10, testing/unknown = 5, weak = 2).
4. **Visual drama** — big failures, clear motion every ~1 s, readable labels, nothing static (judge the contact sheet).
5. **Pacing & loop** — 25–32 s (0c test: 20–24 s), no slow sentence, last line loops into the first, ends with a comment question.
Score = weighted sum: Hook ×3, Curiosity ×2, Category ×2, Visual ×2, Pacing ×1 (max 100). Ties: the lower Category score loses.
Write every video's score and the five sub-scores in performance.md (column "Score"), so the weekly report can check whether the score predicts views;
if it doesn't after 3+ weeks, adjust the weights here and note why.

## 5. Log
Append to `topics.md`: date + posting times (YT/TT), title, one-line summary, media file. Commit + push.
Delete media files older than 14 days from `media/` (they are already on YouTube) to keep the repo small.

## Final report (short)
Title, scheduled time, which scheduler/channels got it (Buffer post IDs, or Metricool planner URL if the fallback was used), and any problem.
