# [ly] games.json for raid vs チートモードほいこ 10先 (tomotomo upload of 2026-12-28, native 854x480, no rescale),
# ids ly00.. (two letters and two digits, see chain/sp). Segments from seg/v_<VID>/seg_games.json; seg never closes
# the video's last game, so it is appended: start = previous end + 1.2 s, end_upper = the video's end less 0.2 s.
# WIN counters read by eye at each segment's start + 3 s and on the video's last frame (cnt/sheet.png in the scratch
# tree); raid (tomotomo's own Tetris AI) is the LEFT board (p1), the opponent is the AI ほいこ with options raised.
import json, subprocess
K = '/tmp/claude-0/ly/'; PFX = 'ly'; DS = 'upload-2026-12-28'; OPP = 'ほいこ'
VIDS = [  # vid, counters (raid-ほいこ) at each game's start and after the last one
 ('Lyd4qt5_60s', '0-0 0-1 1-1 2-1 2-2 2-3 2-4 2-5 3-5 3-6 4-6 5-6 6-6 7-6 7-7 7-8 7-9 7-10'),
]
out = []; n = 0
for V, cs in VIDS:
    p = K + f'video/{V}.mp4'
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]))
    S = json.load(open(K + f'w/chain/ly/seg/v_{V}/seg_games.json'))
    c = [tuple(map(int, x.split('-'))) for x in cs.split()]
    assert len(c) - 2 == len(S), (V, len(c), len(S))
    for j in range(len(c) - 1):
        d = (c[j+1][0] - c[j][0], c[j+1][1] - c[j][1]); assert d in ((1, 0), (0, 1))
        if j < len(S): st, en = S[j]['start'], S[j]['end']
        else: st, en = S[-1]['end'] + 1.2, dur - 0.2
        g = dict(id=f'{PFX}{n:02d}', video=V, path=p, start_s=round(st, 1), end_upper_s=round(en, 1), dataset=DS,
                 opener='', opponent=OPP, win_counter_at_start='%d-%d' % c[j], counter_winner=1 if d == (1, 0) else 2)
        if j == len(c) - 2: g['win_counter_after'] = '%d-%d' % c[-1]
        out.append(g); n += 1
    print(V, len(c) - 1, 'games', '%d-%d' % c[-1])
json.dump(out, open('games.json', 'w'), ensure_ascii=False, indent=1)
json.dump(out, open('games_all.json', 'w'), ensure_ascii=False, indent=1)
w = [g['counter_winner'] for g in out]
print('total', n, 'raid', w.count(1), 'opp', w.count(2))
