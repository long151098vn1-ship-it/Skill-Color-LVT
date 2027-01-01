# Va LUT bi dao vung toi (den sang hon xam toi -> loang nau). Dung: va-vung-toi.py vao.cube ra.cube "TEN" [nguong=0.21]
# Chi sua mau co do sang (luma) vao < nguong; tu nguong tro len giu nguyen.
import sys,importlib.util,os,numpy as np
def doc(p):
    n=0;v=[]
    for l in open(p):
        t=l.split()
        if not t or t[0][0]=='#':continue
        if t[0]=='LUT_3D_SIZE':n=int(t[1])
        elif len(t)==3 and t[0][0] in '-.0123456789':v.append([float(x) for x in t])
    return n,np.array(v).reshape(n,n,n,3)
def tra(L,n,c):
    c=np.clip(c,0,1)*(n-1);i=np.minimum(c.astype(int),n-2);f=c-i;o=0
    for b in(0,1):
        for g in(0,1):
            for r in(0,1):
                w=(f[:,0]if r else 1-f[:,0])*(f[:,1]if g else 1-f[:,1])*(f[:,2]if b else 1-f[:,2])
                o=o+w[:,None]*L[i[:,2]+b,i[:,1]+g,i[:,0]+r]
    return o
def va(L,n,T=.21):
    k=np.arange(n**3);c=np.stack([k%n,k//n%n,k//n//n],1)/(n-1)
    Y=(c*[.2126,.7152,.0722]).sum(1)
    d=np.clip(T-Y,0,None)                       # nang mau toi len nguong roi moi tra LUT
    o=tra(L,n,c+d[:,None])*(1-.45*d/T)[:,None]  # cang toi cang xuong den, khong dao
    return np.clip(o,0,1)
if __name__=="__main__":
    n,L=doc(sys.argv[1]);o=va(L,n,float(sys.argv[4]) if len(sys.argv)>4 else .21)
    open(sys.argv[2],"w").write(f'TITLE "{sys.argv[3]}"\nLUT_3D_SIZE {n}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n'+"\n".join("%.6f %.6f %.6f"%tuple(v) for v in o)+"\n")
