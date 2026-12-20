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
  // Gentle reveal on scroll
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    els.forEach(function(e){io.observe(e)});
  } else {els.forEach(function(e){e.classList.add('in')})}
})();
