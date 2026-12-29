"""주간 활동지 만들기: python3 tools/weekly.py seollal > out.html"""
import random,sys
from collections import deque
R=random.Random(20270207)
FILL='가나다라마바사아자차카타파하고노도로모보소오조초코토포호구누두루무부수우주추쿠투푸후기니디리미비시이지치키티피히'
def words(n,ws):
    while True:
        g=[[None]*n for _ in range(n)];pos={};ok=True
        for w in sorted(ws,key=len,reverse=True):
            for _ in range(300):
                d=R.choice([(0,1),(1,0)]);r=R.randrange(n-d[0]*(len(w)-1));c=R.randrange(n-d[1]*(len(w)-1))
                cs=[(r+d[0]*i,c+d[1]*i) for i in range(len(w))]
                if all(g[y][x] is None for y,x in cs):
                    for (y,x),ch in zip(cs,w):g[y][x]=ch
                    pos[w]=cs;break
            else: ok=False;break
        if not ok: continue
        bad=set(''.join(ws));f=[c for c in FILL if c not in bad]
        g=[[c or R.choice(f) for c in row] for row in g]
        lines=[''.join(r) for r in g]+[''.join(c) for c in zip(*g)]
        if all(sum(l.count(w) for l in lines)==1 for w in ws): return g,pos
def grid(g,mark=(),cls=''):
    return f'<table class="g {cls}" style="--n:{len(g[0])}">'+''.join('<tr>'+''.join(f'<td{" class=on" if (y,x) in mark else ""}>{c}</td>' for x,c in enumerate(r))+'</tr>' for y,r in enumerate(g))+'</table>'
def odd(a,b,r,c,k):
    s=set(R.sample([(y,x) for y in range(r) for x in range(c)],k));return [[b if (y,x) in s else a for x in range(c)] for y in range(r)],s
def maze(n):
    o={(y,x):set() for y in range(n) for x in range(n)};st=[(0,0)];seen={(0,0)}
    while st:
        y,x=st[-1];nb=[(y+a,x+b) for a,b in((0,1),(1,0),(0,-1),(-1,0)) if (y+a,x+b) in o and (y+a,x+b) not in seen]
        if not nb: st.pop();continue
        q=R.choice(nb);o[y,x].add(q);o[q].add((y,x));seen.add(q);st.append(q)
    pr={(0,0):None};Q=deque([(0,0)])
    while Q:
        u=Q.popleft()
        for v in o[u]:
            if v not in pr: pr[v]=u;Q.append(v)
    p=[];u=(n-1,n-1)
    while u is not None: p.append(u);u=pr[u]
    assert len(seen)==n*n and sum(map(len,o.values()))==2*(n*n-1)
    return o,p
def svg(n,o,p=None):
    s=600/n;L=[]
    for y in range(n):
        for x in range(n):
            if (y,x+1) not in o[y,x] and not (y==n-1 and x==n-1): L.append(f'M{(x+1)*s:.1f} {y*s:.1f}v{s:.1f}')
            if (y+1,x) not in o[y,x]: L.append(f'M{x*s:.1f} {(y+1)*s:.1f}h{s:.1f}')
    L+=['M0 0H600',f'M0 {s:.1f}V600']
    t='' if not p else '<polyline points="'+' '.join(f'{(x+.5)*s:.1f},{(y+.5)*s:.1f}' for y,x in p)+'" fill="none" stroke="#c42614" stroke-width="8"/>'
    return f'<svg viewBox="-4 -4 608 608"><path d="{"".join(L)}" fill="none" stroke="#111" stroke-width="5" stroke-linecap="square"/>{t}</svg>'
