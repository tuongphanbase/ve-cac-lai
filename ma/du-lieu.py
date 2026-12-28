# Dựng dữ liệu: lời vè + địa danh + đường thuyền + bờ biển -> du-lieu.json
import json,math
L=open('ve.txt',encoding='utf-8').read().split('\n'); assert len(L)==182
N={x['n']:x for x in json.load(open('chu-thich.json',encoding='utf-8'))}
W='Wikipedia tiếng Việt';E='Wikipedia tiếng Anh';G='GeoNames';C='Ca dao Mẹ'
# --- sửa/bổ sung vị trí: n -> (lat,lon,nguồn,mức,chữ mới hoặc None). mức: g=ghim, x=theo xã/vùng gần, d=đoán, c=chưa ghim
S={
3:(10.77979,106.69899,C,'x','Tên cũ của vùng Sài Gòn và chung quanh. Ghim chung với Sài Gòn.'),
13:(16.19275,108.13091,G,'g',None),17:(16.07667,108.22278,W,'g',None),
18:(16.116,108.277,W,'g',None),24:(16.0,108.26,E,'g',None),
25:(15.95111,108.52306,W,'g',None),
30:(15.48724,108.67556,W,'x','Ghềnh đá đen ở xã Tam Hải, huyện Núi Thành, Quảng Nam. Ghim theo xã.'),
32:(15.49248,108.68345,G,'g',None),
43:(15.20485,108.89748,G,'x','Hang đá trong cụm đá Ông Câu, bờ nam cửa Sa Kỳ, xã Tịnh Kỳ, Quảng Ngãi. Ghim theo xã.'),
53:(14.85217,108.97459,G,'x','Cửa biển ở xã Phổ Quang, huyện Đức Phổ, Quảng Ngãi. Ghim theo xã.'),
61:(14.44472,109.12351,G,'x','Mũi đất cạnh cửa An Dũ, huyện Hoài Nhơn, Bình Định; xưa có nghề gốm. Ghim ở mũi An Dũ kế bên.'),
64:(None,None,None,'c','Ca dao Mẹ đặt ở xã Phổ Châu, Quảng Ngãi, tức phía bắc Tam Quan, ngược với thứ tự câu vè. Vì vậy chưa ghim.'),
68:(14.37254,109.12145,G,'g',None),
71:(14.25103,109.20896,G,'g','Đảo nhỏ thuộc xã Mỹ An, huyện Phù Mỹ, Bình Định.'),
70:(None,None,None,'c','Có người cho là Gành Mác ở Quảng Ngãi, nhưng câu vè đang ở Bình Định. Chưa rõ ở đâu.'),
72:(None,None,None,'c','Ca dao Mẹ chỉ Hòn Ông Già gần Cù lao Xanh, cách chỗ câu vè đang nói khá xa về phía nam. Vì vậy chưa ghim.'),
76:(None,None,None,'c','Ca dao Mẹ chỉ Hòn Khô ở Nhơn Hải, Quy Nhơn, nhưng câu vè lúc này còn ở quãng Phù Mỹ, Phù Cát. Vì vậy chưa ghim.'),
67:(None,None,None,'c','Hòn Tranh, còn gọi Hòn Quy, đảo nhỏ sát bờ trước cửa Hà Ra cũ, Bình Định; nước rút có thể đi bộ ra.'),
87:(13.8,109.28333,G,'g',None),88:(13.775,109.28333,G,'g','Vũng biển nhỏ nhiều san hô và làng cùng tên, ven bán đảo Phương Mai, Bình Định.'),
89:(13.75485,109.28757,G,'g','Mũi đá nhọn cuối bán đảo Phương Mai, Bình Định; còn gọi mũi Yến.'),
93:(13.57,109.30,G,'g',None),
95:(13.58947,109.24067,W,'g','Đầm nước mặn ven biển phía bắc Sông Cầu, Phú Yên, cùng tên với đèo Cù Mông ở ranh giới Bình Định.'),
96:(13.5,109.3,G,'g',None),
101:(13.42806,109.24944,W,'g','Vịnh và đèo ở Sông Cầu, Phú Yên.'),
102:(13.38032,109.28078,G,'d','Đoán: GeoNames có một Hòn Yến ngay cửa vịnh Xuân Đài, hợp thứ tự câu vè. Ca dao Mẹ thì chỉ Hòn Yến ở xã An Hòa, xa hơn về phía nam.'),
103:(13.4556,109.22348,G,'g',None),
110:(13.18864,109.28928,C,'x','Làng biển, nay là thôn Mỹ Quang, xã An Chấn, Phú Yên. Ghim theo xã.'),
111:(13.18333,109.31667,G,'g','Đảo nhỏ ngoài bãi biển Ma Liên, Phú Yên.'),
113:(13.08913,109.30976,C,'x','Tên xưa của bãi biển Tuy Hòa, Phú Yên. Ghim theo thành phố.'),
114:(13.07778,109.29722,W,'g',None),
118:(12.89654,109.45699,W,'g','Mũi Đại Lãnh, còn gọi Mũi Điện, có hải đăng, huyện Đông Hòa, Phú Yên.'),
119:(12.8985,109.40144,G,'g',None),
124:(12.84167,109.35611,W,'g','Tên xưa của bãi biển Đại Lãnh, Khánh Hòa.'),
131:(12.6422,109.38433,G,'x','Bãi trên vịnh Vân Phong, thôn Khải Lương, xã Vạn Thạnh, Khánh Hòa; tên gốc là Bảy Giếng. Ghim theo xã.'),
132:(12.68288,109.29474,C,'x','Vũng nhỏ kín gió trong vịnh Vân Phong, Khánh Hòa. Ghim ở giữa vịnh.'),
137:(12.36226,109.37533,G,'g',None),
141:(12.02203,109.32293,G,'g',None),
142:(12.08851,109.19552,C,'g','Bãi biển giữa Nha Trang và Cam Ranh, xã Cam Hải Đông, huyện Cam Lâm, Khánh Hòa.'),
147:(11.73091,109.22333,G,'g',None),
161:(11.22231,108.73991,G,'g',None),
174:(10.95929,108.3013,G,'x','Núi nhỏ và bãi biển ở phường Mũi Né, Phan Thiết, Bình Thuận. Ghim theo phường.'),
181:(10.77267,107.88036,G,'x','Cửa biển vùng Tân Thuận, huyện Hàm Thuận Nam, Bình Thuận; từng có đồn binh. Ghim theo xã, nên lệch vào đất liền.'),
183:(10.65993,107.77206,G,'g',None),
194:(None,None,None,'c','Ca dao Mẹ coi Thùy Vân và Kỳ Vân là một, nhưng câu vè nhắc hai tên liền nhau. Chưa rõ chỗ riêng của Thùy Vân.'),
192:(None,None,None,'c','Có thể là cách đọc trại của Bà Rịa; chưa chắc.'),
170:(None,None,None,'c','Ca dao Mẹ chỉ vách đá trên sông Dinh ở La Gi, xa hẳn quãng câu vè đang nói. Vì vậy chưa ghim.'),
56:(None,None,None,'c','Theo mạch vè là bãi cát dài ven bờ Quảng Ngãi. Chưa rõ quãng nào.'),
36:(None,None,None,'c','Mũi đất, đoán là ở Quảng Ngãi.'),
155:(None,None,None,'c','Có người cho là chín bậc đá cao ở Ninh Thuận; chưa có gì chắc chắn.'),
9:(None,None,None,'c','Có bản chép là Hòn Om. Chưa rõ ở đâu.'),
158:(None,None,None,'c','Chỗ thờ cá voi. Theo mạch vè là quanh Cà Ná.'),
134:(None,None,None,'c','Đảo nhỏ phía đông bắc bãi biển Nha Trang, Khánh Hòa.'),
14:(None,None,None,'c','Bến thuyền dưới chân đèo Hải Vân.'),
97:(None,None,None,'c','Tên một đơn vị hành chính cũ của Phú Yên. Chưa rõ chỗ ngày nay.'),
106:(None,None,None,'c','Chưa rõ ở đâu; có bản chép là "gác xối", nên có khi không phải tên đất.'),
180:(10.70236,107.96376,C,'g',None),
130:(None,None,None,'c','Núi ở Khánh Hòa, óng ánh như xà cừ lúc mặt trời lặn.'),
168:(None,None,None,'c','Mũi đất do nhánh núi nhô ra biển, Bình Thuận.'),
166:(None,None,None,'c','Cửa biển ở huyện Tuy Phong, Bình Thuận; có lẽ nay đã bị bồi lấp.'),
171:(11.03792,108.39957,C,'g','Hòn Hồng, núi sát biển cao 236 m, phía đông bắc Phan Thiết, Bình Thuận.'),
184:(None,None,None,'c','Đảo cách bờ La Gi gần 2 km, Bình Thuận, có đền Chăm thờ Thiên Y Thánh Mẫu.'),
185:(None,None,None,'c','Rạn đá nhỏ nhô khỏi mặt biển, vùng Hàm Tân, Bình Thuận.'),
182:(None,None,None,'c','Đỉnh đồi cao vùng La Gi, Bình Thuận, nhìn được ra biển.'),
189:(None,None,None,'c','Nay đọc là Xích Lam, sông và cửa cảng cũ ở Bà Rịa - Vũng Tàu.'),
153:(11.40961,108.99897,C,'g','Vũng biển hình gần tròn ở thôn Vĩnh Tường, xã Phước Dinh, Ninh Thuận.'),
199:(10.95796,106.84247,C,'x','Xưa chỉ chung cả Nam Bộ, nay là tên một tỉnh. Ghim ở Biên Hòa.'),
197:(10.77979,106.69899,C,'g','Nay là Thành phố Hồ Chí Minh. Ghim ở Nhà thờ Đức Bà.'),
48:(15.12414,108.81164,C,'g','Tỉnh hai bên sông Trà Khúc. Ghim ở thành phố Quảng Ngãi.'),
49:(15.13209,108.81121,C,'g',None),
44:(15.25307,108.93205,C,'g',None),
}
XA={8:0,31:'xã',63:'xã',65:'xã',74:'thôn',79:'xã',81:'xã',99:'xã',150:'thôn',151:'vùng',160:'vùng',169:'xã',195:'xã'}
KHONG='Chưa tìm ra ở đâu; Ca dao Mẹ cũng ghi là chưa rõ.'
# tên không có chú thích trong nguồn: (câu, chữ, lat, lon, nguồn, mức, nay)
T=[
(29,'Hòn Lá',15.97338,108.44793,G,'g','Đảo nhỏ trong cụm Cù lao Chàm, Quảng Nam.'),
(29,'Hòn Lụi',None,None,None,'c','Theo câu vè là một đảo trong cụm Cù lao Chàm. Chưa rõ hòn nào.'),
(29,'Hòn Tai',15.90611,108.53685,G,'g','Đảo nhỏ phía nam cụm Cù lao Chàm, Quảng Nam.'),
(31,'Hòn Khô',None,None,None,'c','Theo câu vè là một đảo trong cụm Cù lao Chàm. Chưa có toạ độ.'),
(31,'Hòn Dài',15.94371,108.48085,G,'g','Đảo nhỏ trong cụm Cù lao Chàm, Quảng Nam.'),
(33,'Hòn Nồm',None,None,None,'c','Theo câu vè là hòn đảo lẻ ngoài Cửa Đại. Chưa có toạ độ.'),
(63,'Trống Kinh',None,None,None,'c','Chưa tìm ra ở đâu.'),
(80,'Gành Ba',13.5,109.3,G,'g','Tức Vũng Trích ở câu trên: mũi đất phía bắc che vịnh Xuân Đài, Phú Yên.'),
(88,'Hòn Trào',None,None,None,'c','Theo câu vè là hòn đảo giữa lạch, quãng Tuy An, Phú Yên. Chưa có toạ độ.'),
(89,'Hòn Yến',13.23739,109.28224,G,'x','Đảo đá ngoài khơi xã An Hòa, huyện Tuy An, Phú Yên. Ghim theo xã.'),
(89,'Hòn Mác',None,None,None,'c','Theo câu vè là đảo gần Ma Liên, Phú Yên. Chưa có toạ độ.'),
(90,'Hòn Dứa',None,None,None,'c','Đảo nhỏ ngoài bãi biển Ma Liên, Phú Yên, cạnh Hòn Chùa. Chưa có toạ độ riêng.'),
(165,'Rạn Đập',None,None,None,'c','Rạn đá nhỏ nhô khỏi mặt biển, vùng Hàm Tân, Bình Thuận.'),
(165,'Rạn Hồ',None,None,None,'c','Rạn đá nhỏ nhô khỏi mặt biển, vùng Hàm Tân, Bình Thuận.'),
(167,'Hòn Bà',None,None,None,'c','Trùng tên hòn đảo ngoài La Gi. Câu này đã sang quãng Hồ Tràm nên chưa rõ có phải một chỗ.'),
(174,'Kỳ Vân',10.37947,107.24291,C,'g','Mũi núi cao chừng 327 m ở Long Hải, Bà Rịa - Vũng Tàu.'),
]
# câu có chữ lặp lại tên đã ghim (không tính thêm địa danh)
LAP=[(22,'Cửa Hàn',17),(93,'Bãi Dinh',113),(126,'Vũng Găng',148),(126,'Đá Vách',147),(136,'Mũi Dinh',154),(143,'Cà Ná',157),(181,'Gia Định',3)]
def f(s,q,p=0): return s.lower().find(q.lower(),p)
out=[[] for _ in L]; tu=[[] for _ in L]
i=p=0
for n in range(1,201):
    x=N[n]
    if n in(27,38,104,107,109,129,156,200):continue
    s={71:'Hòn Đụn',185:'Rạn Gõ',111:'Hòn Chùa'}.get(n,x['trong_ve'])
    j,q=i,p
    while f(L[j],s,q)<0: j+=1;q=0
    a=f(L[j],s,q); i,p=j,a+len(s)
    chu=L[j][a:a+len(s)]
    if not x['dia_danh']:
        tu[j].append(dict(a=a,b=a+len(s),ten=chu,nay=x['nghia'])); continue
    d=dict(n=n,a=a,b=a+len(s),ten=chu,nay=x['nay'],lat=x['lat'],lon=x['lon'],ng=C if x['lat'] else None,m='g' if x['lat'] else 'c')
    if x['chac']=='khong': d['nay']=KHONG
    if XA.get(n): d['m']='x'; d['nay']=d['nay'].rstrip('.')+'. Ghim theo '+XA[n]+'.'
    if n in S:
        la,lo,ng,m,t=S[n]; d.update(lat=la,lon=lo,ng=ng,m=m)
        if t: d['nay']=t
    if n in(81,141,114): d['hien']={81:'Hòn Vọng Phu',141:'Hòn Nội, Hòn Ngoại',114:'Tháp Nhạn'}[n]
    out[j].append(d)
