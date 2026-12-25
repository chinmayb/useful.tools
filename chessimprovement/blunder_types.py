"""Usage: python blunder_types.py games.pgn analysis.json   (analysis.json from analyze.py)
Classifies each big blunder (>=300cp) by the opponent's best reply."""
import chess, chess.pgn, chess.engine, json, re, shutil, sys, statistics as S, collections as C
d=json.load(open(sys.argv[2]))
clk={}
with open(sys.argv[1],encoding='utf-8') as f:
    while (g:=chess.pgn.read_game(f)):
        c=[]
        for n in g.mainline():
            m=re.search(r'%clk (\d+):(\d+):([\d.]+)',n.comment)
            c.append(int(m[1])*3600+int(m[2])*60+float(m[3]) if m else None)
        clk[g.headers.get('Link')]=c
eng=chess.engine.SimpleEngine.popen_uci(shutil.which('stockfish')); eng.configure({'Threads':4})
VAL={1:1,2:3,3:3,4:5,5:9,6:0}
types=C.Counter(); ex=C.defaultdict(list); n=0
for g in d:
    for m in g['moves']:
        if m['loss']<300 or m['before']<-600 or m['before']>800: continue
        b=chess.Board(m['fen']); mv=b.parse_san(m['san'])
        was_cap=b.is_capture(mv); was_check=b.gives_check(mv); pt=b.piece_type_at(mv.from_square)
        b.push(mv)
        i=eng.analyse(b,chess.engine.Limit(depth=12)); rep=i['pv'][0] if i.get('pv') else None
        sc=i['score'].pov(b.turn)
        if rep is None: continue
        # opponent reply
        if sc.is_mate() and sc.mate()>0: t='allowed a forced mate'
        elif b.is_capture(rep):
            vic=b.piece_at(rep.to_square); 
            t='hung/lost a piece (opp captures)' if vic and VAL.get(vic.piece_type,0)>=3 else 'lost a pawn/exchange via capture'
        elif b.gives_check(rep): t='missed opp check/fork-type tactic'
        else: t='quiet opp move wins (pin/fork/threat)'
        if was_cap and t.startswith('hung'): t='GREEDY: took something, then lost a piece'
        types[t]+=1
        ex[t].append((g['link'],m['mv']))
        n+=1
print(n,'blunders'); 
for k,v in types.most_common(): print(f'{v:4d} {v/n:.0%} {k}')
# time spent on move: need clock after my move at ply index (move node ply+1 is the comment of the move at ply i -> cl[ply] is clock after move ply). 
eng.quit()
# time spent per move (move 11+): blunders vs all
allt=[];bt=[]
for g in d:
    c=clk.get(g['link'])
    if not c: continue
    for m in g['moves']:
        p=m['ply']
        if m['mv']<11 or c[p] is None: continue
        prev=c[p-2] if p>=2 else None
        if prev is None: continue
        allt.append(prev-c[p])
        if m['loss']>=300 and -600<=m['before']<=800: bt.append(prev-c[p])
if bt: print('median sec/move (11+): all',round(S.median(allt),1),'| blunders',round(S.median(bt),1))
