(function(){
  if(document.getElementById('art-videos-link'))return;
  var s=document.createElement('style');
  s.textContent='#art-videos-link{position:fixed;z-index:50;inset-inline-start:14px;bottom:84px;display:inline-flex;align-items:center;gap:8px;padding:10px 16px;border-radius:999px;background:#F2F2F2;color:#0B0B0B;font:600 14px "IBM Plex Sans Arabic",Inter,system-ui,sans-serif;text-decoration:none;box-shadow:0 4px 18px rgba(0,0,0,.45)}#art-videos-link:hover{background:#fff}@media(min-width:900px){#art-videos-link{bottom:20px}}';
  document.head.appendChild(s);
  var a=document.createElement('a');
  a.id='art-videos-link';a.href='/videos/';a.setAttribute('aria-label','مكتبة فيديوهات Artelligence');
  a.innerHTML='<span aria-hidden="true">&#9654;</span><span>مكتبة الفيديوهات</span>';
  document.body.appendChild(a);
})();
