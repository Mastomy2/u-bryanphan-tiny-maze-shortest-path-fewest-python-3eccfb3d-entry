import os
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(i)[0]
t=open(i+'/'+f).read().split()
p=1
a=''
while p<len(t):
 R,C=map(int,t[p:p+2]);p+=2
 W=C+1
 g='#'*W+'#'.join(t[p:p+R])+'#'*W+'#';p+=R
 s,e=map(g.index,'SE')
 d=0;q=v={s}
 while q and e not in q:
  q={n for x in q for n in (x+1,x-1,x+W,x-W) if g[n]!='#'}-v
  v|=q;d+=1
 a+=f'{d if e in q else-1}\n'
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(a)
