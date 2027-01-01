# Tạo bảng 33^3 ô màu (PNG 16-bit). Dùng: python3 1-tao-bang-mau.py ra.png [W H]
import sys,subprocess,numpy as np
W,H=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (1920,1080)
N=33;s=7*W//1920;c=W//s
i=np.arange(N**3);rgb=np.stack([i%N,i//N%N,i//N//N],1)/(N-1)
a=np.full((H,W,3),.5)
yy,xx=np.mgrid[:H,:W];k=(yy//s)*c+xx//s;ok=(xx//s<c)&(k<N**3);a[ok]=rgb[k[ok]]
subprocess.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb48le","-s",f"{W}x{H}","-i","-","-frames:v","1",sys.argv[1]],input=(a*65535+.5).astype("<u2").tobytes(),check=True)
