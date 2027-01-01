import json,html,collections
D=json.load(open('du-lieu.json',encoding='utf-8')); h=html.escape
xy=lambda lo,la:(round((lo-105.5)*D['K']*100,2),round((17.4-la)*100,2))
D['tp']=[(t,*xy(b,a)) for t,a,b in [('Huế',16.4685,107.5793),('Đà Nẵng',16.0767,108.2228),('Hội An',15.8801,108.338),('Quảng Ngãi',15.1241,108.8116),('Quy Nhơn',13.7667,109.2333),('Tuy Hòa',13.0891,109.3098),('Nha Trang',12.2447,109.1892),('Phan Rang',11.5627,108.9942),('Phan Thiết',10.9336,108.1077),('Vũng Tàu',10.3413,107.0913),('Sài Gòn',10.7798,106.699)] if t!='Hội An']
A=[(c,d) for c,o in enumerate(D['dd']) for d in o if not d.get('lap')]
n=collections.Counter(d['m'] for _,d in A); tong=len(A); ghim=n['g']+n['x']
ten=lambda d:(d.get('hien') or d['ten'])
hoa=lambda s:s[0].upper()+s[1:]
def cau(c):
    s=D['cau'][c];r='';p=0
    for d in D['dd'][c]:
        r+=h(s[p:d['a']])+f'<span class="dd {d["m"]}">{h(s[d["a"]:d["b"]])}</span>';p=d['b']
    r+=h(s[p:]); luc=' luc' if len(s.replace(',','').split())<=6 else ''
    return f'<li><a class="cau{luc}" id="c{c+1}" href="#c{c+1}">{r}</a></li>'
CH=D['chang'];bai=''
for k,(a,t,v) in enumerate(CH):
    b=CH[k+1][0] if k+1<len(CH) else 182
    bai+=f'<section><h2>{h(t)}</h2><p class="vung">{h(v)}, câu {a+1} đến {b}</p><ol class="ve" start="{a+1}">'+''.join(cau(c) for c in range(a,b))+'</ol></section>'
def muc(c,d):
    m={'g':'Đã ghim','x':'Ghim gần đúng','d':'Ghim đoán','c':'Chưa ghim'}[d['m']]
    ng=f', toạ độ theo {d["ng"]}' if d.get('ng') else ''
    return f'<li><b>{h(hoa(ten(d)))}</b>, <a class="toi" href="#c{c+1}">câu {c+1}</a>. {h(d["nay"])}<span class="p">{m}{h(ng)}</span></li>'
co=''
for k,(a,t,v) in enumerate(CH):
    b=CH[k+1][0] if k+1<len(CH) else 182
    q=[muc(c,d) for c,d in A if a<=c<b and d['m']!='c']
    if q: co+=f'<h3>{h(t)}</h3><ul class="bang">'+''.join(q)+'</ul>'