W=lambda v:f'{v:,}원'
TH={
'seollal':dict(seed=20270207,name='설날',A=['떡국','세배','한복'],B=['윷놀이','세뱃돈','차례상','가래떡','복주머니'],o1=('복','북'),o2=('설','실'),shop='설 장보기',mz=('고향 가는 길','우리 집','고향'),
 S1=[(('가래떡',3000),('달걀',4000)),(('두부',2000),('대파',3000)),(('배',5000),('곶감',5000))],
 S2=[((('가래떡',6500),('소고기',18000),('김',3500)),30000),((('배',12000),('사과',9000),('밤',7500)),30000)],
 PV=[('가는 말이 고와야','오는 말이 곱다'),('소 잃고','외양간 고친다'),('티끌 모아','태산'),('떡 줄 사람은 생각도 않는데','김칫국부터 마신다'),('낮말은 새가 듣고','밤말은 쥐가 듣는다')],
 TK=['어릴 때 설날 아침에는 무엇을 드셨나요?','세뱃돈을 받으면 무엇을 하고 싶으셨나요?','설빔으로 받은 옷이나 신발이 기억나시나요?','가족과 하던 놀이 가운데 무엇이 가장 재미있었나요?']),
'daeboreum':dict(seed=20270221,name='정월대보름',A=['부럼','호두','땅콩'],B=['보름달','오곡밥','달집태우기','쥐불놀이','더위팔기'],o1=('달','발'),o2=('콩','공'),shop='대보름 장보기',mz=('달맞이 가는 길','우리 집','언덕'),count=True,
 S1=[(('땅콩',4000),('호두',5000)),(('찹쌀',7000),('팥',3000)),(('시금치',2000),('고사리',6000))],
 S2=[((('찹쌀',8500),('검정콩',6000),('수수',4500)),20000),((('호두',11000),('잣',9500),('밤',6000)),30000)],
 PV=[('윗물이 맑아야','아랫물이 맑다'),('등잔 밑이','어둡다'),('원숭이도','나무에서 떨어진다'),('백지장도','맞들면 낫다'),('호랑이도','제 말 하면 온다')],
 TK=['보름날 아침에 어떤 부럼을 깨무셨나요?','오곡밥과 함께 먹던 나물은 무엇이었나요?','누구에게 더위를 팔아 보셨나요?','보름달을 보며 어떤 소원을 비셨나요?']),
'winter':dict(seed=20270120,name='한겨울',A=['장갑','난로','썰매'],B=['군고구마','눈사람','고드름','목도리','동치미'],o1=('눈','논'),o2=('손','솜'),shop='겨울 장보기',mz=('눈길 걸어 집으로','시장','우리 집'),ordr=[2,4,1,0,3],clock=([(3,0),(9,0),(6,0),(11,0)],[(7,30),(10,15),(4,45),(1,20),(8,5),(12,40)]),
 S1=[(('고구마',3000),('귤',5000)),(('무',2000),('배추',4000)),(('유자차',6000),('생강',1000))],
 S2=[((('고구마',7500),('귤',9000),('호빵',5500)),30000),((('장갑',8000),('양말',4500),('목도리',12000)),30000)],
 PV=[('고래 싸움에','새우 등 터진다'),('세 살 버릇','여든까지 간다'),('돌다리도','두들겨 보고 건너라'),('아니 땐 굴뚝에','연기 날까'),('하늘이 무너져도','솟아날 구멍이 있다')],
 TK=['눈이 많이 온 날에는 무엇을 하고 노셨나요?','겨울밤에 즐겨 드시던 간식은 무엇이었나요?','추운 날 방은 어떻게 따뜻하게 하셨나요?','가장 따뜻했던 겨울옷은 어떤 옷이었나요?'])}
