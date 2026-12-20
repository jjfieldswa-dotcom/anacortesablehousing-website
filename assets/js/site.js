(function(){
  // Mobile menu
  var t=document.querySelector('.menu-toggle'),n=document.getElementById('site-nav');
  if(t&&n){t.addEventListener('click',function(){var o=n.classList.toggle('open');t.setAttribute('aria-expanded',o)});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&n.classList.contains('open')){n.classList.remove('open');t.setAttribute('aria-expanded','false');t.focus()}})}
  // Click-to-load videos (keeps pages light, no third-party load until play)
  document.querySelectorAll('.video button[data-embed]').forEach(function(b){
    b.addEventListener('click',function(){
      var f=document.createElement('iframe');
      f.src=b.dataset.embed;f.title=b.dataset.title||'Video';f.allow='autoplay; fullscreen; picture-in-picture';f.allowFullscreen=true;f.loading='lazy';
      b.replaceWith(f);
    });
  });
  // On-site video modal: links with data-modal-embed open the publisher's embed player in a dialog.
  // Without JS (or if the embed is blocked) the link still goes to the source page.
  var dlg=null,opener=null;
  function buildDialog(){
    dlg=document.createElement('dialog');dlg.className='vmodal';dlg.setAttribute('aria-label','Video player');
    dlg.innerHTML='<div class="vmodal-bar"><strong class="vmodal-title"></strong><button type="button" class="vmodal-close" aria-label="Close video">&times;</button></div><div class="vmodal-stage"></div><p class="vmodal-foot">Video not loading? <a class="vmodal-src" target="_blank" rel="noopener">Watch it on the source site &rarr;</a></p>';
    document.body.appendChild(dlg);
    dlg.querySelector('.vmodal-close').addEventListener('click',function(){dlg.close()});
    dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()});
    dlg.addEventListener('close',function(){dlg.querySelector('.vmodal-stage').innerHTML='';document.documentElement.classList.remove('modal-open');if(opener)opener.focus()});
  }
  document.querySelectorAll('a[data-modal-embed]').forEach(function(a){
    a.addEventListener('click',function(e){
      if(e.metaKey||e.ctrlKey||e.shiftKey||e.button!==0)return;
      if(typeof HTMLDialogElement==='undefined')return;
      e.preventDefault();opener=a;if(!dlg)buildDialog();
      var title=a.dataset.title||'Video';
      dlg.querySelector('.vmodal-title').textContent=title;
      dlg.querySelector('.vmodal-src').href=a.dataset.source||a.href;
      var f=document.createElement('iframe');
      f.src=a.dataset.modalEmbed;f.title=title;f.allow='autoplay; fullscreen; picture-in-picture';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';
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
