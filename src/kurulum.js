/* Kurulum bölümü: telefonda sayfanın adresini kopyalayan düğme, videonun üstünde oynat düğmesi */
(function(){
  document.querySelectorAll('.kur').forEach(function(k){
    var b=k.querySelector('.kur-k'),s=k.querySelector('.kur-s'),v=k.querySelector('video');
    var c=document.querySelector('link[rel=canonical]'),adres=c?c.href:location.href.split('#')[0];
    if(b){b.hidden=false;b.addEventListener('click',function(){
      function ok(){s.textContent=b.dataset.tamam}
      function yok(){s.textContent=b.dataset.elle+adres}
      function eski(){var t=document.createElement('textarea');t.value=adres;t.setAttribute('readonly','');t.style.cssText='position:fixed;top:0;left:0;opacity:0';document.body.appendChild(t);t.select();t.setSelectionRange(0,adres.length);var o=false;try{o=document.execCommand('copy')}catch(e){}t.remove();b.focus();o?ok():yok()}
      if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(adres).then(ok,eski);else eski();
    })}
    if(v){var o=document.createElement('button');o.type='button';o.className='kur-o';o.setAttribute('aria-label',v.dataset.oynat);v.parentNode.appendChild(o);v.controls=false;
      o.addEventListener('click',function(){v.controls=true;o.hidden=true;v.focus();var p=v.play();if(p&&p.catch)p.catch(function(){})});
      v.addEventListener('play',function(){v.controls=true;o.hidden=true});
      v.addEventListener('error',function(){v.controls=true;o.hidden=true},true)}
  });
})();