T=TH[sys.argv[1]];R.seed(T['seed']);A,B,S1,S2,PV,TK=(T[k] for k in('A','B','S1','S2','PV','TK'))
g1,p1=words(5,A);g2,p2=words(8,B);l1,s1=odd(*T['o1'],5,5,3);l2,s2=odd(*T['o2'],8,8,7);m1,q1=maze(7);m2,q2=maze(13)
ordr=T.get('ordr',[3,0,4,1,2]);C=T.get('count');K=T.get('clock')
def jo(w): return '이' if (ord(w[-1])-44032)%28 else '가'
P=[]
def page(t,how,body,lv=''): P.append(f'<section><header><span>{lv}</span><span class="nm">이름 ______________</span></header><h1>{t}</h1><p class="how">{how}</p><div class="b">{body}</div></section>')
P.append('''<section class="cov"><h1>이번 주 활동지<br>@NAME</h1><p class="how">그대로 인쇄해서 쓰세요.</p><table class="t"><tr><th>활동</th><th>쉬움</th><th>보통</th><th>걸리는 시간</th></tr>
<tr><td>숨은 낱말 찾기</td><td>2쪽</td><td>3쪽</td><td>15분</td></tr><tr><td>@SHOP 셈</td><td>4쪽</td><td>5쪽</td><td>15분</td></tr><tr><td>다른 글자 찾기</td><td>6쪽</td><td>7쪽</td><td>10분</td></tr><tr><td>@MZ</td><td>8쪽</td><td>9쪽</td><td>10분</td></tr><tr><td>속담 잇기</td><td colspan="2">10쪽</td><td>10분</td></tr><tr><td>@NAME 이야기 나누기</td><td colspan="2">11쪽</td><td>20분</td></tr>@CNT</table>
<h2>진행하실 때</h2><ul><li>처음에는 쉬움부터 드리고, 금방 끝내시면 보통으로 넘어가세요.</li><li>틀려도 바로 고치지 말고 함께 다시 찾아보세요.</li><li>이야기 나누기는 말하고 싶지 않은 분께 권하지 마세요.</li><li>정답은 @ANS쪽에 있습니다.</li></ul><p class="s">걸리는 시간은 어림이며 어르신마다 다릅니다. 이 자료는 여가 활동용이고 진단이나 치료를 대신하지 않습니다.</p></section>'''.replace('@NAME',T['name']).replace('@SHOP',T['shop']).replace('@MZ',T['mz'][0]).replace('@CNT',f'<tr><td>{"모양 세기" if C else "시계 보기"}</td><td>12쪽</td><td>13쪽</td><td>10분</td></tr>' if C or K else '').replace('@ANS','14' if C or K else '12'))
wl=lambda w:'<p class="wl">'+''.join(f'<span>{x}</span>' for x in w)+'</p>'
page('숨은 낱말 찾기','아래 낱말 3개를 찾아 동그라미 하세요. 가로나 세로로 숨어 있습니다.',wl(A)+grid(g1),'쉬움')
page('숨은 낱말 찾기','아래 낱말 5개를 찾아 동그라미 하세요. 가로나 세로로 숨어 있습니다.',wl(B)+grid(g2),'보통')
page(T['shop'],'두 가지를 사면 모두 얼마일까요?',''.join(f'<div class="q">{a[0]} {W(a[1])} + {b[0]} {W(b[1])}<br>= ______________ 원</div>' for a,b in S1),'쉬움')
page(T['shop'],'모두 얼마인지, 거스름돈은 얼마인지 적어 보세요.',''.join('<div class="q">'+'<br>'.join(f'{n} {W(v)}' for n,v in it)+f'<br>모두 ____________ 원<br>{W(pay)}을 내면 거스름돈 ____________ 원</div>' for it,pay in S2),'보통')
page('다른 글자 찾기',f'<b>{T["o1"][0]}</b> 사이에 <b>{T["o1"][1]}</b>{jo(T["o1"][1])} 3개 숨어 있습니다. 찾아서 동그라미 하세요.',grid(l1),'쉬움')
page('다른 글자 찾기',f'<b>{T["o2"][0]}</b> 사이에 <b>{T["o2"][1]}</b>{jo(T["o2"][1])} 7개 숨어 있습니다. 찾아서 동그라미 하세요.',grid(l2),'보통')
mz=lambda n,o:'<p class="go">'+T['mz'][1]+' (출발)</p>'+svg(n,o)+'<p class="go r">'+T['mz'][2]+' (도착)</p>'
page(T['mz'][0],f'왼쪽 위에서 출발해 오른쪽 아래 {T["mz"][2]}까지 선을 그어 보세요.',mz(7,m1),'쉬움')
page(T['mz'][0],f'왼쪽 위에서 출발해 오른쪽 아래 {T["mz"][2]}까지 선을 그어 보세요.',mz(13,m2),'보통')
page('속담 잇기','앞말과 어울리는 뒷말을 찾아 선으로 이어 보세요.','<table class="pv">'+''.join(f'<tr><td>{PV[i][0]}</td><td>●</td><td>●</td><td>{PV[ordr[i]][1]}</td></tr>' for i in range(5))+'</table>','모두 함께')
page(T['name']+' 이야기 나누기','떠오르는 대로 이야기해 보세요. 적지 않아도 괜찮습니다.',''.join(f'<div class="tk">{t}<i></i><i></i></div>' for t in TK),'모두 함께')
SH={'달':'<path d="M62 8A44 44 0 1 0 62 92A36 36 0 1 1 62 8Z" fill="#111"/>','별':'<path d="M50 5L61 38H96L68 59L79 93L50 72L21 93L32 59L4 38H39Z" fill="#fff" stroke="#111" stroke-width="5"/>','동그라미':'<circle cx="50" cy="50" r="40" fill="#bbb" stroke="#111" stroke-width="5"/>'}
def shapes(cols,cnt):
    L=[k for k,v in cnt.items() for _ in range(v)];R.shuffle(L);assert len(L)%cols==0
    return f'<div class="sh" style="--c:{cols}">'+''.join(f'<svg viewBox="0 0 100 100">{SH[k]}</svg>' for k in L)+'</div>'
