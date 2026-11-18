#!/usr/bin/env python3
"""The whole book as one continuous, scrollable document.

build_book.py writes one file per chapter, which is right for printing and for
the record. This module writes the other thing a reader needs: a single page
that holds every chapter, with a rail down the left, a progress bar, zoom and
arrow-key paging between sections, and wide tables that can be dragged sideways.
"""
import html
import re

READER_CSS = r"""
body.reader{background:#ece9e0}
.rtop{position:fixed;top:0;left:0;right:0;z-index:50;display:flex;align-items:center;
  gap:.7rem;padding:.45rem .9rem;background:rgba(251,250,247,.96);
  border-bottom:1px solid var(--rule);backdrop-filter:blur(6px);
  font-family:var(--sans);font-size:.72rem;letter-spacing:.04em}
.rtop .ttl{font-weight:600;color:var(--ink);margin-right:auto;white-space:nowrap;
  overflow:hidden;text-overflow:ellipsis}
.rtop button{border:1px solid var(--rule);background:var(--paper);color:var(--ink);
  border-radius:6px;padding:.25rem .5rem;cursor:pointer;font:inherit}
.rtop button:hover{border-color:var(--ink)}
#prog{position:fixed;top:0;left:0;height:3px;background:var(--saffron);z-index:60;width:0}
.rwrap{display:grid;grid-template-columns:250px minmax(0,1fr);gap:2.4rem;
  max-width:1240px;margin:0 auto;padding:3.4rem 1.6rem 6rem;align-items:start}
.rwrap.full{max-width:none}
.rrail{position:sticky;top:3.1rem;max-height:calc(100vh - 4rem);overflow:auto;
  font-family:var(--sans);font-size:.72rem;line-height:1.5;padding-right:.6rem;
  border-right:1px solid var(--rule)}
.rrail h2{font-size:.6rem;letter-spacing:.16em;text-transform:uppercase;color:var(--mute);
  margin:.2rem 0 .7rem;font-family:var(--sans)}
.rrail a{display:block;color:var(--soft);text-decoration:none;border:0;padding:.2rem .3rem;
  border-radius:4px}
.rrail a b{color:var(--mute);font-weight:600;margin-right:.35rem;font-size:.66rem}
.rrail a:hover{background:var(--panel);color:var(--ink)}
.rrail a.on{background:var(--panel);color:var(--ink);box-shadow:inset 2px 0 0 var(--saffron)}
.rrail .grp{margin:.85rem 0 .25rem;font-size:.57rem;letter-spacing:.11em;
  text-transform:uppercase;color:var(--saffron);font-weight:700}
.rbody{min-width:0;background:var(--paper);padding:2.6rem clamp(1.1rem,3.4vw,3.2rem) 4rem;
  box-shadow:0 1px 20px rgba(0,0,0,.07)}
.rchap{margin-bottom:5rem;padding-bottom:2rem;border-bottom:1px solid var(--rule)}
.rhint{position:fixed;bottom:.8rem;left:50%;transform:translateX(-50%);z-index:40;
  font-family:var(--sans);font-size:.66rem;letter-spacing:.05em;color:var(--mute);
  background:rgba(251,250,247,.94);border:1px solid var(--rule);border-radius:99px;
  padding:.3rem .8rem}
.gridwrap{cursor:grab}
.gridwrap.dragging{cursor:grabbing;user-select:none}
@media (max-width:980px){
  .rwrap{grid-template-columns:1fr;padding-top:3rem}
  .rrail{position:static;max-height:none;border-right:0;border-bottom:1px solid var(--rule);
    padding-bottom:.8rem;margin-bottom:1rem;columns:2;column-gap:1.2rem}
  .rhint{display:none}
}
@media print{
  .rtop,.rrail,.rhint,#prog{display:none!important}
  body.reader{background:#fff}
  .rwrap{display:block;max-width:none;padding:0}
  .rbody{box-shadow:none;padding:0}
  .rchap{page-break-after:always;border:0}
  .gridwrap{overflow:visible!important}
  .gridwrap table.pillar{min-width:0!important;font-size:8pt}
}
"""

