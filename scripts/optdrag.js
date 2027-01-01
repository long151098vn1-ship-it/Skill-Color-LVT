// osascript -l JavaScript optdrag.js x y dx dy n : giữ Option kéo (nhân bản clip)
ObjC.import('CoreGraphics');
function ev(t,x,y,dx,dy,f){var e=$.CGEventCreateMouseEvent($(),t,{x:x,y:y},0);if(t==1||t==2)$.CGEventSetIntegerValueField(e,1,1);$.CGEventSetIntegerValueField(e,4,dx||0);$.CGEventSetIntegerValueField(e,5,dy||0);$.CGEventSetFlags(e,f);$.CGEventPost(0,e);delay(0.05);}
function run(a){var x=+a[0],y=+a[1],dx=+a[2],dy=+a[3],n=+a[4],O=0x80000;ev(5,x,y,0,0,0);ev(1,x,y,0,0,O);delay(0.15);for(var i=1;i<=n;i++)ev(6,x+dx*i,y+dy*i,dx,dy,O);delay(0.5);ev(2,x+dx*n,y+dy*n,0,0,O);return 'ok';}
