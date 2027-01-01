# chinh-sour.sh <so lan bam xuong tu dau clip> <exposure> <temp> <tint> <file anh>  (dung _ neu khong chinh)
# Timeline phai dang focus, V1 la track duy nhat duoc target. Phim D = chon sour tai playhead. So thap phan dung dau phay.
D="${0:A:h}"; M(){ osascript -l JavaScript "$D/m.js" click $1 $2 >/dev/null; }
F(){ [[ "$(osascript -e 'tell application "System Events" to get name of first process whose frontmost is true')" == *Premiere* ]] || { echo "Premiere khong o truoc"; exit 1; }; }
V(){ [[ "$2" == _ ]] && return; [[ "$2" =~ ^-?[0-9]+(,[0-9])?$ ]] || { echo "so sai $2"; exit 1; }; F
 r="1838,$(($1-9)),50,18"; t=$(mktemp -d); screencapture -x -R$r $t/a.png; M 1861 $1; sleep .4; screencapture -x -R$r $t/b.png
 cmp -s $t/a.png $t/b.png && { echo "o nhap khong mo y=$1"; exit 1; }
 osascript -e 'tell application "System Events"' -e 'keystroke "a" using command down' -e "keystroke \"$2\"" -e 'delay 0.1' -e 'key code 36' -e 'end tell'; sleep .4; }
F; M 1300 1010; sleep .2
osascript -e 'tell application "System Events"' -e 'key code 115' -e 'delay 0.3' -e "repeat $1 times" -e 'key code 125' -e 'delay 0.12' -e 'end repeat' -e 'key code 124 using shift down' -e 'key code 124 using shift down' -e 'delay 0.3' -e 'key code 2' -e 'end tell'; sleep .9
V 571 $2; V 450 $3; V 478 $4; sleep .8; F; screencapture -x "$5"
