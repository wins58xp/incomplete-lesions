"""Parte 34 de INVESTIGACION.md: el sistema mínimo (A5.7 del anexo) con otro programa y otro azar.

    python3 check_minimal.py > corrida_revision/cotejo_minimo.txt      # unos 2 minutos; necesita numpy

No usa redundant.c ni rule.py. Compara con corrida_redundantes/informe_regla.txt a mano: el azar es otro.
"""
import numpy as np
Q=[0,.1,.2,.3,.4,.5,.6,.7,.8,.9,.95,1]; TT=[50<<k for k in range(9)]; N=2000
def pr(h):
    e=np.exp(h-h.max(-1,keepdims=True)); return e/e.sum(-1,keepdims=True)
def corre(q,cred,sem,tmax):
    r=np.random.default_rng([sem,int(q*100),cred]); h=np.zeros((2,N,5,4)); v=np.zeros((N,5)); I=np.arange(N); out_={}
    for t in range(1,tmax+1):
        s=r.integers(5,size=N); is_ok=s%4; is_in=[r.random(N)<q,np.ones(N,bool)]
        p=[pr(h[g][I,s]) for g in (0,1)]
        a=[np.minimum((r.random(N)[:,None]>p[g].cumsum(1)).sum(1),3) for g in (0,1)]
        pre=np.zeros(N)
        for g in (0,1): pre[is_in[g]&(a[g]==is_ok)]=1
        d=pre-v[I,s]; v[I,s]+=.1*d
        for g in (0,1):
            b=np.where((pre>0)&bool(cred),is_ok,a[g]); one=np.zeros((N,4)); one[I,b]=1
            h[g][I,s]+=(.5*d*is_in[g])[:,None]*(one-p[g])
        if t in TT:
            S=np.arange(5); P=[pr(h[g])[:,S,S%4] for g in (0,1)]
            out_[t]=(1-(1-q*P[0])*(1-P[1])).mean(), P[1].mean()
    return out_
R={(c,q):corre(q,c,77,12800 if c==0 else 1600) for c in (0,1) for q in Q}
g=[R[0,0][t][1] for t in TT]
curve=lambda n:np.interp(np.log(n),np.r_[-5,np.log(TT)],np.r_[.25,g])
e=np.array([R[0,q][t][1]-curve(t*(1-q)) for q in Q if 0<q<1 for t in TT if t*(1-q)>=50])
print(len(e),'casos; error típico',np.sqrt((e**2).mean()).round(4),'media',e.mean().round(4),'mayor',abs(e).max().round(4))
for c in (0,1):
  for t in TT:
    if t in R[c,0]:
      d=[R[c,q][t][0]-R[c,0][t][0] for q in Q]; print(c,t,'daño máximo',round(min(d),4),'en q',Q[int(np.argmin(d))])
