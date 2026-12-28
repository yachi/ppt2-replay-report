# chain/ly: raid vs チートモードほいこ, 10先 (tomotomo upload of 2026-12-28)

17 games, ids `ly00`–`ly16`, dataset `upload-2026-12-28`, one video (`Lyd4qt5_60s`, 1:08:31). Subject `raid`
(`analysis/ppt2-raid/`). This tree is a copy of `chain/sr`, kept as it ran (its paths point at `/tmp/claude-0/ly/`, a
cloud session's scratchpad). It adds no frame image or video to the repo.

## Inputs

Both players are AIs. raid (tomotomo's own Tetris AI; the video description says it uses NEXT 5 and only moves a
person could make) is the LEFT board (p1). The opponent is the AI ほいこ with its options raised (the title's
「チートモードほいこ」); the nameplate reads ほいこ.

| ids | video | WIN counters at each start, then after the last game (raid first) |
|---|---|---|
| ly00–ly16 | `Lyd4qt5_60s` | 0-0 0-1 1-1 2-1 2-2 2-3 2-4 2-5 3-5 3-6 4-6 5-6 6-6 7-6 7-7 7-8 7-9 → 7-10 |

raid 7-10. The counters were read by eye at each segment's start + 3 s and on the last frame.

- **The video**: fetched as 854x480 h264 30 fps (youtubetoolkit.com → savenow.to; yt-dlp is blocked from the cloud).
  The board is larger than the chain's layout: grid lines 16.0 px apart with the left board's edge at x=136 and its
  floor at y=391, against 15.7 px, 142.5 and 389. A first extractor-A pass on the native video ended 10 of the 17
  games at 2 s (the border test failed). The video was rescaled once with
  `scale=838:472,pad=854:480:9:4` (libx264 veryfast, crf 16); the measured grid lines then fall within 1 px of
  the chain's (`141, 158, 174, …` and `309, 325, … 389`), and A's winners agree with the WIN counters in all 17 games.
- **Games**: `seg/segrun.sh` ran `occ_shard.py` on four shards, `merge.py` and `par.py` on the native video (the
  segment times do not depend on the scale). `seg` never closes the video's last game, so `mkgames_ly.py` appends it
  (start = previous end + 1.2 s, end = the video's end less 0.2 s) and asserts each game moves one WIN counter by one.

## What differs from chain/sr

| file | change |
|---|---|
| all | paths rewritten to `/tmp/claude-0/ly/` |
| `mkgames_ly.py` | this run's games (above); replaces `mkgames_sr.py` |
| `drive_qh1.sh` | runs `drive_b.sh ly` |
| `w/R/fr/*.png` | banner templates re-cut from the rescaled video (not committed): `b2.png` = 1665.0 s (ly07 p2 T-SPIN Triple), `b3.png` = 126.2 s (ly00 p2 T-SPIN Double), `b_single.png` = 274.2 s (ly01 p1 T-SPIN Single). The boxes and the p1 offset (-412) are unchanged: `banner.py`'s `best()` finds `-SPIN` at (482,322) on p2 and (70,322) on p1 |
| `w/R/banscan.py` | **no Mini series**: no frame shows a Mini T-SPIN banner, so there is no `b_mini2.png` to cut and the Mini series is all zeros (see below) |
| `w/R/spinscan.py`, `w/R/miniscan.py` | **new**: the whole-video `-SPIN` scan (5 fps) used to find the template frames, and the screen of every banner frame at the MINI box |
| `w/tetrio/metrics.py`, `apply/checks_xo.py`, `pool/pool.py` | p1's name is `raid` (`pool.py`'s markdown headings still say syakegohan; `pooled.md` is not committed) |
| `corr/pclit.py` | **new**: the board's lit-cell count from 1 s before to 2 s after every PERFECT CLEAR banner onset (`corr/pclit.json`) |
| `corr/` | `chain/sr`'s frame-check files (`dedupe.py`, `merge_xo.py`, `fixwas.py`, the briefs, groups and outputs) are removed: no frame-check groups were run here |
| `witnessed.json` | `[]` |

`check/` is `chain/sr`'s, copied and **not run**: there is no score OCR for this video (no digit templates were cut),
so `apply/checks_xo.py` reports "games without OCR" for all 17 and raises no KO-tail score-jump flag.

## Mini T-spins

`w/R/spinscan.py` found 593 p1 and 653 p2 T-SPIN banners (NCC > 0.6, 5 fps). `w/R/miniscan.py` cut the MINI box of
all 9,056 banner frames with NCC > 0.7; the 40 farthest from the median crop were plain T stars caught mid-fade or
blurred, none a MINI. The table's `tsmini` column is 0 throughout, and a real Mini would be counted as a plain clear
or as the T-spin A typed it.

## Flags and corrections

`apply/checks_xo.py` raised 283 flags (`corr/flags.json`, `corr/sanity.txt`): 216 PERFECT CLEAR banner onsets, 37
banner/type disagreements, 14 T-spins with no banner, 5 banners with no clear, 5 winner KO pieces, 3 gap windows over
4 s and 3 player-games with bad bags.

1. **PERFECT CLEARs.** 117 onsets carry `pcmap`'s "PC = clear at". Of the 99 shorter than 0.9 s, `corr/pclit.json`
   puts 74 within 1.2 s of an accepted onset of the same player (flicker of the same banner) and 23 on a board of
   73+ lit cells (no PC). The other two, ly15 p2 2930.8 s (0.1 s) and 2931.5 s (0.6 s), are one banner on screen
   from ~2930.6 to ~2932.0 s over an empty board, checked on a 5 fps frame sheet: a real PC that the chain logged as
   two doubles. Two event corrections (`analysis/ppt2-raid/event-corrections.json`): `setpc` on the double at
   2930.47 and `remove` of the phantom double at 2930.7.
2. **The other 67 flags were not frame-checked.** No checker or skeptic groups were run on this set; the table is the
   chain's output with the two corrections above. The player pages say so.

## NEXT-queue recount

`corr/drive_nc.sh` re-counted all 34 player-games with `corr/tools/nextcount.py --game` (`REF_FRAME_T` 20–40 s lies
inside ly00), and `corr/nc_compare.py` compared them with the table: 18 agree, 4 differ by one (each recount one
lower) and 12 are lost reads (bad bag blocks or long unknown stretches; 8 of them on ほいこ's side). No piece cell was
changed (`analysis/ppt2-raid/hand-edits.csv` has no rows).

## Known gaps

- The 67 unchecked flags above, among them three NEXT-queue stalls of 12–17 s (ly01 p2 565.7 s, ly13 p1 2403.0 s,
  ly16 p2 3591.2 s) where extractor B's pace-estimated pieces were spliced in (D2/D3).
- No score-sum check (no OCR).
- No opener labels (the `opener` column is empty).
