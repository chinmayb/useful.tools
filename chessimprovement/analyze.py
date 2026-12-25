"""Usage: python analyze.py games.pgn out.json username [last_n=150] [timecontrol=600]"""
import chess, chess.pgn, chess.engine, json, sys, shutil
ME=sys.argv[3].lower(); N=int(sys.argv[4]) if len(sys.argv)>4 else 150
TC=sys.argv[5] if len(sys.argv)>5 else '600'
games=[]
with open(sys.argv[1],encoding='utf-8') as f:
    while (g:=chess.pgn.read_game(f)): 
        if g.headers.get('TimeControl')==TC: games.append(g)
games=games[-N:]
eng=chess.engine.SimpleEngine.popen_uci(shutil.which('stockfish'))
eng.configure({'Threads':4,'Hash':256})
lim=chess.engine.Limit(depth=12)
out=[]
def ev(b):
    i=eng.analyse(b,lim)
    return i['score'].pov(b.turn).score(mate_score=1000), i.get('pv',[None])[0]
for gi,g in enumerate(games):
    me_white=g.headers['White'].lower()==ME
    b=g.board(); evs=[]; moves=[]
    for m in g.mainline_moves():
        s,best=ev(b); evs.append((s,best,b.fen(),b.san(m),m)); b.push(m)
    if b.is_game_over(): last=-1000 if b.is_checkmate() else 0
    else: last=ev(b)[0]
    recs=[]
    for i,(s,best,fen,san,m) in enumerate(evs):
        nxt = evs[i+1][0] if i+1<len(evs) else last
        loss=max(0,s+nxt)  # cp lost by mover
        mine=(i%2==0)==me_white
        if mine:
            bb=chess.Board(fen)
            recs.append(dict(ply=i,mv=i//2+1,loss=loss,before=s,san=san,best=bb.san(best) if best else None,fen=fen))
    out.append(dict(link=g.headers.get('Link'),res=g.headers['Result'],white=me_white,eco=g.headers.get('ECOUrl','').split('/')[-1],moves=recs))
    print(gi,flush=True)
json.dump(out,open(sys.argv[2],'w'))
eng.quit()
