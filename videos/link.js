(function(){
  var ID='art-videos-card';
  var st=document.createElement('style');
  st.textContent='#'+ID+'{display:block;margin-top:14px;max-width:100%}#'+ID+' .vc-row{display:flex;align-items:center;gap:10px;margin-bottom:4px}#'+ID+' .vc-play{display:inline-flex;align-items:center;justify-content:center;width:28px;height:28px;border-radius:50%;border:1px solid var(--border,#333);font-size:11px}#'+ID+' .vc-meta{font-size:.82rem;color:var(--muted,#9a9a9a)}';
  document.head.appendChild(st);
  var el=document.createElement('a');
  el.id=ID;el.href='/videos/';el.className='audience-card';
  el.innerHTML='<div class="vc-row"><span class="vc-play" aria-hidden="true">&#9654;</span><div class="collection-meta">مكتبة الفيديوهات</div></div><h3>فيديوهات Artelligence</h3><p class="vc-meta">٢١ موضوع · ٤١ فيديو</p>';
  function ensure(){
    var fb=document.querySelector('.hero .filter-bar');
    if(!fb){ if(el.isConnected) el.remove(); return; }
    if(fb.nextElementSibling!==el) fb.after(el);
  }
  ensure();
  new MutationObserver(ensure).observe(document.body,{childList:true,subtree:true});
})();
