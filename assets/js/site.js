(function(){
  // Mobile menu
  var t=document.querySelector('.menu-toggle'),n=document.getElementById('site-nav');
  if(t&&n){t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');t.setAttribute('aria-expanded','false');t.focus()}})}
  // On-site video modal: poster buttons open the video player in a dialog.
  var dlg=null,opener=null;
  function buildDialog(){
    dlg=document.createElement('dialog');dlg.className='vmodal';dlg.setAttribute('aria-label','Video player');
    dlg.innerHTML='<div class="vmodal-bar"><strong class="vmodal-title"></strong><button type="button" class="vmodal-close" aria-label="Close video">&times;</button></div><div class="vmodal-stage"></div><p class="vmodal-foot">Video not loading? <a class="vmodal-src" target="_blank" rel="noopener">Watch it on the source site &rarr;</a></p>';
    document.body.appendChild(dlg);
    dlg.querySelector('.vmodal-close').addEventListener('click',function(){dlg.close()});
    dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()});
    dlg.addEventListener('close',function(){dlg.querySelector('.vmodal-stage').innerHTML='';document.documentElement.classList.remove('modal-open');if(opener)opener.focus()});
  }
  document.querySelectorAll('a[data-modal-embed],.video button[data-embed]').forEach(function(a){
    a.addEventListener('click',function(e){
      if(a.tagName==='A'&&(e.metaKey||e.ctrlKey||e.shiftKey||e.button!==0))return;
      if(typeof HTMLDialogElement==='undefined'){if(a.tagName==='BUTTON'){var u=a.dataset.embed.replace('embed/','v/').split('?')[0];window.open(u,'_blank','noopener')}return}
      e.preventDefault();opener=a;if(!dlg)buildDialog();
      var title=a.dataset.title||'Video';
      dlg.querySelector('.vmodal-title').textContent=title;
      var src=a.dataset.source||(a.tagName==='A'?a.href:'');var sl=dlg.querySelector('.vmodal-foot');sl.hidden=!src;if(src)dlg.querySelector('.vmodal-src').href=src;
      var f=document.createElement('iframe');
      f.src=a.dataset.modalEmbed||a.dataset.embed;f.title=title;f.allow='autoplay; fullscreen; picture-in-picture';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';
      var st=dlg.querySelector('.vmodal-stage');st.innerHTML='';st.appendChild(f);
      document.documentElement.classList.add('modal-open');dlg.showModal();
    });
  });
  // Gentle reveal on scroll
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    els.forEach(function(e){io.observe(e)});
  } else {els.forEach(function(e){e.classList.add('in')})}
})();
