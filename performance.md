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
| 2026-12-02 08:00 | Elevator safety brake | buildings | danger | 27.5 | 4382 | 1125 | 16.1 | 73 | yes |
| 2026-12-02 13:00 | Jet tire fuse plugs | aviation | danger | 28.1 | 2935 | 842 | 14.7 | 63 | yes |
| 2026-12-02 21:00 | Cone-shaped train wheels | trains | curiosity | 28.7 | 1305 | 692 | 12.8 | 11 | no (young) |
| 2026-12-03 08:00 | Rebar in concrete | buildings | curiosity | 30.8 | – | – | – | – | no (young) |
| 2026-12-03 13:00 | Atomic bomb aura edit (owner one-off) | aura edit | – | 38.0 | – | – | – | – | no (young) |
| 2026-12-03 18:00 (C: YT 18:00, TT 18:00) | Moon flag hoax busted | myths & conspiracies | mystery: busted with physics | 25.8 | – | – | – | – | no (young) |

(TikTok views for the early videos could not be matched to a topic; the early posts have no text in Buffer.)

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
| myths & conspiracies | 0 | – | testing (test 1/3 posted 2026-12-03 C) |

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

## Learnings so far (rewrite as data grows; keep it short)
- 2026-12-03: Data still thin (about 3 days). The strongest signal is the **angle**, not the category: danger hooks
  (dam, elevator, crumple zone, jet tire) clearly beat calm "everyday" hooks. On TikTok, people watched about half of each video.
- 2026-12-03 C: metrics unchanged since the last run (Buffer refreshes ~daily); no new judged videos. First myths test (Moon flag) posted.
