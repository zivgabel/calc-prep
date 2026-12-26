/* Calculus 1 midterm site – shared script.
   Load at the end of <body> (or with defer) AFTER the KaTeX scripts:
   <script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/katex.min.js"></script>
   <script defer src="https://cdnjs.cloudflare.com/ajax/libs/KaTeX/0.16.9/contrib/auto-render.min.js"></script>
   <script defer src="site.js"></script> */

/* 1. theme: remember the choice; the button has id="themeBtn" */
(function(){
  const r=document.documentElement;
  try{ const t=localStorage.getItem("math_theme"); if(t) r.dataset.theme=t; }catch(e){}
  function wire(){
    const b=document.getElementById("themeBtn"); if(!b) return;
    b.addEventListener("click",()=>{
      const dark = r.dataset.theme ? r.dataset.theme==="dark" : matchMedia("(prefers-color-scheme: dark)").matches;
      r.dataset.theme = dark ? "light" : "dark";
      try{ localStorage.setItem("math_theme", r.dataset.theme); }catch(e){}
    });
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",wire); else wire();
})();

/* 2. KaTeX: render every \( … \) and \[ … \] in the page once (also inside closed <details>) */
window.renderMath=function(root){
  if(typeof renderMathInElement!=="function") return false;
  renderMathInElement(root||document.body,{
    delimiters:[{left:"\\[",right:"\\]",display:true},{left:"\\(",right:"\\)",display:false}],
    ignoredTags:["script","noscript","style","textarea","pre","code","option","svg"],
    throwOnError:false, strict:"ignore"
  });
  return true;
};
(function(){
  function go(){
    if(window.renderMath()) return;
    /* KaTeX not loaded yet (slow network): try again when everything has loaded */
    window.addEventListener("load",()=>window.renderMath(),{once:true});
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",go); else go();
})();

/* 3. formula cards (.fcard): click / Enter opens an enlarged copy in a dialog */
(function(){
  function wire(){
    const cards=document.querySelectorAll(".fcard"); if(!cards.length) return;
    const dlg=document.createElement("dialog"); dlg.className="fzoom"; document.body.appendChild(dlg);
    cards.forEach(c=>{
      if(!c.querySelector(".zoom")){const z=document.createElement("span");z.className="zoom";z.textContent="⤢ הגדלה";c.appendChild(z);}
      c.tabIndex=0; c.setAttribute("role","button"); c.setAttribute("aria-label","הגדלת הנוסחה: "+((c.querySelector(".fname")||{}).textContent||""));
      const open=()=>{const part=c.closest("[data-part]"); dlg.innerHTML=""; if(part) dlg.dataset.part=part.dataset.part; else delete dlg.dataset.part;
        const b=document.createElement("button");b.className="close";b.type="button";b.textContent="סגירה ✕";b.onclick=()=>dlg.close();
        const k=c.cloneNode(true); k.querySelector(".zoom")?.remove(); k.removeAttribute("tabindex"); k.removeAttribute("role"); k.removeAttribute("aria-label");
        dlg.append(b,k); dlg.showModal();};
      c.addEventListener("click",open); c.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();open();}});
    });
    dlg.addEventListener("click",e=>{if(e.target===dlg) dlg.close();});
  }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",wire); else wire();
})();

/* 4. printing: open all answers, close them again afterwards */
(function(){
  let opened=[];
  addEventListener("beforeprint",()=>{opened=[...document.querySelectorAll("details:not([open])")];opened.forEach(d=>d.open=true);});
  addEventListener("afterprint",()=>{opened.forEach(d=>d.open=false);opened=[];});
})();

/* practice questions inside the guide chapters: pick an option → right / wrong; wrong ones can be retried */
document.addEventListener("click",e=>{
  const b=e.target.closest(".pq .xo"); if(!b) return;
  const q=b.closest(".pq"); if(q.classList.contains("solved")) return;
  const fb=q.querySelector(".pq-fb");
  if(+b.dataset.i===+q.dataset.a){
    b.classList.add("right"); q.classList.add("solved");
    fb.className="pq-fb ok"; fb.textContent="נכון! ✓ כדאי לקרוא את הפתרון גם כשצודקים.";
  }else{
    b.classList.add("wrong");
    fb.className="pq-fb bad"; fb.textContent="לא נכון – נסו שוב, או פתחו את הפתרון שלב אחרי שלב.";
  }
});

/* arrows at the ends of the top bar when it is wider than the screen */
(function(){
  const bar=document.querySelector(".topbar"), box=bar&&bar.querySelector(".in");
  if(!box) return;
  const mk=(side,label,path)=>{ const b=document.createElement("button"); b.type="button"; b.className="navarr"; b.hidden=true; b.setAttribute("aria-label",label); b.title=label;
    b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+path+'"/></svg>';
    b.onclick=()=>box.scrollBy({left:side*box.clientWidth*.7,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"}); return b; };
  const R=mk(1,"הפריטים הקודמים בתפריט","M9 5l7 7-7 7"), L=mk(-1,"עוד פריטים בתפריט","M15 5l-7 7 7 7");
  box.before(R); box.after(L);
  const ends=()=>{ const x=Math.abs(box.scrollLeft), max=box.scrollWidth-box.clientWidth; R.disabled=x<3; L.disabled=x>max-3; };
  const fit=()=>{ const x=box.scrollLeft; R.hidden=L.hidden=true; const over=box.scrollWidth>box.clientWidth+2; R.hidden=L.hidden=!over; bar.classList.toggle("arrows",over); box.scrollLeft=x; ends(); };
  box.addEventListener("scroll",ends,{passive:true}); addEventListener("resize",fit); addEventListener("load",fit); document.fonts?.ready.then(fit); fit();
})();
