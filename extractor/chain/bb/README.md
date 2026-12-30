# chain/bb: amemiya's stream of 2026-12-29 (「【VS最強格テトラー】uyeshota！ぷよテト名人戦！20先」)

35 games, ids `h000`–`h034`, dataset `stream-2026-12-29`, video `bB1SgHK_msk`. This tree is a copy of `chain/yk`,
run on one live-stream archive and kept as it ran (its paths point at `/tmp/claude-0/bb/`, a cloud session's
scratchpad). It adds no frame image or video to the repo.

## Inputs

amemiya is the LEFT board (p1) throughout.

| ids | opponent | set | note |
|---|---|---|---|
| h000–h004 | uyeshota | 1-4, stopped | a first room. The next game lost the connection 68 s in (「通信相手との接続が切断されました」, `h_disconnect`, `games_all.json` only); the five games before it ARE counted (tx/oc precedent) |
| h005–h034 | uyeshota | 12-18, unfinished | the 20先, restarted at 0-0. The next game ran 12 s and ended on the Switch HOME menu (the software was closed), so it is not a game |

amemiya 13-22 over the 35 games (12-22 in the totals: h004 is excluded, below).

- The video: fetched as 854x480 h264 30 fps (youtubetoolkit.com → savenow.to; yt-dlp is blocked from the cloud).
  Only the first 2950 s were rescaled (`scale=837:470,pad=854:480:8:6`, libx264 veryfast, crf 16), as for every amemiya
  stream: after about 2850 s the stream watches an AI match (Meili against ほいこ, on another layout), which is not
  amemiya's play and was never segmented.
- Games: `seg/occ_shard.py` on four 740 s shards, `merge.py` and `par.py` (38 segments after the menu filter).
  Segment 37 is a COM game. `mkgames_bb.py` writes `games.json` and `games_all.json` from the WIN counters read by eye
  off `seg/cnt/s*.png` and asserts each game moves one counter by one.

## What differs from chain/yk

| file | change |
|---|---|
| all | paths rewritten to `/tmp/claude-0/bb/`, video `bB1SgHK_msk` |
| `mkgames_bb.py`, `apply/hand_edits_bb.py` | this stream's games and the hand-edit writer (replace the yk files) |
| `w/R/fr/*.png` | banner templates **recut from this video** (not committed): `b2.png` = 1113.75 s (p2 T-SPIN Triple), `b3.png` = 1131.25 s (p2 T-SPIN Double), `b_single.png` = 228.8 s (p1 T-SPIN Single), `b_mini2.png` = the 1129.5 s frame with p1's Mini word (61–81, 325–338) pasted into p2's box (473–493), as for oc. The template boxes are unchanged; each was checked to sit on the banner text |
| `w/R/spinscan.py` | **new** (from `chain/ly`): the whole-video `-SPIN` scan at 5 fps, seeded with `b2.png`, used to find the other template frames |
| `w/ocr/T.npy` | score digits cut from ten frames (300, 1060, 1220, 1480, 1750, 2010, 2150, 2450, 2620, 2720 s) whose scores were read by eye; the reader then reads all 20 scores back exactly. Not committed |
| `corr/tools/nextcount.py` | `REF_FRAME_T` 1060, a clean online frame of this video (game h008) |
| `corr/pclit.py` | **new** (from `chain/ly`): the board's lit-cell count from 1 s before to 2 s after every PERFECT CLEAR banner onset (`corr/pclit.json`) |
| `corr/` | `chain/yk`'s frame-check files (`BRIEF.md`, `CHECKER.md`, `SKEPTIC.md`, `merge_xo.py`, `fixwas.py`, its groups and outputs) are removed: no checker or skeptic agents were run here (below) |

`check/score/` (the score-spot search) was not run.

## Corrections

All hand edits are in `analysis/ppt2-amemiya/hand-edits.csv` (appended after the earlier streams'). There are no
event corrections (`corr/event-corrections.json` is `[]`).

1. **Flags.** `apply/checks_xo.py` raised 62 flags (`corr/flags.json`): 41 PERFECT CLEAR banner onsets, 13 winner
   KO pieces, 3 T-spins with no banner, 2 gap windows and 1 PPS outlier (both h004), 1 bad bag and 1 KO-tail score jump.
2. **PERFECT CLEARs.** 14 onsets carry `pcmap`'s "PC = clear at" (`corr/pcaccepted.json`), all uyeshota's. Of the 27
   rejected onsets, 9 are within 1.2 s of an accepted one (the banner flickering); the other 18 make 12 clusters
   (`corr/pcclusters.json`), and on every one the board keeps at least 89 lit cells through the 1.6 s after the onset,
   where an accepted PC drops to 10–25. None is a hidden PC; `corr/hidden_pc.json` is empty. amemiya has no PC.
3. **Autosettle.** h004's three flags were taken out (below). `extractor/autosettle/autosettle.py` settled 7 of the
   other 18 as no change (`ko-flat-v1`) and kept one more as its audit sample (h003 p2), which the score agrees with
   (`corr/out/auto.json`, group `corr/groups/g0.json`).
4. **Frame checks.** The other 11 items were checked in this session by one reader, with `corr/tools/score.py` and
   contact sheets, and **no second reader tried to refute them** (the earlier amemiya streams had one):
   - KO pieces: h012 p1, h015 p2 and h031 p1 each lock one more piece on the KO frame (drop points on the KO frame), and
     h022 p1 locks an S at 2052.24 s that the chain never logged (no line clears; the +1950 at 2052.30 s matches no
     visible clear and is left unexplained). Each +1 piece. h013 p2: the score does not move after the last quad, so
     no change.
   - T-spins with no banner (h002 p1 295.97 s, h031 p1 2616.6 s, h033 p1 2749.53 s): no T-SPIN banner in the 1 s after
     the clear, and the score jumps (+780, +600, +776) are plain REN singles. No change (the chain already types them
     plain).
   - h003 p1's bad bag: the chain logged three events at one time (371.6 s), a B splice. The score shows 4 plain locks
     between the quad (370.57 s) and the TSD (373.33 s) where the chain has 7, and the NEXT-queue recount gives 153.
     Pieces 156 → 153.
   - h004: uyeshota's board froze (connection lag; the next game lost the connection), 3 pieces in 28 s. The game is
     excluded for both players (it is still on the card, but not in W-L or totals).
5. **Cells.** 5 piece counts and h004's exclusion (`corr/cells.json`, written to `corr/hand_edits.csv` by
   `apply/hand_edits_bb.py`).

## NEXT-queue recount

`corr/drive_nc.sh` re-counted every player-game's spawns (four workers) and `corr/nc_compare.py` compared them with
the table after the hand edits (`corr/nc_compare.json`). Of the 70 player-games, 58 agree, 10 differ by one piece and
2 are lost reads (h010 p1, h020 p1). Four of the ten are the KO-frame pieces added above: the recount drops a last
shift that comes after the chain's last event, which is that piece. No piece count was changed from the recount alone.

## Known gaps

- The 11 frame-checked items had one reader, not a checker and a skeptic.
- garbage-row counts (`gc`) are the chain's.
- No opener labels (the `opener` column is empty, as for the streams).
