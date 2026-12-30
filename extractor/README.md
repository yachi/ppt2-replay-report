# extractor/ — the video extraction chain, archived as it ran

This directory holds the source code that wrote the chain output under
`analysis/ppt2-syakegohan/games.csv`. It is an **archive, not a runnable package**.

## What you cannot do with it alone

- **Rebuild from zero without the videos.** The repo holds no video, no frame image and no derived
  feature file (`*.npz`, `*.pkl`). To start again, download the videos listed in `games.csv`
  (column `video`) with `uvx yt-dlp -f "bv*[height<=480][ext=mp4]"`, then run extractors A and B.
- **Run the scripts in place.** They contain absolute paths to the original work tree,
  `/private/tmp/claude-501/sk/...`. The code is kept byte for byte as it ran. It was not rewritten,
  because a rewrite that nobody runs is a second, untested copy.

## Layout

| path | what |
|---|---|
| `start/` | game start detection (`grid.py`, `starts.py`) and the first-bag tools (`bag.py`, `seq.py`, `run.py`) |
| `chain/<set>/w/A/` | extractor A: NEXT-queue spawn intervals. An event's `t` is the spawn time of its interval |
| `chain/<set>/w/B/` | extractor B: the cell solve of the board |
| `chain/<set>/w/R/` | fusion of A and B (`build.py`, `fuse.py`) and the frame checks (gaps, bags, banners, ends) |
| `chain/<set>/w/tetrio/metrics.py` | the tally: clears, attack from the PPT2 attack table, REN, B2B |
| `chain/pool/pool.py` | pools the sets into `all_rows.csv` and `pooled.md` |
| `apply/` | `build.sh`, the event-correction patcher (`patch_overlay3.py`) and `build_games_csv.py` |
| `mech/` | `drive_metrics.sh`, `restore_metrics.sh`, `check_applied.py`: the metrics-only rerun |
| `perf/solve_fast.py` | the bitboard rewrite of B's `solve()`. It is byte-identical in output and about 52 times faster |
| `REBUILD-ko2.md` | the end-of-game rebuild recipe, kept verbatim with its original paths |