if C:
    c1={'달':5,'별':7};c2={'달':11,'별':14,'동그라미':10}
    page('모양 세기','달은 모두 몇 개일까요? 하나씩 짚으며 세어 보세요.',shapes(4,c1)+'<div class="q">달 ____________ 개</div>','쉬움')
    page('모양 세기','모양마다 몇 개인지 세어 적어 보세요.',shapes(7,c2)+'<div class="q">'+' &nbsp; '.join(f'{k} _____ 개' for k in c2)+'</div>','보통')
def clock(h,m):
    import math
    pt=lambda deg,rad:(100+rad*math.sin(math.radians(deg)),100-rad*math.cos(math.radians(deg)))
    t=''.join('<path d="M{:.1f} {:.1f}L{:.1f} {:.1f}" stroke="#111" stroke-width="{}"/>'.format(*pt(i*6,94),*pt(i*6,86 if i%5==0 else 90),3 if i%5==0 else 1) for i in range(60))
    t+=''.join('<text x="{:.1f}" y="{:.1f}" text-anchor="middle" font-size="19" font-weight="700">{}</text>'.format(pt(i*30,73)[0],pt(i*30,73)[1]+7,i) for i in range(1,13))
    hd=lambda deg,rad,w:'<path d="M100 100L{:.1f} {:.1f}" stroke="#111" stroke-width="{}" stroke-linecap="round"/>'.format(*pt(deg,rad),w)
    return f'<svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="96" fill="#fff" stroke="#111" stroke-width="4"/>{t}{hd(h%12*30+m/2,38,9)}{hd(m*6,60,4)}<circle cx="100" cy="100" r="6" fill="#111"/></svg>'
ck=lambda L,cls,lab:f'<div class="ck {cls}">'+''.join(f'<div>{clock(*t)}<p>{lab}</p></div>' for t in L)+'</div>'
if K:
    page('시계 보기','짧은바늘이 가리키는 숫자를 보고 몇 시인지 적어 보세요.',ck(K[0],'c2','______ 시'),'쉬움')
    page('시계 보기','짧은바늘은 시, 긴바늘은 분입니다. 몇 시 몇 분인지 적어 보세요.',ck(K[1],'','____ 시 ____ 분'),'보통')
