# STATUS — news-image-20261129 (Sunday 29 November 2026)

Built 2026-11-29 ~13:32–13:36 CST by the build subagent. Ready for the parent
agent to create the GitHub repo (if not done), upload entry.png, and submit.
**No repo created by this agent, no submission made, no make.fun API called
by this agent.**

## Chosen news (all verified against multiple sources, 29 Nov 2026)

| # | Story | Key facts used on the poster | Sources |
|---|-------|------------------------------|---------|
| 1 | Spain snap election | Spaniards vote in snap election called by PM Pedro Sánchez; polls put the conservative People's Party ahead, likely needing far-right Vox to govern | Reuters live results; Ungated |
| 2 | Afghanistan school blast | Death toll rises to 10 killed, 110 wounded from blast beside a school in Asadabad, Kunar; officials blame a mining-explosives depot | Ungated (interior ministry spokesman); Reuters / AP |
| 3 | Myanmar airstrikes | Military airstrike on a wedding in Moe Bye, Shan state, kills at least 21 incl. five children; at least 30 dead in three days of strikes | RTM World; The Daily Brief |
| 4 | SpaceX / FCC | FCC approves SpaceX's Starmind, a space-based AI data-centre network of up to one million satellites | Ungated |
| 5 | Israel coalition | Caretaker PM Netanyahu offers opposition leader Gadi Eisenkot the first term in a rotating unity government; talks open, Dec 6 deadline | Manila Times; The Daily Brief |

"Also today" strip: Trump says he urged Putin to halt military action in
Europe (Ungated); M5.0 earthquake off Manhattan Beach rattles Los Angeles,
no major damage (The Sunday Guardian / Manila Times); US online Black Friday
sales hit a record $13.1bn, up 11% (The Daily Brief); international tribunal
rejects Argentina's bid to halt Sea Lion oil drilling off the Falklands
(Ungated).

Notes on care taken: the Afghanistan toll (10 killed / 110 wounded) is the
updated 29 Nov figure per the interior ministry, replacing the 7 / ~97 of
28 Nov; three sources agree. The Myanmar wedding toll (21 incl. five
children) and the three-day toll (at least 30) are from separate reports;
the higher ~60 figure from one roundup was not used.

## How the image was made

A newspaper-front-page poster (1024×1024 PNG), drawn from scratch with a
PIL script (`render.py`) — no downloaded photos, no AI-generated imagery,
all text set by hand so it stays crisp at small sizes. Layout: navy
masthead with the date in large type, five story rows (colour-coded icon
tile + tag + headline + two-line summary), an "Also today" strip, and a
sources footer. Two new glyphs drawn for this day: a jet (Myanmar) and a
satellite (SpaceX). Visually reviewed: all five stories, the strip and the
footer are legible, no overlap, no garbled text.

## Files (~/workspace/makefun/big/news-image-nov29/)

- `main.py` — entry program: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output`); stdlib only, no network; includes a size sanity check
- `entry.png` — the poster: 1024×1024 PNG, 146,631 bytes, sha256
  `8318023a71a71420de825925aaecdace0f313c2c982eb2b384f622664c70f8d3`
- `render.py` — the PIL script that draws the poster from scratch
- `README.md` — story list with sources, how to run
- `LICENSE` — MIT, (c) 2026 ffyhere-dot
- `.gitignore` — `__pycache__/`, `output/`
- `.makefun/owner.json` — `{"wallet":"8K3YvjPAW6KLCSZhby1Ar84iAnxBiMKmcoNysCdtcxRd"}`

## Local test results (run twice, from /tmp workdir, after the final main.py edit)

- Run 1: exit 0; run 2: exit 0
- `cmp` on both outputs: **byte-identical** (sha256 8318023a…f8d3, matches repo `entry.png`)
- Dimensions 1024×1024 (≤1024×1024 ✓), size 146,631 bytes (≤1 MiB ✓)
- Output file mode 0644 ✓
- Visual check: poster reviewed as an image — all five stories, the strip
  and the footer are legible, no overlap, no garbled text

## For the parent agent — repo About info

- Suggested repo name: `news-image-20261129` (owner `ffyhere-dot`)
- Description: `One image summing up the world's news of Sunday 29 November 2026 — Spain votes, school blast toll rises to 10, Myanmar jets strike wedding, FCC clears SpaceX AI satellite net, Netanyahu offers rotating premiership. Entry for make.fun bounty news-image-20261129.`
- Homepage: `https://make.fun/bounty/news-image-20261129`
- Topics: `make-fun`, `news`, `infographic`, `world-news`, `python`
- Deadline reminder: submissions close 2026-12-01 08:00 Beijing time.
- NOTE: `entry.png` is binary — the GitHub connector's push-files rejects
  binary files, so it must be uploaded via the browser (as with Lullock's
  screenshots). Push the text files via the connector, then upload
  `entry.png` (sha256 above) via the browser before submitting.
