# soi-sour.sh <thu muc> <dau|cuoi> <so sour> : chup dau (hoac cuoi) moi sour roi ghep bang.png
D="${0:A:h}"; O=$1; mkdir -p $O; osascript -l JavaScript "$D/m.js" click 1450 1010 >/dev/null
osascript -e 'tell application "System Events" to key code 115'; sleep .6; A=124; [[ $2 == cuoi ]] && A=123
for i in $(seq -w 1 $3); do
 [[ "$(osascript -e 'tell application "System Events" to get name of first process whose frontmost is true')" == *Premiere* ]] || { echo "mat focus $i"; break; }
 X=(-e 'tell application "System Events"'); [[ $2 == cuoi ]] && X+=(-e 'key code 125' -e 'delay 0.15')
 X+=(-e "repeat 3 times" -e "key code $A using shift down" -e 'end repeat' -e 'end tell'); osascript $X; sleep .8; screencapture -x -R583,104,845,470 $O/f$i.png
 osascript -e 'tell application "System Events" to key code 125'; sleep .15
done
zsh "$D/ghep-bang.sh" "$O"
