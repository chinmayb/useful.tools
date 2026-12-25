"""Usage: python report.py analysis.json"""
import json, collections as C
d=json.load(open(__import__('sys').argv[1]))
def ph(m): return '1 opening(1-10)' if m<=10 else '2 middle(11-25)' if m<=25 else '3 endgame(26+)'
bl=C.Counter(); mi=C.Counter(); tot=C.Counter(); cpl=C.defaultdict(list)
allb=[]; firstb=[]
for g in d:
    res='D' if g['res']=='1/2-1/2' else 'W' if (g['res']=='1-0')==g['white'] else 'L'
    g['r']=res; fb=None
    for m in g['moves']:
        p=ph(m['mv']); tot[p]+=1; cpl[p].append(min(m['loss'],500))
        if m['before']<-600 or m['before']>800: continue
        if m['loss']>=300:
            bl[p]+=1; allb.append((m['loss'],g['link'],m['mv'],m['san'],m['best'],m['before'],g['white'])); fb=fb or m
        elif m['loss']>=150: mi[p]+=1
    if fb and res=='L': firstb.append(ph(fb['mv']))
for p in sorted(tot): print(p,'moves',tot[p],'avg CPL',round(sum(cpl[p])/len(cpl[p])),'blunders(>=300cp)',bl[p],'per100',round(100*bl[p]/tot[p],1),'mistakes(150-300)',mi[p])
print('phase of FIRST blunder in lost games',dict(C.Counter(firstb)))
for c in (True,False):
    ms=[min(m['loss'],500) for g in d if g['white']==c for m in g['moves'][:10]]
    print('opening avg CPL as','White' if c else 'Black',round(sum(ms)/len(ms)))
L=[g for g in d if g['r']=='L']
print('lost games:',len(L),'| with a blunder:',sum(1 for g in L if any(m['loss']>=300 and -600<=m['before']<=800 for m in g['moves'])))
thr=[g for g in d if g['r']!='W' and any(m['before']>=300 for m in g['moves'])]
print('games not won despite >=+3.0 eval at some point:',len(thr),'of',sum(g['r']!='W' for g in d))
print('WORST 10')
for l,link,mv,san,best,b,w in sorted(allb,reverse=True)[:10]: print(l,link,'move',mv,('W' if w else 'B'),'played',san,'best',best,'eval before',b)
e=C.Counter(); n=C.Counter()
for g in d:
    k=('W:' if g['white'] else 'B:')+g['eco'][:30]; n[k]+=1
    if any(m['loss']>=200 for m in g['moves'][:10]): e[k]+=1
print('early (<=10) mistakes>=200cp by opening')
for k,v in e.most_common(6): print(' ',k,v,'of',n[k])
