// scroll.js x y so_dong (am = cuon xuong)
ObjC.import('CoreGraphics');
function run(a){var e=$.CGEventCreateMouseEvent($(),5,{x:+a[0],y:+a[1]},0);$.CGEventPost(0,e);delay(0.2);var n=+a[2],s=n<0?-1:1;for(var i=0;i<Math.abs(n);i++){var w=$.CGEventCreateScrollWheelEvent($(),1,1,s);$.CGEventPost(0,w);delay(0.04);}return 'ok';}