chua='<ul class="bang">'+''.join(muc(c,d) for c,d in A if d['m']=='c')+'</ul>'
duong='M'+'L'.join(f'{x} {y}' for x,y in D['duong'])
dat=D.pop('dat')
def goi(o): return [{k:v for k,v in d.items() if k in('ten','nay','x','y','m','lap','hien')} for d in o]
J=dict(cau=D['cau'],dd=[goi(o) for o in D['dd']],tu=[[{'ten':d['ten'],'nay':d['nay']} for d in o] for o in D['tu']],neo=D['neo'],duong=D['duong'],cum=D['cum'],km=D['km'],tp=D['tp'])
js=json.dumps(J,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
km=round(D['cum'][-1]*D['km']/10)*10
GHE='''<g id="ghe"><path class="s1" d="M-4-9C-20-22-20-44-3-58L1-9Z"/><path class="s2" d="M4-9C-6-26-4-52 8-66 26-46 26-24 22-9Z"/><path class="s1" d="M-24-10C-34-20-34-34-23-44L-19-10Z"/><path class="cot" d="M2-8V-62M-21-9V-46M9-9V-68"/><path class="than" d="M-40-14C-34-8-22-6 0-6 20-6 32-9 42-18 40-2 30 8 14 9H-18C-30 8-37-1-40-14Z"/><path class="vien" d="M-39-11C-32-5-20-3 0-3 20-3 32-6 41-14"/><ellipse class="mt" cx="29" cy="0" rx="5" ry="3.4"/><circle class="ng" cx="30" cy="0" r="1.8"/><path class="song" d="M-46 10q6-5 12 0t12 0 12 0 12 0 12 0 12 0 12 0"/></g>'''
T=f'''<!doctype html>
<html lang="vi" data-rt-toi>
<head>
<meta charset="utf-8">
<title>Hải trình Vè các lái</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Đi theo Vè các lái từ Huế vào Sài Gòn trên bản đồ, từng câu một.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Signika:wght@400;600;700&display=swap">
<style>
{open('kieu.css',encoding='utf-8').read()}
.s1{{fill:var(--buom)}}.s2{{fill:var(--buom2)}}.cot{{stroke:var(--chu);stroke-width:1.6;fill:none}}.than{{fill:var(--than)}}.vien{{stroke:#fff;stroke-width:2.2;fill:none}}.mt{{fill:#fff}}.ng{{fill:#111}}.song{{stroke:var(--bo);stroke-width:2;fill:none;stroke-linecap:round}}
@media (prefers-reduced-motion:no-preference){{#ghe{{animation:l 3.4s ease-in-out infinite;transform-origin:0 6px}}@keyframes l{{0%,100%{{transform:rotate(-2deg)}}50%{{transform:rotate(2.4deg) translateY(1.5px)}}}}}}
</style>
<link rel="stylesheet" href="/retro/retro.css?v=3">
<script src="/retro/retro.js?v=3" defer></script>
</head>
<body>
<main>
<div class="khung">
<div class="ban">
<div class="hinh">
<svg class="lon" role="img" aria-label="Bản đồ bờ biển miền Trung với con thuyền ở chỗ câu vè đang đọc">
<defs><path id="datl" vector-effect="non-scaling-stroke" d="{dat}"/><path id="dgl" vector-effect="non-scaling-stroke" d="{duong}"/></defs>
<g id="the" transform="translate(-900 -250) scale(6)"><use href="#datl" class="dat"/><use href="#dgl" class="duong"/><path id="qua" class="daqua"/></g>
<g id="tp"></g><g id="pin"></g><g id="nhan"></g><g id="thuyen" transform="translate(300 200)">{GHE}</g></svg>
<svg class="nho" viewBox="60 70 370 730" aria-hidden="true"><use href="#datl" class="dat"/><use href="#dgl" class="duong" style="stroke-dasharray:none;stroke-width:.8"/><path id="quanho" class="daqua"/><rect id="o" class="o"/><circle id="cham" r="13" fill="var(--than)"/></svg>
</div>
<div class="lai"><p class="cn" id="cn" aria-live="polite">{h(D['cau'][0])}</p><div class="gi" id="gi" tabindex="0" role="region" aria-label="Giải thích câu đang đọc"></div>
<div class="nut"><button id="chay" class="chay" type="button">Cho thuyền chạy</button><button id="truoc" type="button" aria-label="Câu trước">◀</button><button id="sau" type="button" aria-label="Câu sau">▶</button><span class="km" id="km"></span></div></div>
</div>
<div class="bai">
<h1>Hải trình Vè các lái</h1>
<p class="mo">Dân buôn đi ghe bầu ngày trước có bài vè kể tên từng mũi, từng vũng, từng cửa biển dọc đường, chỗ nào phải vát ra khơi, chỗ nào ghé lấy củi nước. Đây là bản hát vô, từ Huế vào Sài Gòn, {len(D['cau'])} câu. Cuộn tới câu nào, thuyền chạy tới chỗ đó.</p>
<ul class="kh"><li><span class="dd g">đã ghim</span></li><li><span class="dd x">ghim gần đúng</span></li><li><span class="dd c">chưa ghim</span></li></ul>
{bai}
</div>
</div>
<div class="duoi">
<h2>Lời vè và vị trí lấy từ đâu</h2>
<p>Vè các lái là thơ dân gian, không rõ người làm, và có nhiều bản khác nhau. Trang này chép bản hát vô ở <a href="https://cadao.me/ve/ve-cac-lai-hat-vo/">Ca dao Mẹ</a>, đọc ngày 28/12/2026. Lời chưa được đối chiếu với sách in, và trang nguồn không ghi điều kiện dùng lại.</p>
<p>Bài nhắc {tong} chỗ. {n['g']} chỗ đã ghim đúng nơi, {n['x']} chỗ ghim gần đúng theo xã hoặc theo vùng, {n['d']} chỗ là đoán, và {n['c']} chỗ chưa ghim vì chưa tìm được toạ độ hoặc các nguồn trái nhau. Lời giải thích do trang này tự viết, dựa vào thông tin trong chú thích của Ca dao Mẹ.</p>
<p>Toạ độ lấy từ chú thích của Ca dao Mẹ, từ Wikipedia (<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.vi">CC BY-SA 4.0</a>) và <a href="https://www.geonames.org/">GeoNames</a> (<a href="https://creativecommons.org/licenses/by/4.0/deed.vi">CC BY 4.0</a>, xem qua Wikipedia tiếng Cebu). Bờ biển vẽ từ <a href="https://www.naturalearthdata.com/">Natural Earth</a>, thuộc phạm vi công cộng; đảo quá nhỏ thì chỉ có chấm, không có hình. Tên xã, huyện, tỉnh theo cách gọi trước khi sáp nhập năm 2025.</p>
<p>Đường thuyền là đường vẽ phỏng theo thứ tự câu vè, dài chừng {km} km. Nó không phải hải đồ và không dùng để đi biển.</p>
<h2>{n['c']} chỗ chưa ghim</h2>
<p>Nếu bạn biết chỗ nào trong số này nằm ở đâu, đó là phần trang còn thiếu.</p>
{chua}
<h2>Các chỗ đã có trên bản đồ</h2>
{co}
</div>
</main>
<script type="application/json" id="dl">{js}</script>
<script>
{open('trang.js',encoding='utf-8').read()}
</script>
</body>
</html>
'''
open('../index.html','w',encoding='utf-8').write(T); print(len(T.encode()),tong,n,km)