for c,chu,la,lo,ng,m,t in T:
    a=f(L[c],chu); assert a>=0,(c,chu,L[c])
    out[c].append(dict(n=None,a=a,b=a+len(chu),ten=chu,nay=t,lat=la,lon=lo,ng=ng,m=m))
co={d['n']:d for o in out for d in o if d['n']}
for c,chu,n in LAP:
    a=f(L[c],chu); assert a>=0,(c,chu,L[c])
    out[c].append(dict(co[n],a=a,b=a+len(chu),ten=L[c][a:a+len(chu)],lap=1))
for o in out:
    o.sort(key=lambda d:d['a'])
    for u,v in zip(o,o[1:]): assert u['b']<=v['a'],(u,v)
# --- toạ độ phẳng
K=math.cos(math.radians(13.5)); X0,Y0=105.5,17.4
def xy(lon,lat): return ((lon-X0)*K*100,(Y0-lat)*100)
# --- đường thuyền tự vẽ (lon,lat); s=1: đoạn sông
R=[(107.579,16.468,1),(107.60,16.53,1),(107.63,16.585,1),(107.67,16.62,0),(107.80,16.52,0),(107.93,16.42,0),(108.02,16.40,0),(108.14,16.31,0),(108.24,16.265,0),(108.228,16.20,0),(108.20,16.15,0),(108.235,16.185,0),(108.29,16.205,0),(108.36,16.16,0),(108.34,16.06,0),(108.36,15.98,0),(108.43,15.93,0),(108.45,15.87,0),(108.58,15.68,0),(108.73,15.54,0),(108.83,15.46,0),(108.98,15.33,0),(109.02,15.24,0),(108.99,15.12,0),(109.05,14.92,0),(109.14,14.74,0),(109.16,14.60,0),(109.18,14.44,0),(109.18,14.36,0),(109.25,14.25,0),(109.27,14.12,0),(109.32,14.00,0),(109.335,13.90,0),(109.335,13.78,0),(109.30,13.70,0),(109.33,13.60,0),(109.38,13.50,0),(109.36,13.38,0),(109.38,13.28,0),(109.36,13.17,0),(109.38,13.07,0),(109.47,12.97,0),(109.50,12.88,0),(109.44,12.83,0),(109.45,12.74,0),(109.51,12.65,0),(109.47,12.52,0),(109.42,12.42,0),(109.36,12.33,0),(109.25,12.27,0),(109.235,12.21,0),(109.25,12.16,0),(109.28,12.06,0),(109.315,11.95,0),(109.32,11.85,0),(109.28,11.76,0),(109.25,11.67,0),(109.20,11.57,0),(109.11,11.50,0),(109.06,11.42,0),(109.06,11.33,0),(108.95,11.29,0),(108.86,11.25,0),(108.79,11.18,0),(108.73,11.13,0),(108.62,11.13,0),(108.55,11.12,0),(108.50,11.02,0),(108.42,10.96,0),(108.34,10.90,0),(108.28,10.88,0),(108.17,10.90,0),(108.11,10.89,0),(108.06,10.76,0),(108.02,10.66,0),(107.95,10.66,0),(107.86,10.65,0),(107.78,10.61,0),(107.65,10.55,0),(107.52,10.45,0),(107.42,10.42,0),(107.27,10.34,0),(107.20,10.36,0),(107.10,10.30,0),(107.04,10.32,0),(107.01,10.40,1),(106.96,10.47,1),(106.90,10.55,1),(106.82,10.63,1),(106.76,10.70,1),(106.71,10.775,1)]
P=[xy(a,b) for a,b,_ in R]
# làm mượt Catmull-Rom, bước đều
def cr(p0,p1,p2,p3,t):
    return tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3) for a,b,c,d in zip(p0,p1,p2,p3))
