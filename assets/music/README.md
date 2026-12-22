# Owner's background music (added 2026-12-03)

Tracks the owner supplied for background music. `index.json` lists for each one: tempo, mood (energetic / calm),
`start` = offset of the strongest ~34 s section (used by default), and where it came from.
Use via `bgm.load(name, DUR, SR, drop_t=...)` — see PIPELINE 3.4a. No talking was detected in any of them.

| Track | Mood | Tempo | Source |
|---|---|---|---|
| red-visualizer | energetic | 123 | red ring visualizer track |
| purple-visualizer | energetic | 129 | purple visualizer track |
| psycho-edit | energetic | 92 | American Psycho edit sound |
| beanie-beat | energetic | 117 | TikTok creator clip |
| sax | calm | 112 | sax cover |
| piano-closeyoureyes | calm | 83 | "Close your eyes and listen" piano |
| dragonfly-jazz | calm | ~110 | "Dragonfly" – Dana and Alden |
| ah-music | energetic | ~156 | TikTok "AH MUSIC – Originalton" (added 2026-12-04) |
| want-to-love | calm | ~117 | "Want To Love – Just Raw" (Aloboi) (added 2026-12-04) |
| moon-in-virgo | calm | ~123 | "Moon in Virgo – Originalton" (added 2026-12-04) |
| dark-fantasy | energetic | ~117 | "Dark Fantasy" (MPDV) (added 2026-12-04) |
| slowedrai | calm | ~80 | "slowedrai – Originalton", slowed (added 2026-12-04) |
| minecraft-beat | energetic | ~136 | TikTok sound from a Minecraft clip (added 2026-12-10) |
| pastel-ghost | calm | ~72 | Pastel Ghost, dreamy synth, has vocals (added 2026-12-10) |

Tracks added 2026-12-04 come from screen recordings of the owner's TikTok sound list; tempo and mood were estimated automatically
(no listening check), so correct them in index.json if a track feels wrong. Sound from the phone UI may be in the first/last seconds;
`start` skips the beginning and `bgm.load` always cuts the last 5 s.

Added 2026-12-22 (MP3 uploads from the owner; tempo, mood and `start` estimated automatically, no listening check):

| Track | Mood | Tempo | Source |
|---|---|---|---|
| dark-beach | calm | ~75 | "If The World Hates You" – Dark Beach |
| simpsonwave | calm | ~120 | "Simpsonwave 1995" |
| wiv-i-love-u | calm | ~120 | wiv – "i love u." |
| vanished-slowed | calm | ~100 | "Vanished" (best part, slowed) |
| roi-miss-u | calm | ~75 | roi – "did i tell u that i miss u" (instrumental) |
