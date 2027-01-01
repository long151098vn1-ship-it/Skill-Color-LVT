// osascript -l JavaScript m.js click x y | dbl x y | move x y
ObjC.import('CoreGraphics');
function ev(t,x,y,n){var e=$.CGEventCreateMouseEvent($(),t,{x:x,y:y},0);if(n)$.CGEventSetIntegerValueField(e,1,n);$.CGEventPost(0,e);delay(0.06);}
function run(a){var x=+a[1],y=+a[2];ev(5,x,y);if(a[0]=='click'||a[0]=='dbl'){ev(1,x,y,1);ev(2,x,y,1);}if(a[0]=='dbl'){ev(1,x,y,2);ev(2,x,y,2);}return 'ok';}