`<set>` is one work tree per batch of videos: `Y`, `lg` and `cVO` are the three streams
`YbMeCRhjG1k`, `lgszEWNFSx0` and `cVO2eGipjV0`. `B` holds the other videos. The four trees are
near-copies, and some files differ from tree to tree. `TJc` is a later port of `cVO` to the 2026-10-18
video `TJcCRfhwNNI`; its README lists what it changes and how it was checked. `uP` is a port of `TJc` to the
2026-10-28 video `uP3FeprmAGI`, with a score-sum check; its README lists the same. `ach` is a port of `uP` to five uploads of 2026-10-28 against あちみつ (`FAsKhtwulHA`, `IJGqwSdiKwk`, `-zR8CNrXdCI`, `b-o1kjuoygk`, `pUZUSoR6VSU`); its README lists what it changes, the hidden-PC check and the NEXT-queue recount. `xo` is a port of `ach` to uyeshota's 2026-10-30 stream `XoaWLJowuCQ` (six FT15 sets, 139 games); its README lists the same, and the two forfeit games counted by hand. `r6` is a port of `xo` to syakegohan's 2026-10-30 stream `6rUc3cXsjbo` against ふられ (fourteen FT5 sets, 97 games), a 360p archive; its README lists what 360p broke and how each rule was changed. `xt` is a port of `xo` to uyeshota's 2026-11-02 stream `XTveY1Z22jU` (seven sets, 104 games); its README lists the same, and how the sets the streamer replayed from his own archive were found and dropped. `tx` is a port of `xt` to amemiya's 2026-11-03 stream `_TXAJq53mWU` against ゆうくん and ぶぶ (four sets, 82 games); its README lists the same, and the banner and score templates recut for amemiya. `nk` is a port of `xt` (by way of the amemiya `tx` run of 2026-11-03) to ナリクラ's 2026-11-04 stream `m2-MB304ydQ` (28 ranked first-to-2 matches, 67 games); its README lists the rescale, the per-side banner word templates and the other changes. `aj` is a port of `nk` to ゆうくん's 2026-11-06 stream `aajsP06utaU` (one first-to-30 set against どらえもん, 58 games); its README lists the rescale, the streamer's camera box over p2's banner, the NEXT-queue I-flash fix in A and the seven hidden PERFECT CLEARs. `Gg` is a port of `uP` to the 2026-10-29 stream `Ggl5NeUAYEA` (ゆうくん, as Yuukun3798, against uyeshota; two FT15 sets, 51 games): the video is rescaled to the uP geometry first, and pieces are re-counted from the NEXT queue for every player-game; its README lists the rest. `oc` is a port of `tx` (with `aj`'s A) to amemiya's 2026-11-08 stream `O1rC0XcFy64` against いんたい, uyeshota, たわ and ふまんなつれ (six sets, 128 games); its README lists the rescale, the recut templates, the game stopped by a Switch restart and the disconnect, and the NEXT-queue reference frame moved out of the COM game. `qh` is a port of `oc` to syakegohan's 2026-11-09 stream `QheX1_UP5W4` against ゆうくん (24 first-to-5 sets, 176 games), a native 480p archive; its README lists the recut templates, how each set's last game was read off the WIN pill, and the checks. `xp` is a port of `aj` to ゆうくん's 2026-11-09 stream `xp1R8-_Bi_I` (six sets against four players, 108 games; the 24 sets against syakegohan are the same games as `qh` and are left out); its README lists the VP9-only download, the camera box that is not there, and the 24 PERFECT CLEARs `pcmap` rejected. `nc` is a port of `nk` to ナリクラ's 2026-11-06 stream `QvoCgqvJ6MY` (40 ranked first-to-2 matches, 99 games), a native 480p archive; its README lists the banner offset and the checks. `ne` is a port of `nc` to ナリクラ's 2026-11-08 stream `RggpNNKC3uI` (46 first-to-2 matches, 112 games); its README lists the transcode, the match winners read by eye and the game the opponent left. [PARALLEL.md](PARALLEL.md) describes how the `uP` run was parallelised: process pools for the chain, and workflow agents for the frame checks. `s` is a port of `oc` to amemiya's 2025-07-05 upload `6nzD6OsKuuY` against uyeshota (three 15先 sets, 75 games); its README lists the rescale of an already-480p upload, the recut templates, the set-final winners read before the cut, and the NEXT-queue recount group. `ly` is a port of `sr` to tomotomo's 2026-12-28 upload `Lyd4qt5_60s` (raid, tomotomo's Tetris AI, against the AI ほいこ; one 10先 set, 17 games); its README lists the rescale of a zoomed 480p video, the recut templates, the absent Mini banner, the PERFECT CLEAR onset review, and that the other flags were not frame-checked. `bb` is a port of `yk` to amemiya's 2026-12-29 stream `bB1SgHK_msk` against uyeshota (a first room stopped at 1-4 by a disconnect, then a 20先 left at 12-18; 35 games); its README lists the recut templates, the AI match after the games that is not counted, the excluded lag game, and that the flags had one reader and no skeptic.

## How games.csv is made

1. The chain writes a chain `games.csv`. Before the tally, `apply/patch_overlay3.py` applies
   `analysis/ppt2-syakegohan/event-corrections.json` to the event sequences.
2. `python3 -m pipeline.ppt2_page --apply syakegohan <chain games.csv>` lays
   `analysis/ppt2-syakegohan/hand-edits.csv` over the chain output and writes the repo's `games.csv`.
3. `bin/build-docs` renders `docs/` from that file.

## Known defects, not fixed in the code

| id | defect |
|---|---|
| D1 | A counts a first-piece hold made before the second spawn (`cand` admits `q=0` in `A/analyze.py`). The fix is `if q > 0 and s >= hf-1` |
| D2, D3 | `R/build.py` adds B's pace-estimated gap pieces on top of A's interval in stall windows longer than 4 s |
| D4 | nine bad-bag rows are not frame-checked: g043p1 g061p1 g102p2 j002p1 i014p2 i017p2 i021p2 i031p1 h027p2 |
| D5 | start detection has no GO-template gate, so six games took READY as the start (fixed by hand) |
| D6 | i015 p2 `garbage_received_rows` is 2, but the frames show one grey row |

The hand fixes for these rows are in `analysis/ppt2-syakegohan/`. See `HISTORY.md` at the repo root.

The amemiya set is a port of `chain/cVO` and is archived separately under `amemiya/`. Read `amemiya/README.md`; its `h3F/` (2026-10-28) and `xKR/` (2026-11-02, `xKRq6okdeUI`, 128 games against uyeshota, いっせい and ゆうくん) are the same chain run on two more streams.
