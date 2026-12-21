/* 一本の線が、置かれた点（.node）を縫ってページを貫く。
   スクロールで線が伸び、歩夢はその先端に立つ。
   線が届いた声だけ、薄墨から墨になる。 */
(function(){
var svg=document.getElementById('wire'),ghost=svg.querySelector('.ghost'),ink=svg.querySelector('.ink'),
walker=document.getElementById('walker'),len=0,pts=[];
var reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
function build(){
  var nodes=[].slice.call(document.querySelectorAll('.node'));
  pts=nodes.map(function(n){var r=n.getBoundingClientRect();
    return{x:r.left+scrollX+r.width/2,y:r.top+scrollY+r.height/2}});
  if(pts.length<2)return;
  var d='M'+pts[0].x+','+pts[0].y;
  for(var i=0;i<pts.length-1;i++){
    var p0=pts[i-1]||pts[i],p1=pts[i],p2=pts[i+1],p3=pts[i+2]||p2;
    /* 縦に流れる図面の線。横へ暴れさせない */
    var c1x=p1.x+(p2.x-p0.x)/7,c1y=p1.y+(p2.y-p1.y)/2.4,
        c2x=p2.x-(p3.x-p1.x)/7,c2y=p2.y-(p2.y-p1.y)/2.4;
    d+=' C'+c1x+','+c1y+' '+c2x+','+c2y+' '+p2.x+','+p2.y;
  }
  svg.setAttribute('height',document.documentElement.scrollHeight);
  svg.setAttribute('width',document.documentElement.clientWidth);
  ghost.setAttribute('d',d);ink.setAttribute('d',d);
  len=ink.getTotalLength();ink.style.strokeDasharray=len;
  draw();
}
function lengthAtY(y){ /* yに届くまでの線の長さ */
  var lo=0,hi=len;
  for(var i=0;i<28;i++){var m=(lo+hi)/2;
    if(ink.getPointAtLength(m).y<y)lo=m;else hi=m}
  return lo;
}
function draw(){
  if(!len)return;
  var reach=reduced?len:lengthAtY(scrollY+innerHeight*0.62);
  ink.style.strokeDashoffset=len-reach;
  var p=ink.getPointAtLength(Math.max(0,Math.min(len,reach)));
  walker.style.left=p.x+'px';walker.style.top=p.y+'px';
  walker.style.opacity=(reach>10&&reach<len-10)?1:0;
  document.querySelectorAll('.voice').forEach(function(v){
    var r=v.getBoundingClientRect();
    if(r.top+scrollY<p.y+innerHeight*0.12)v.classList.add('lit')});
  document.querySelectorAll('.reveal:not(.in)').forEach(function(e){
    if(e.getBoundingClientRect().top<innerHeight*0.86)e.classList.add('in')});
}
var t;addEventListener('scroll',function(){requestAnimationFrame(draw)},{passive:true});
addEventListener('resize',function(){clearTimeout(t);t=setTimeout(build,160)});
addEventListener('load',build);
document.querySelectorAll('img,video').forEach(function(i){i.addEventListener('load',build);i.addEventListener('loadedmetadata',build)});
build();setTimeout(build,600);setTimeout(build,1800);
})();