D=[];song=[]
for k in range(len(P)-1):
    a=P[max(k-1,0)];d=P[min(k+2,len(P)-1)]
    for t in range(12): D.append(cr(a,P[k],P[k+1],d,t/12)); song.append(R[k][2] and R[k+1][2])
D.append(P[-1]);song.append(1)
cum=[0]
for a,b in zip(D,D[1:]): cum.append(cum[-1]+math.dist(a,b))
KM=1.112 # 1 đơn vị = 0,01 độ vĩ
print('dài đường vẽ',round(cum[-1]*KM),'km')
def chieu(pt): 
    k=min(range(len(D)),key=lambda k:math.dist(D[k],pt)); return cum[k],math.dist(D[k],pt)*KM
neo=[None]*182
for c,o in enumerate(out):
    v=[chieu(xy(d['lon'],d['lat']))[0] for d in o if d['lat'] and d['m']!='d']
    if v: neo[c]=sum(v)/len(v)
for c in range(11): neo[c]=0
neo[181]=neo[180]=neo[179]=cum[-1]
# câu quay lại nhìn đảo/đất xa thì giữ thuyền tại chỗ: không lùi
m=0
for c in range(182):
    if neo[c] is None: continue
    if neo[c]<m-1: print('lùi',c+1,L[c],round((m-neo[c])*KM),'km')
    neo[c]=m=max(m,neo[c])
