import os;G=os.getenv;I=G('MAKEFUN_INPUT_DIR','/input');n=os.listdir(I)[0];L=iter(open(I+'/'+n).read().split());N=lambda:int(next(L));P=open(G('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w')
for _ in[0]*N():
 R=N();W=N()+1;g='#'.join(map(next,[L]*R))+'#'*W
 s=g.find;f=v={s('S')};e=s('E');d=0
 while f and e not in f:f={p+x for p in f for x in(1,-1,W,-W)if g[p+x]!='#'}-v;v|=f;d+=1
 print(f and d or-1,file=P)