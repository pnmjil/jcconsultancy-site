(function(){
var $=function(s,c){return(c||document).querySelector(s)},$$=function(s,c){return[].slice.call((c||document).querySelectorAll(s))};
var WA='254735849506',EM='jconsultantsservices@gmail.com',mob=function(){return matchMedia('(max-width:980px)').matches};
var nb=$('.navbtn'),nav=$('#nav');
if(nb)nb.addEventListener('click',function(){var o=nav.classList.toggle('open');nb.setAttribute('aria-expanded',o);document.body.style.overflow=o?'hidden':''});
$$('.dd').forEach(function(d){
 $('.ddt',d).addEventListener('click',function(e){if(mob()||matchMedia('(hover:none)').matches){if(!d.classList.contains('open')){e.preventDefault();$$('.dd').forEach(function(o){o.classList.remove('open')});d.classList.add('open')}}});
 d.addEventListener('click',function(e){if(e.target.closest('.menu a')){d.classList.add('shut');d.classList.remove('open');if(document.activeElement)document.activeElement.blur()}});
 d.addEventListener('mouseleave',function(){d.classList.remove('shut')});
});
document.addEventListener('click',function(e){if(!e.target.closest('.dd'))$$('.dd').forEach(function(o){o.classList.remove('open')})});
var tb=$('.top');if(tb){addEventListener('scroll',function(){tb.hidden=scrollY<500},{passive:true});tb.addEventListener('click',function(){scrollTo({top:0,behavior:'smooth'})})}
$$('.cctl').forEach(function(c){var car=$('#'+c.dataset.for);$$('.cb',c).forEach(function(b){b.addEventListener('click',function(){car.scrollBy({left:(b.dataset.d==='1'?1:-1)*320,behavior:'smooth'})})})});
var gl=$('#gl');
if(gl){var cur='All',q=$('#gs'),none=$('#gnone');
 var run=function(){var n=0,t=q.value.toLowerCase();$$('.gcw',gl).forEach(function(c){var ok=(cur==='All'||c.dataset.t===cur)&&c.dataset.s.indexOf(t)>-1;c.hidden=!ok;if(ok)n++});none.hidden=n>0};
 q.addEventListener('input',run);$$('.chip').forEach(function(b){b.addEventListener('click',function(){cur=b.dataset.t;$$('.chip').forEach(function(x){x.classList.toggle('on',x===b)});run()})})}
var f=$('#qf');
if(f){var n=$('#qn'),s=$('#qs'),c=$('#qc'),r=$('#qr'),m=$('#qm'),w=$('#qwa'),em=$('#qem');
 var p=new URLSearchParams(location.search).get('s');if(p)[].slice.call(s.options).forEach(function(o){if(o.value===p)s.value=p});
 var build=function(){var sv=s.options[s.selectedIndex].text,t='Hello JC Consultancy, '+(n.value.trim()?'I am '+n.value.trim()+'. ':'')+'I need help with: '+sv+'.'+(c.value.trim()?' County/town: '+c.value.trim()+'.':'')+' Business already registered: '+r.value+'.'+(m.value.trim()?' '+m.value.trim():'');
  w.href='https://wa.me/'+WA+'?text='+encodeURIComponent(t);em.href='mailto:'+EM+'?subject='+encodeURIComponent('Request for help: '+sv)+'&body='+encodeURIComponent(t)};
 [n,s,c,r,m].forEach(function(x){x.addEventListener('input',build);x.addEventListener('change',build)});build();
 w.addEventListener('click',function(){setTimeout(function(){n.value='';c.value='';m.value='';s.selectedIndex=0;r.selectedIndex=0;build()},600)})}
/* NCA tools */
var N=window.NCA;
if(N){
 var kes=function(v){return v===null?'no limit':'KES '+(v>=1e6?(v/1e6)+' million':v.toLocaleString('en-KE'))};
 var t1=$('#t1');
 if(t1){var wt=$('#wt'),pv=$('#pv'),o1=$('#o1');
  var run1=function(){var v=parseFloat((pv.value||'').replace(/[^0-9.]/g,''));if(!v){o1.innerHTML='Enter a project value to see the class you need.';return}
   var k=wt.value,pick=N.cl[N.cl.length-1];for(var i=0;i<N.cl.length;i++){var L=N.cl[i].lim[k];if(L===null||v<=L){pick=N.cl[i];break}}
   o1.innerHTML='For a '+wt.options[wt.selectedIndex].text.toLowerCase()+' contract of <b>KES '+v.toLocaleString('en-KE')+'</b> you need at least <b>'+pick.n+'</b> (limit: '+kes(pick.lim[k])+').<br>Marks NCA expects: '+pick.m+'. Director qualification: '+pick.q+'.'};
  [wt,pv].forEach(function(x){x.addEventListener('input',run1)});run1()}
 var t2=$('#t2');
 if(t2){var ins=$$('.mk',t2),o2=$('#o2');
  var run2=function(){var tot=0;ins.forEach(function(i){var mx=+i.dataset.max,v=parseFloat(i.value)||0;v=Math.max(0,Math.min(mx,v));tot+=v});tot=Math.floor(tot);
   var pick=N.cl[N.cl.length-1];N.cl.forEach(function(c){if(tot>=c.lo&&tot<=c.hi)pick=c});
   o2.innerHTML='Total: <b>'+tot+' / 100</b>. This falls in <b>'+pick.n+'</b> (marks '+pick.m+'). Director qualification: '+pick.q+'.'};
  ins.forEach(function(i){i.addEventListener('input',run2)});run2()}
}
})();