k=[c for c in range(182) if neo[c] is not None]
for a,b in zip(k,k[1:]):
    for c in range(a+1,b): neo[c]=neo[a]+(neo[b]-neo[a])*(c-a)/(b-a)
xa=[(round(chieu(xy(d['lon'],d['lat']))[1]),c+1,d['ten']) for c,o in enumerate(out) for d in o if d['lat']]
print('xa đường >15km',[x for x in xa if x[0]>15])
# --- bờ biển: Natural Earth 10m (land + minor islands), đã cắt theo khung kinh độ 105,5-111, vĩ độ 9-17,9
polys=[[xy(*p) for p in r] for r in json.load(open('bo-bien.json'))]
print('mảnh đất',len(polys),sum(map(len,polys)),'điểm')
def trong(pt,po):
    r=False;x,y=pt
    for i in range(len(po)):
        a,b=po[i-1],po[i]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: r=not r
    return r
def ll(p): return round(p[0]/100/K+X0,3),round(Y0-p[1]/100,3)
cham=[ll(D[k]) for k in range(len(D)) if not song[k] and any(trong(D[k],po) for po in polys)]
print('đường biển chạm đất:',cham)
def path(pts,z=True): return 'M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+('Z' if z else '')
CH=[(0,'Mở lời ở Huế','Huế'),(11,'Thuận An tới đèo Hải Vân','Huế'),(21,'Cửa Hàn, Sơn Trà, Cù lao Chàm','Đà Nẵng, Quảng Nam'),(34,'Bàn Than tới Sa Huỳnh','Quảng Nam, Quảng Ngãi'),(53,'Tam Quan tới hòn Vọng Phu','Bình Định'),(72,'Quy Nhơn tới Sông Cầu','Bình Định, Phú Yên'),(84,'Mái Nhà tới Đá Bia','Phú Yên'),(100,'Vũng Rô tới Hòn Khói','Phú Yên, Khánh Hòa'),(116,'Nha Trang tới Vũng Găng','Khánh Hòa, Ninh Thuận'),(132,'Phan Rang, Mũi Dinh, Cà Ná','Ninh Thuận'),(144,'La Gàn tới Phan Thiết','Bình Thuận'),(156,'Kê Gà tới La Gi','Bình Thuận'),(166,'Hồ Tràm, Vũng Tàu, Sài Gòn','Bà Rịa - Vũng Tàu, Sài Gòn')]
for c,t,_ in CH: print(c+1,t,'|',L[c])
idx=sorted({c for c in range(len(D))})
data=dict(cau=L,dd=out,tu=tu,neo=[round(v,2) for v in neo],chang=CH,
 duong=[[round(x,2),round(y,2)] for x,y in D],cum=[round(v,2) for v in cum],song=[int(bool(s)) for s in song],km=KM,
 dat=''.join(path(p) for p in polys),K=K)
for o in out:
    for d in o:
        if d['lat']: d['x'],d['y']=[round(v,2) for v in xy(d['lon'],d['lat'])]
json.dump(data,open('du-lieu.json','w'),ensure_ascii=False)
A=[d for o in out for d in o if not d.get('lap')]
import collections
print(len(A),collections.Counter(d['m'] for d in A), 'gia dinh?',[d for d in A if d['n']==3])
for c,o in enumerate(out):
    for d in o: 
        if 'hú thích' in d['nay']: print('CT',c+1,d['ten'],d['nay'])
