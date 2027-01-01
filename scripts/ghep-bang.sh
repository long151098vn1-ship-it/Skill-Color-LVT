# ghep-bang.sh <thu muc co f*.png>
cd "$1"; for f in f*.png; do ffmpeg -v error -y -i $f -filter_complex "[0]crop=763:429:82:0,scale=480:270[a];[0]crop=90:20:0:445,scale=150:33[b];[a][b]overlay=0:237" -frames:v 1 c_$f & done; wait
ffmpeg -v error -y -framerate 1 -pattern_type glob -i 'c_f*.png' -vf "tile=4x6" -frames:v 1 bang.png
