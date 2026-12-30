# [bb port, new file] games.json for amemiya's stream bB1SgHK_msk (2026-12-29, 【VS最強格テトラー】uyeshota！ぷよテト名人戦！20先),
# ids h000.., from seg.games() (seg/seg_games.json, 38 segments after par.py's menu filter, on the first 2950 s of the
# rescaled video). WIN counters at start+3 s and end-0.3 s read by eye from seg/cnt/s*.png; amemiya is the left board (p1).
# Segments 0-4 are a first room (uyeshota 4-1); segment 5 (1-4) ended 68 s in with 「通信相手との接続が切断されました」
# and has no result (games_all only); the five games before it ARE counted (tx/oc precedent). The 20先 restarted at 0-0 in
# segment 6 and stopped at 12-18: segment 36 (12-18) is 12 s long and ends on the Switch HOME menu (the software was closed),
# so it is not a game. Segment 37 is a COM game. After 2850 s the stream watches an AI match (Meili vs ほいこ) on another
# layout: not amemiya's games, never segmented.
import json
K = '/tmp/claude-0/bb/'; V = 'bB1SgHK_msk'
SETS = [  # (opponent, segment indices, counters from 0-0 to the last one)
 ('uyeshota', range(0, 5), '0-0 0-1 0-2 0-3 0-4 1-4'),
 ('uyeshota', range(6, 36), '0-0 1-0 1-1 2-1 2-2 2-3 2-4 2-5 3-5 3-6 4-6 4-7 4-8 4-9 4-10 5-10 6-10 6-11 7-11 7-12 7-13 8-13'
                            ' 8-14 8-15 9-15 10-15 10-16 11-16 11-17 12-17 12-18'),
]
S = json.load(open(K + 'w/chain/bb/seg/seg_games.json'))
out = []; n = 0
def row(si, opp, c0, d):
    return dict(id=f'h{n:03d}', video=V, path=K + f'video/{V}.mp4', start_s=round(S[si]['start'], 1),
                end_upper_s=round(S[si]['end'], 1), dataset='stream-2026-12-29', opener='',
                opponent=opp, win_counter_at_start='%d-%d' % c0,
                counter_winner=None if d is None else (1 if d == (1, 0) else 2))
for opp, idx, cs in SETS:
    c = [tuple(map(int, x.split('-'))) for x in cs.split()]
    idx = list(idx); assert len(idx) == len(c) - 1, (opp, len(idx), len(c))
    for j, si in enumerate(idx):
        d = (c[j+1][0] - c[j][0], c[j+1][1] - c[j][1]); assert d in ((1, 0), (0, 1)), (opp, j)
        out.append(row(si, opp, c[j], d)); n += 1
    print(opp, len(c) - 1, 'games, set', '%d-%d' % c[-1])
json.dump(out, open('games.json', 'w'), ensure_ascii=False, indent=1)
r = row(5, 'uyeshota', (1, 4), None); r['id'] = 'h_disconnect'; r['note'] = 'opponent connection lost 68 s in, no result'
json.dump(out + [r], open('games_all.json', 'w'), ensure_ascii=False, indent=1)
w = [g['counter_winner'] for g in out]; print('total', n, 'amemiya', w.count(1), 'opp', w.count(2))
