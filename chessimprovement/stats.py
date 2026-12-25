"""Usage: python stats.py games.pgn username [timecontrol=600]  (no engine needed)"""
import re, sys, collections as C
txt=open(sys.argv[1],encoding='utf-8').read()
games=[g for g in re.split(r'\n\n(?=\[Event )',txt) if g.strip()]
ME=sys.argv[2].lower()
rows=[]
for g in games:
    h=dict(re.findall(r'\[(\w+) "([^"]*)"\]',g))
    if h.get('TimeControl')!=(sys.argv[3] if len(sys.argv)>3 else '600'): continue
    col='W' if h['White'].lower()==ME else 'B'
    res=h['Result']
    r='W' if (res=='1-0')==(col=='W') and res!='1/2-1/2' else ('D' if res=='1/2-1/2' else 'L')
    elo=int(h['WhiteElo' if col=='W' else 'BlackElo']); opp=int(h['BlackElo' if col=='W' else 'WhiteElo'])
    term=h['Termination']
    how='draw' if r=='D' else ('time' if 'time' in term else 'resign' if 'resignation' in term else 'mate' if 'checkmate' in term else 'other')
    moves=g.split('\n\n',1)[1]
    # my clocks
    clks=re.findall(r'(\d+)\.(\.\.)? \S+ \{\[%clk (\d+):(\d+):([\d.]+)\]\}',moves)
    mine=[(int(m),int(hh)*3600+int(mm)*60+float(ss)) for m,dots,hh,mm,ss in clks if (dots=='..')==(col=='B')]
    rows.append(dict(date=h['UTCDate'],col=col,r=r,elo=elo,opp=opp,how=how,eco=h.get('ECOUrl','').split('/')[-1],clk=mine,n=len(mine)))
print(len(rows),'games', rows[0]['date'],'->',rows[-1]['date'])
def wr(rs):
    n=len(rs); w=sum(x['r']=='W' for x in rs); d=sum(x['r']=='D' for x in rs)
    return f"n={n} W{w/n:.0%} D{d/n:.0%} L{(n-w-d)/n:.0%}" if n else 'n=0'
by=C.defaultdict(list)
for x in rows: by[x['date'][:4]].append(x)
for y,rs in sorted(by.items()):
    print(y,wr(rs),'avg elo',round(sum(x['elo'] for x in rs)/len(rs)),'last elo',rs[-1]['elo'])
rec=rows[-150:]
print('LAST150',wr(rec),'elo range',min(x['elo'] for x in rec),max(x['elo'] for x in rec),'now',rec[-1]['elo'], rec[-1]['date'])
print('color',{c:wr([x for x in rec if x['col']==c]) for c in 'WB'})
print('how I lose',C.Counter(x['how'] for x in rec if x['r']=='L'),'how I win',C.Counter(x['how'] for x in rec if x['r']=='W'))
print('vs higher/lower rated',wr([x for x in rec if x['opp']>x['elo']+50]),'|',wr([x for x in rec if abs(x['opp']-x['elo'])<=50]),'|',wr([x for x in rec if x['opp']<x['elo']-50]))
# openings recent
for c in 'WB':
    o=C.defaultdict(list)
    for x in rec:
        if x['col']==c: o[re.sub(r'-?\d+\..*','',x['eco'])[:45]].append(x)
    print('OPENINGS as',c)
    for k,v in sorted(o.items(),key=lambda kv:-len(kv[1]))[:7]: print('  ',k,wr(v))
# time usage in losses vs wins
def clk_at(x,mv):
    for m,t in x['clk']:
        if m==mv: return t
for lab,sel in (('wins',lambda x:x['r']=='W'),('losses',lambda x:x['r']=='L')):
    xs=[x for x in rec if sel(x)]
    for mv in (10,20,30):
        v=[clk_at(x,mv) for x in xs if clk_at(x,mv) is not None]
        print(lab,'clock left after move',mv,'avg',round(sum(v)/len(v)) if v else None,'n',len(v))
lt=[x for x in rec if x['r']=='L' and x['how']=='time']
print('time losses',len(lt),'of',sum(x['r']=='L' for x in rec))
# game length of losses
print('avg moves W/L',round(sum(x['n'] for x in rec if x['r']=='W')/max(1,sum(x['r']=='W' for x in rec))),round(sum(x['n'] for x in rec if x['r']=='L')/max(1,sum(x['r']=='L' for x in rec))))
short=[x for x in rec if x['r']=='L' and x['n']<=25]; print('losses <=25 moves',len(short))
