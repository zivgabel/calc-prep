/* exam pages: choose an answer, "סיום ובדיקה", reset, print exam / answer key.
   State per exam in localStorage "math_exam_<id>" = {sel:{q1:0,…}, score, total}. */
(function(){
  const main=document.querySelector("main[data-exam]"); if(!main) return;
  const KEY="math_exam_"+main.dataset.exam;
  const qs=[...document.querySelectorAll(".xq[data-a]")];
  let st={sel:{},score:null,total:qs.length};
  try{ st=Object.assign(st, JSON.parse(localStorage.getItem(KEY)||"{}")); st.total=qs.length; }catch(e){}
  const save=()=>{ try{ localStorage.setItem(KEY, JSON.stringify(st)); }catch(e){} };
  const scoreEl=document.querySelector(".xscore");
  const progEl=document.querySelector(".xprog");
  const answered=()=>qs.filter(q=>st.sel[q.id]!=null).length;

  function paint(){
    qs.forEach(q=>{
      const sel=st.sel[q.id];
      q.querySelectorAll(".xo").forEach(b=>b.setAttribute("aria-pressed", String(sel!=null && b.dataset.i===String(sel))));
    });
    if(progEl) progEl.textContent=`סומנו ${answered()} מתוך ${qs.length} שאלות`;
  }
  function check(){
    document.body.classList.add("checked");
    let ok=0;
    qs.forEach(q=>{
      const a=q.dataset.a, sel=st.sel[q.id];
      q.querySelectorAll(".xo").forEach(b=>{
        b.classList.toggle("right", b.dataset.i===a);
        b.classList.toggle("wrong", sel!=null && b.dataset.i===String(sel) && b.dataset.i!==a);
      });
      q.querySelector(".verdict")?.remove();
      const v=document.createElement("p"); v.className="verdict";
      if(sel!=null && String(sel)===a){ ok++; v.classList.add("ok"); v.textContent="✓ נכון"; }
      else { v.classList.add("no"); v.textContent= sel==null ? "לא סומנה תשובה – כדאי לקרוא את הפתרון" : "✗ לא נכון – כדאי לקרוא את הפתרון"; q.querySelector("details.xsol").open=true; }
      q.querySelector(".xopts").after(v);
    });
    st.score=ok; st.total=qs.length; save();
    const miss=qs.length-answered();
    scoreEl.textContent=`ציון: ${ok} מתוך ${qs.length} (${Math.round(100*ok/qs.length)}%)`+(miss?` · ${miss} שאלות בלי תשובה`:"")+". בשאלות שטעיתם בהן הפתרון נפתח – יש בו גם הסבר למה כל תשובה שגויה שגויה.";
  }
  /* print with temporary body classes; clean up on "afterprint" (on phones window.print() returns before the
     print preview is built, so cleaning up right after the call would print the wrong layout) */
  function printWith(classes, cleanup){
    let done=false;
    const fin=()=>{ if(done) return; done=true; removeEventListener("afterprint",fin); document.body.classList.remove(...classes); cleanup(); };
    document.body.classList.add(...classes);
    addEventListener("afterprint",fin);
    window.print();
    if(!("onafterprint" in window)) fin();
  }
  qs.forEach(q=>q.querySelectorAll(".xo").forEach(b=>b.addEventListener("click",()=>{
    if(document.body.classList.contains("checked")) return;
    st.sel[q.id] = (String(st.sel[q.id])===b.dataset.i) ? null : Number(b.dataset.i);
    save(); paint();
  })));
  document.querySelectorAll("[data-act]").forEach(b=>b.addEventListener("click",()=>{
    const act=b.dataset.act;
    if(act==="check") check();
    if(act==="reset"){
      if(answered() && !confirm("למחוק את כל הסימונים ולהתחיל מחדש?")) return;
      st={sel:{},score:null,total:qs.length}; save(); document.body.classList.remove("checked");
      document.querySelectorAll(".verdict").forEach(v=>v.remove());
      document.querySelectorAll(".xo").forEach(x=>x.classList.remove("right","wrong"));
      document.querySelectorAll("details.xsol").forEach(d=>d.open=false); scoreEl.textContent=""; paint(); window.scrollTo({top:0});
    }
    if(act==="print-exam") printWith(["p-exam"], ()=>{});
    if(act==="print-key"){
      const closed=[...document.querySelectorAll("details.xsol")].filter(d=>!d.open);
      const wasChecked=document.body.classList.contains("checked");
      closed.forEach(d=>d.open=true);
      qs.forEach(q=>q.querySelector(`.xo[data-i="${q.dataset.a}"]`).classList.add("right"));
      printWith(["p-key","checked"], ()=>{
        if(!wasChecked){ document.body.classList.remove("checked"); qs.forEach(q=>q.querySelectorAll(".xo").forEach(x=>x.classList.remove("right"))); }
        else document.body.classList.add("checked");
        closed.forEach(d=>d.open=false);
      });
    }
  }));
  paint();
  if(st.score!=null) check();
})();
