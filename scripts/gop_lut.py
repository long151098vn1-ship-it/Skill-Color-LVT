# Gop 2 LUT .cube: ap LUT1 truoc roi LUT2. Dung: gop_lut.py lut1 lut2 ra.cube "TEN"
import sys, numpy as np
def doc(p):
    n=0; v=[]
    for l in open(p):
        t=l.split()
        if not t or t[0].startswith('#'): continue
        if t[0]=='LUT_3D_SIZE': n=int(t[1])
        elif t[0][0] in '-.0123456789' and len(t)==3: v.append([float(x) for x in t])
    return n, np.array(v).reshape(n,n,n,3)  # [b][g][r]
def tra(lut,n,c):
    c=np.clip(c,0,1)*(n-1); i=np.minimum(np.floor(c).astype(int),n-2); f=c-i
    r,g,b=i[:,0],i[:,1],i[:,2]; fr,fg,fb=f[:,0:1],f[:,1:2],f[:,2:3]; o=0
    for db in (0,1):
        for dg in (0,1):
            for dr in (0,1):
                w=(fr if dr else 1-fr)*(fg if dg else 1-fg)*(fb if db else 1-fb)
                o=o+w*lut[b+db,g+dg,r+dr]
    return o
n1,a=doc(sys.argv[1]); n2,b=doc(sys.argv[2])
ra=tra(b,n2,a.reshape(-1,3))
with open(sys.argv[3],'w') as f:
    f.write(f'TITLE "{sys.argv[4]}"\nLUT_3D_SIZE {n1}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
    for x in ra: f.write('%.6f %.6f %.6f\n'%tuple(x))
