# Performance log (updated by every run, see PIPELINE 1a)

Metrics come from Buffer `list_posts` with `includeMetrics: true` (they refresh about once a day).
A video counts as **judged** once it is at least 48 h old. Younger ones are listed but ignored for decisions.
YT = YouTube views, TT = TikTok views, TT avg = TikTok average watch time in seconds (vs. video length).

## Videos

| Slot | Title | Category | Angle | Len s | YT views | TT views | TT avg s | YT likes | Judged |
|---|---|---|---|---|---|---|---|---|---|
| 2026-11-29 08:00 | Skyscraper ball (tuned mass damper) | buildings | comfort | ~30 | 1330 | ? | ? | 16 | yes |
| 2026-11-29 13:00 | Curved arch dams | buildings | danger | ~30 | 5430 | ? | ? | 44 | yes |
| 2026-11-29 21:00 | Car differential / icy wheel | vehicles | annoyance | ~30 | 1549 | ? | ? | 31 | yes |
| 2026-11-30 08:00 | Bundled power lines | energy | annoyance | ~30 | 1661 | ? | ? | 31 | yes |
| 2026-11-30 13:00 | Ship bulkheads | ships | danger | ~30 | 1304 | ? | ? | 20 | yes |
| 2026-11-30 21:00 | Crumple zones | vehicles | danger | ~30 | 3550 | ? | ? | 32 | yes |
| 2026-12-01 08:00 | Tire grooves + wear bars | vehicles | danger | ~30 | 2162 | ? | ? | 25 | yes |
| 2026-12-01 13:00 | Water towers | buildings | everyday | ~30 | 1265 | ? | ? | 13 | yes |
| 2026-12-01 21:00 | Chimney spiral fins | buildings | danger | ~30 | 1851 | ? | ? | 14 | yes |
| 2026-12-02 08:00 | Elevator safety brake | buildings | danger | 27.5 | 4382 | 1131 | 16.0 | 73 | yes |
| 2026-12-02 13:00 | Jet tire fuse plugs | aviation | danger | 28.1 | 2935 | 849 | 14.6 | 63 | yes |
| 2026-12-02 21:00 | Cone-shaped train wheels | trains | curiosity | 28.7 | 1305 | 729 | 13.1 | 11 | no (young) |
| 2026-12-03 08:00 | Rebar in concrete | buildings | curiosity | 30.8 | 0 (not refreshed) | 664 | 15.9 | – | no (young) |
| 2026-12-03 13:00 | Atomic bomb aura edit (owner one-off) | aura edit | – | 38.0 | 0 (not refreshed) | 700 | 6.6 | – | no (young) |
| 2026-12-03 18:00 (C: YT 18:00, TT 18:00) | Moon flag hoax busted | myths & conspiracies | mystery: busted with physics | 25.8 | 0 (not refreshed) | 956 | 13.6 | – | no (young) |
| 2026-12-04 A (TT 11:00 test hour, YT 16:00) | Bridge ices before the road [trend] | vehicles & roads | danger | 27.5 | – | – | – | – | no (young) |
| 2026-12-04 B (TT 16:00, no YT) | Phoebus light-bulb cartel | myths & conspiracies | mystery: it was actually real | 32.1 | – | – | – | – | no (young) |
| 2026-12-04 C (TT 18:00, YT 18:30) | Ships vanish bottom first (flat Earth) | myths & conspiracies | mystery: busted with physics | 27.0 | – | – | – | – | no (young) |

(TikTok views for the early videos could not be matched to a topic; the early posts have no text in Buffer.)

## Batch 2026-12-04 — format, title style, trend, hashtags, virality score (PIPELINE 1d/2d/1e/4b)

| Video | Format | Title style | Trend | Music | Hashtags YT / TT | Hook | Curio | Categ | Visual | Pace | Score | YouTube |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A bridge ice | fix-chain | statement | yes (winter ice) | red-visualizer | #shorts #engineering #physics #blackice #factmotion / #learnontiktok #sciencetok #engineering #blackice #factmotion | 8 | 7 | 10 | 7 | 8 | 80 | yes, moved to 16:00 (10:00 failed the 24 h check: 3 YT posts on 12-03 12:28/14:16/18:12) |
| B bulb cartel | fact-or-fake | number | no | sax | – / #learnontiktok #sciencetok #engineering #lightbulb #factmotion | 7 | 8 | 5 | 6 | 7 | 66 | **skipped (lowest score) – slot B TikTok only** |
| C ship horizon | guess-first | question | no | beanie-beat | #shorts #physics #science #flatearth #factmotion / #learnontiktok #sciencetok #physics #flatearth #factmotion | 7 | 8 | 5 | 7 | 8 | 69 | yes, 18:30 (after the 12-03 18:12 post left the 24 h window) |

## Category scores (recompute every run from judged videos)

Score = median YT views of judged videos in that category. Fewer than 3 judged videos = "testing".

| Category | Judged | Median YT views | Status |
|---|---|---|---|
| buildings | 5 | 1851 | ok |
| vehicles | 3 | 2162 | ok |
| energy | 1 | – | testing |
| ships | 1 | – | testing |
| aviation | 1 | – | testing |
| trains | 0 | – | testing |
| myths & conspiracies | 0 | – | testing (owner test 3/3 done 2026-12-04 B+C) |

| Angle (the hook's stakes) | Judged | Median YT views |
|---|---|---|
| danger ("this could kill you / should sink the ship") | 7 | 2935 |
| everyday / annoyance / comfort | 4 | 1440 |
| mystery: busted with physics | 0 | – |
| mystery: it was actually real | 0 | – |

## Posting times (per slot and channel; recompute with judged videos)

| Slot | Best time YT | Best time TT | Judged by hour (YT median views) | Note |
|---|---|---|---|---|
| A | 10:00 | 10:00 | old 08:00: 4 judged, median ~1900 | start value from Metricool |
| B | 16:00 | 16:00 | old 13:00: 4 judged, median ~2100 | start value from Metricool |
| C | 18:00 | 18:00 | old 21:00: 3 judged, median ~1550 | 21:00 was weakest; Metricool also shows YT drops after 20:00 |

## Music (owner tracks since 2026-12-03; recompute with judged videos)

| Track | Videos | Median YT views | Note |
|---|---|---|---|
| purple-visualizer | 1 (moon flag) | – | first owner track used, 2026-12-03 C |
| red-visualizer | 1 (bridge ice) | – | 2026-12-04 A |
| sax | 1 (bulb cartel) | – | 2026-12-04 B |
| beanie-beat | 1 (ship horizon) | – | 2026-12-04 C |

## Learnings so far (rewrite as data grows; keep it short)
- 2026-12-03: Data still thin (about 3 days). The strongest signal is the **angle**, not the category: danger hooks
  (dam, elevator, crumple zone, jet tire) clearly beat calm "everyday" hooks. On TikTok, people watched about half of each video.
- 2026-12-03 C: metrics unchanged since the last run (Buffer refreshes ~daily); no new judged videos. First myths test (Moon flag) posted.
- 2026-12-04: YouTube views for 12-03 posts still 0 in Buffer (not refreshed). TikTok: the aura edit got views but the shortest watch time (6.6 s of 38 s); explainers hold 13–16 s.
  First batch day: 3 formats tested (fix-chain, fact-or-fake, guess-first). Slot A YouTube had to move to 16:00 because three YT posts went out on 12-03 between 12:28 and 18:12.
