(function(){
var D=JSON.parse(document.getElementById('dl').textContent),$=function(q){return document.querySelector(q)};
var NS='http://www.w3.org/2000/svg',lon=$('.lon'),hinh=$('.hinh'),the=$('#the'),qua=$('#qua'),thuyen=$('#thuyen'),gPin=$('#pin'),gNhan=$('#nhan'),gTp=$('#tp'),oKhung=$('#o'),cham=$('#cham'),quaNho=$('#quanho');
var nghi=window.matchMedia?matchMedia('(prefers-reduced-motion: reduce)'):{matches:false};
var cau=[].slice.call(document.querySelectorAll('.cau')),i=0,chay=null,khoa=0,raf=0;
var cam={x:0,y:0,s:6},dich={x:0,y:0,s:6},t=0,tDich=0,huong=1;
function el(n,a,c){var e=document.createElementNS(NS,n);for(var k in a)e.setAttribute(k,a[k]);if(c)c.appendChild(e);return e}
function tai(l){var c=D.cum,a=0,b=c.length-1;while(b-a>1){var m=(a+b)>>1;if(c[m]<=l)a=m;else b=m}var f=(l-c[a])/((c[b]-c[a])||1);f=Math.max(0,Math.min(1,f));return{x:D.duong[a][0]+(D.duong[b][0]-D.duong[a][0])*f,y:D.duong[a][1]+(D.duong[b][1]-D.duong[a][1])*f,k:a}}
var pins=[];D.dd.forEach(function(o,c){o.forEach(function(d){if(d.x==null||d.lap)return;var g=el('g',{'class':'pin '+d.m},gPin);el('circle',{r:4.5},g);pins.push({d:d,c:c,g:g})})});
var tps=D.tp.map(function(p){var g=el('g',{'class':'tp'},gTp);el('rect',{x:-3,y:-3,width:6,height:6},g);var tx=el('text',{x:-8,y:4,'text-anchor':'end'},g);tx.textContent=p[0];return{g:g,x:p[1],y:p[2],ten:p[0]}});
function co(){return{w:hinh.clientWidth||700,h:hinh.clientHeight||500}}
function nhinDen(c){
 var z=co(),b=tai(D.neo[c]),ds=D.dd[c].filter(function(d){return d.x!=null&&d.ten!=='Đồng Nai'&&!(c<11&&d.ten==='Gia Định')});
 var x0=b.x,x1=b.x,y0=b.y,y1=b.y;ds.forEach(function(d){x0=Math.min(x0,d.x);x1=Math.max(x1,d.x);y0=Math.min(y0,d.y);y1=Math.max(y1,d.y)});
 var nh=Math.min(z.w,z.h),smax=nh/38,s=Math.min(z.w*.5/Math.max(x1-x0,1),(z.h-150)*.75/Math.max(y1-y0,1),smax);s=Math.max(s,nh/170);
 return{x:(x0+x1)/2-(z.h<420?30:50)/s,y:(y0+y1)/2-10/s,s:s}
}
function ve(){
 var z=co(),bw=z.h<420?.72:1,b=tai(t),X=function(x){return(x-cam.x)*cam.s+z.w/2},Y=function(y){return(y-cam.y)*cam.s+z.h/2};
 the.setAttribute('transform','translate('+(z.w/2-cam.x*cam.s)+' '+(z.h/2-cam.y*cam.s)+') scale('+cam.s+')');
 var p='M'+D.duong.slice(0,b.k+1).map(function(q){return q[0]+' '+q[1]}).join('L')+'L'+b.x+' '+b.y;
 qua.setAttribute('d',p);quaNho.setAttribute('d',p);
 thuyen.setAttribute('transform','translate('+X(b.x)+' '+Y(b.y)+') scale('+(huong*bw)+' '+bw+')');
 pins.forEach(function(q){var x=X(q.d.x),y=Y(q.d.y),an=x<-20||y<-20||x>z.w+20||y>z.h+20;q.g.style.display=an?'none':'';if(!an)q.g.setAttribute('transform','translate('+x+' '+y+')');
  var cl='pin '+q.d.m+(D.dd[i].some(function(d){return d.x===q.d.x&&d.y===q.d.y})?' nay':q.c<i?' qua':'');if(q.cl!==cl){q.cl=cl;q.g.setAttribute('class',cl)}});
 // nhãn câu đang đọc
 var ds=D.dd[i].filter(function(d){return d.x!=null}).map(function(d){return{d:d,x:X(d.x),y:Y(d.y)}}).filter(function(q){return q.x>0&&q.y>0&&q.x<z.w&&q.y<z.h}).sort(function(a,c){return a.y-c.y});
 while(gNhan.childNodes.length>ds.length)gNhan.removeChild(gNhan.lastChild);
 var truoc={t:-99,p:-99},bx=X(b.x);
 ds.forEach(function(q,k){var g=gNhan.childNodes[k];if(!g){g=el('g',{'class':'nhan'},gNhan);el('line',{},g);el('text',{},g)}
  var ben=q.x<=bx?'t':'p',ten=q.d.hien||q.d.ten,rong=ten.length*9+14;var bo=z.h<420?[76,134]:[150,266];if(ben==='t'&&q.x-rong<(q.y>z.h-bo[1]?bo[0]:4))ben='p';if(ben==='p'&&q.x+rong>z.w-4)ben='t';
  var ly=Math.max(q.y,truoc[ben]+22);truoc[ben]=ly;var lx=q.x+(ben==='t'?-12:12),tx=g.lastChild,ln=g.firstChild;
  if(tx.textContent!==ten)tx.textContent=ten;tx.setAttribute('x',lx);tx.setAttribute('y',ly+5);tx.setAttribute('text-anchor',ben==='t'?'end':'start');
  ln.setAttribute('x1',q.x);ln.setAttribute('y1',q.y);ln.setAttribute('x2',lx);ln.setAttribute('y2',ly);ln.style.display=ly-q.y>3?'':'none'});
 tps.forEach(function(q){var x=X(q.x),y=Y(q.y),an=x<60||y<14||x>z.w||y>z.h-8||(x<(z.h<420?150:230)&&y>z.h-(z.h<420?134:266))||ds.some(function(e){return Math.abs(e.y-y)<24&&Math.abs(e.x-x)<150});q.g.style.display=an?'none':'';if(!an)q.g.setAttribute('transform','translate('+x+' '+y+')')});
 oKhung.setAttribute('x',cam.x-z.w/2/cam.s);oKhung.setAttribute('y',cam.y-z.h/2/cam.s);oKhung.setAttribute('width',z.w/cam.s);oKhung.setAttribute('height',z.h/cam.s);
 cham.setAttribute('cx',b.x);cham.setAttribute('cy',b.y);
}
function buoc(){
 raf=0;var k=nghi.matches?1:.09,dt=tDich-t;
 t+=Math.abs(dt)<.02?dt:dt*k;var xong=t===tDich;
 ['x','y'].forEach(function(a){var e=dich[a]-cam[a];if(Math.abs(e)*cam.s<.3)cam[a]=dich[a];else{cam[a]+=e*k;xong=false}});
 var r=dich.s/cam.s;if(Math.abs(r-1)<.002)cam.s=dich.s;else{cam.s*=Math.pow(r,k);xong=false}
 ve();if(!xong)raf=requestAnimationFrame(buoc)
}
function esc(s){return s.replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
function chon(c,nhay){
 c=Math.max(0,Math.min(D.cau.length-1,c));
 var b=tai(D.neo[c]),e=D.duong[Math.min(b.k+10,D.duong.length-1)];if(Math.abs(e[0]-b.x)>1.5)huong=e[0]>b.x?1:-1;
 cau[i].classList.remove('nay');cau[i].removeAttribute('aria-current');i=c;cau[i].classList.add('nay');cau[i].setAttribute('aria-current','true');
 $('#cn').textContent=D.cau[i];
 var h=D.dd[i].map(function(d){return'<p><b>'+esc(d.hien||d.ten)+'.</b> '+esc(d.nay)+(d.m==='c'?' <i>Chưa ghim.</i>':'')+'</p>'}).concat(D.tu[i].map(function(d){return'<p><b>'+esc(d.ten)+'</b>: '+esc(d.nay)+'.</p>'}));
 $('#gi').innerHTML=h.join('')||'<p><i>Câu này không nhắc nơi nào.</i></p>';$('#gi').scrollTop=0;
 $('#km').textContent='Câu '+(i+1)+'/'+D.cau.length+', chừng '+Math.round(D.neo[i]*D.km/10)*10+'\u00a0km';
 $('#truoc').disabled=i===0;$('#sau').disabled=i===D.cau.length-1;
 dich=nhinDen(i);tDich=D.neo[i];
 if(nhay){cam={x:dich.x,y:dich.y,s:dich.s};t=tDich;ve()}else if(!raf)raf=requestAnimationFrame(buoc)
}
function dong(){return innerWidth>=900?innerHeight*.45:$('.ban').offsetHeight+Math.min(90,(innerHeight-$('.ban').offsetHeight)*.35)}
function toi(c){c=Math.max(0,Math.min(D.cau.length-1,c));chon(c);khoa=Date.now()+(nghi.matches?200:900);var r=cau[c].getBoundingClientRect();scrollTo({top:Math.max(0,scrollY+r.top-dong()+r.height/2),behavior:nghi.matches?'auto':'smooth'})}
function dung(){if(chay){clearInterval(chay);chay=null}$('#chay').textContent='Cho thuyền chạy'}
function cuon(){
 if(Date.now()<khoa)return;var y=dong(),tot=0,kc=1e9;
 for(var k=0;k<cau.length;k++){var r=cau[k].getBoundingClientRect(),d=Math.abs(r.top+r.height/2-y);if(d<kc){kc=d;tot=k}else if(d>kc+400)break}
 if(tot!==i)chon(tot)
}
var cho=0;addEventListener('scroll',function(){if(!cho)cho=requestAnimationFrame(function(){cho=0;cuon()})},{passive:true});
['wheel','touchmove'].forEach(function(e){addEventListener(e,function(){khoa=0;if(chay)dung()},{passive:true})});
addEventListener('resize',function(){dich=nhinDen(i);cam={x:dich.x,y:dich.y,s:dich.s};ve()});
cau.forEach(function(a,k){a.addEventListener('click',function(e){e.preventDefault();dung();toi(k)})});
document.querySelectorAll('.toi').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();dung();toi(+a.getAttribute('href').slice(2)-1);cau[i].focus({preventScroll:true})})});
$('#truoc').addEventListener('click',function(){dung();toi(i-1)});
$('#sau').addEventListener('click',function(){dung();toi(i+1)});
$('#chay').addEventListener('click',function(){if(chay)return dung();if(i===D.cau.length-1)toi(0);this.textContent='Dừng thuyền';chay=setInterval(function(){if(i>=D.cau.length-1)return dung();toi(i+1)},2600)});
var m=/^#c(\d+)$/.exec(location.hash);chon(m?+m[1]-1:0,true);
})();
