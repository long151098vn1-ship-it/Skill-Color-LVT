# cho user ngung tay 5s roi dua Premiere ra truoc; thoat 1 neu qua 50s
for i in $(seq 1 50); do t=$(ioreg -c IOHIDSystem | awk '/HIDIdleTime/{printf "%d",$NF/1e9;exit}'); [ "$t" -ge 5 ] && { osascript -e 'tell application "Adobe Premiere Pro 2025" to activate'; sleep 1.2; exit 0; }; sleep 1; done; echo "user dang dung may"; exit 1
