cd /tmp/claude-0/ly/w/chain/ly/seg/v_Lyd4qt5_60s
V=/tmp/claude-0/ly/video/Lyd4qt5_60s.mp4; L=1030
for i in 0 1 2 3; do python3 ../occ_shard.py $V $((i*L)) $((L+2)) shard$i.npz & done; wait
python3 ../merge.py 4 $L
python3 ../par.py $V seg.json
