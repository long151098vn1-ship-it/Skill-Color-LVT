# Đo khung hình bảng màu đã qua các lớp -> file .cube 33. Dùng: python3 2-do-ra-lut.py bangmau-da-chinh.tif ra.cube "Tên"
import sys,subprocess,numpy as np
import os;W=int(os.environ.get("RONG","1920"));H=W*9//16;N=33;s=7*W//1920;c=W//s  # dự án 4K: RONG=3840
def doc(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-f","rawvideo","-pix_fmt","rgb48le","-"],capture_output=True,check=True).stdout,"<u2").reshape(H,W,3)/65535
def do(p):
    a=doc(p);k=np.arange(N**3);y=k//c*s;x=k%c*s
    return np.mean([a[y+i,x+j] for i in(s//2-1,s//2,s//2+1) for j in(s//2-1,s//2,s//2+1)],0)
def ap(T,im):  # tuyến tính 3 chiều
    L=T.reshape(N,N,N,3);p=np.clip(im,0,1)*(N-1);i=np.minimum(p.astype(int),N-2);f=p-i;o=0
    for b in(0,1):
        for g in(0,1):
            for r in(0,1):
                w=(f[...,0] if r else 1-f[...,0])*(f[...,1] if g else 1-f[...,1])*(f[...,2] if b else 1-f[...,2])
                o=o+w[...,None]*L[i[...,2]+b,i[...,1]+g,i[...,0]+r]
    return o
if __name__=="__main__":
    T=np.clip(do(sys.argv[1]),0,1)
    open(sys.argv[2],"w").write(f'TITLE "{sys.argv[3]}"\nLUT_3D_SIZE {N}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n'+"\n".join("%.6f %.6f %.6f"%tuple(v) for v in T)+"\n")