READER_JS = r"""
(function(){
  var wrap=document.querySelector('.rwrap');
  var prog=document.getElementById('prog');
  document.getElementById('zin').onclick=function(){zoom(1)};
  document.getElementById('zout').onclick=function(){zoom(-1)};
  document.getElementById('zfit').onclick=function(){wrap.classList.toggle('full')};
  function zoom(d){var r=document.documentElement;
    var fs=parseFloat(getComputedStyle(r).fontSize);
    r.style.fontSize=Math.min(26,Math.max(15,fs+d))+'px';}
  addEventListener('scroll',function(){
    var h=document.documentElement;
    var p=h.scrollTop/(h.scrollHeight-h.clientHeight||1);
    prog.style.width=(p*100)+'%';
  },{passive:true});
  document.querySelectorAll('.gridwrap').forEach(function(g){
    var down=false,sx=0,sl=0;
    g.addEventListener('pointerdown',function(e){
      if(e.target.closest('a'))return;
      down=true;sx=e.clientX;sl=g.scrollLeft;g.classList.add('dragging');
      try{g.setPointerCapture(e.pointerId)}catch(_){}
    });
    g.addEventListener('pointermove',function(e){
      if(!down)return;g.scrollLeft=sl-(e.clientX-sx);
    });
    ['pointerup','pointercancel','pointerleave'].forEach(function(t){
      g.addEventListener(t,function(){down=false;g.classList.remove('dragging')});
    });
    g.addEventListener('wheel',function(e){
      if(e.shiftKey||Math.abs(e.deltaX)>Math.abs(e.deltaY)){
        g.scrollLeft+=e.deltaY;e.preventDefault();
      }
    },{passive:false});
  });
  var links=[].slice.call(document.querySelectorAll('.rrail a'));
  function jump(dir){
    var y=scrollY+80,best=null;
    for(var i=0;i<links.length;i++){
      var el=document.getElementById(links[i].getAttribute('href').slice(1));
      if(!el)continue;
      var top=el.getBoundingClientRect().top+scrollY;
      if(dir>0&&top>y+4){best=top;break}
      if(dir<0&&top<y-4){best=top}
    }
    if(best!==null)scrollTo({top:best-70,behavior:'smooth'});
  }
  addEventListener('keydown',function(e){
    if(e.target.matches('input,textarea'))return;
    if(e.key==='ArrowRight'){jump(1);e.preventDefault()}
    if(e.key==='ArrowLeft'){jump(-1);e.preventDefault()}
  });
  if('IntersectionObserver' in window){
    var map={};links.forEach(function(a){map[a.getAttribute('href').slice(1)]=a});
    var io=new IntersectionObserver(function(es){
      es.forEach(function(en){
        if(en.isIntersecting&&map[en.target.id]){
          links.forEach(function(a){a.classList.remove('on')});
          map[en.target.id].classList.add('on');
        }
      });
    },{rootMargin:'-15% 0px -75% 0px'});
    Object.keys(map).forEach(function(id){
      var el=document.getElementById(id);if(el)io.observe(el);
    });
  }
})();
"""


def reader_page(bodies, css, title='The Constitution and How It Was Made'):
    """bodies: list of (slug, number, title, chapter html)."""
    rail, secs = [], []
    for slug, num, title_i, body in bodies:
        rail.append(f'<div class="grp">{num} · {html.escape(title_i)}</div>')
        for hid, attrs in re.findall(r'<h2 id="([^"]+)"([^>]*)>', body):
            short = re.search(r'data-nav="([^"]*)"', attrs)
            n = re.search(r'data-num="([^"]*)"', attrs)
            grp = re.search(r'data-group="([^"]*)"', attrs)
            if grp:
                rail.append(f'<div class="grp">{html.escape(grp.group(1))}</div>')
            label = html.escape(short.group(1) if short else hid)
            badge = f'<b>{n.group(1)}</b>' if n else ''
            rail.append(f'<a href="#{hid}">{badge}{label}</a>')
        secs.append(f'<section class="rchap" id="ch{num}">{body}</section>')
    toolbar = ('<div class="rtop"><span class="ttl">' + html.escape(title) + '</span>'
               '<button id="zout" title="smaller">A-</button>'
               '<button id="zin" title="larger">A+</button>'
               '<button id="zfit" title="full width">wide</button>'
               '<span>|</span>'
               '<button onclick="window.print()">print or save as PDF</button>'
               '<span>|</span><span>arrow keys move between sections</span></div>')
    body = (f'{toolbar}<div id="prog"></div>'
            f'<div class="rwrap"><nav class="rrail"><h2>Contents</h2>'
            f'{"".join(rail)}</nav><main class="rbody">{"".join(secs)}</main></div>'
            f'<div class="rhint">drag a wide table sideways, or hold shift and scroll</div>'
            f'<script>{READER_JS}</script>')
    return ('<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
            f'<title>{html.escape(title)} · the whole book</title>\n'
            f'<style>{css}{READER_CSS}</style>\n</head>\n<body class="reader">\n'
            f'{body}\n</body>\n</html>\n')