f=lambda p:[c for v in p.values() for c in v]
P.append('<section class="ans"><h1>정답</h1><div class="a">'+''.join(f'<div><h3>{t}</h3>{b}</div>' for t,b in [('2쪽',grid(g1,f(p1),'m')),('3쪽',grid(g2,f(p2),'m')),('6쪽',grid(l1,s1,'m')),('7쪽',grid(l2,s2,'m')),('8쪽',svg(7,m1,q1)),('9쪽',svg(13,m2,q2))])+'</div><p><b>4쪽</b> '+', '.join(W(a[1]+b[1]) for a,b in S1)+'</p><p><b>5쪽</b> '+' / '.join(f'모두 {W(sum(v for _,v in it))}, 거스름돈 {W(pay-sum(v for _,v in it))}' for it,pay in S2)+'</p><p><b>10쪽</b> '+' / '.join(' '.join(x) for x in PV)+'</p>'+(f'<p><b>12쪽</b> 달 {c1["달"]}개</p><p><b>13쪽</b> '+', '.join(f'{k} {v}개' for k,v in c2.items())+'</p>' if C else '')+('<p><b>12쪽</b> '+', '.join(f'{h}시' for h,_ in K[0])+'</p><p><b>13쪽</b> '+', '.join(f'{h}시 {m}분' for h,m in K[1])+'</p>' if K else '')+'</section>')
assert all(pay>=sum(v for _,v in it) for it,pay in S2) and sorted(ordr)==list(range(5))
CSS='''@page{size:A4;margin:0}*{box-sizing:border-box;margin:0}body{font-family:"IBM Plex Sans KR",sans-serif;color:#111;word-break:keep-all}section{width:210mm;height:296.5mm;padding:14mm 16mm;break-after:page;overflow:hidden;display:flex;flex-direction:column}section:last-child{break-after:auto}
header{display:flex;justify-content:space-between;font-size:15pt}h1{font:400 38pt/1.2 "Black Han Sans";margin:6mm 0 3mm}.how{font-size:19pt;line-height:1.45}.b{flex:1;display:flex;flex-direction:column;justify-content:space-evenly;align-items:center}.g{border-collapse:collapse}.g td{width:calc(166mm/var(--n));height:calc(166mm/var(--n));border:1.5px solid #555;text-align:center;font-size:calc(88mm/var(--n));font-weight:500;padding:0;line-height:1}.wl{display:flex;flex-wrap:wrap;gap:4mm 9mm;font-size:24pt;font-weight:700}
.q{font-size:25pt;line-height:1.75;width:100%;border-bottom:1.5px solid #888;padding-bottom:5mm}svg{width:160mm;display:block}.go{font-size:19pt;font-weight:700;width:160mm}.r{text-align:right}.pv{width:100%;font-size:20pt;border-collapse:collapse}.pv td{padding:9mm 1mm;line-height:1.3}.pv td:first-child{width:40%}.pv td:nth-child(2){padding-right:22mm}.pv td:last-child{width:34%}
'''+('.sh{display:grid;grid-template-columns:repeat(var(--c),1fr);gap:7mm 9mm;width:150mm}.sh svg{width:100%}' if C else '')+('.ck{display:grid;grid-template-columns:1fr 1fr;gap:5mm 16mm;text-align:center;font-size:22pt}.ck svg{width:53mm;margin:auto}.ck.c2{gap:14mm 12mm}.ck.c2 svg{width:74mm}.ck p{margin-top:2mm}' if K else '')+'''.tk{width:100%;font-size:21pt;font-weight:700}.tk i{display:block;border-bottom:1.5px solid #888;height:14mm}.cov h1{margin-top:4mm}.t{width:100%;border-collapse:collapse;font-size:15pt;margin:8mm 0}.t th,.t td{border-bottom:1.5px solid #777;padding:3.6mm 2mm;text-align:left}h2{font-size:19pt;margin-bottom:3mm}ul{padding-left:6mm;font-size:15pt;line-height:1.8}.s{font-size:11.5pt;margin-top:auto}
.ans h1{font-size:28pt;margin:0 0 4mm}.a{display:grid;grid-template-columns:repeat(3,1fr);gap:5mm;margin-bottom:6mm}.a h3{font-size:12pt}.a svg{width:54mm}.m td{width:calc(54mm/var(--n));height:calc(54mm/var(--n));font-size:calc(28mm/var(--n));border-width:1px}.on{background:#ffd23e;font-weight:700!important}.ans p{font-size:13pt;line-height:1.6;margin-top:3mm}'''
print(f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>주간 활동지 {T["name"]}</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap"><style>{CSS}</style></head><body>{"".join(P)}</body></html>')
