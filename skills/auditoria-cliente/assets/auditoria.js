// Índice que acompanha a leitura e valor ao passar o mouse, tocar ou navegar pelo teclado nas barras.
(function(){
  var links=[].slice.call(document.querySelectorAll('.indice a')),faixa=document.querySelector('.indice .w');
  function marcar(){
    var atual=links[0];
    links.forEach(function(a){var s=document.getElementById(a.hash.slice(1));if(s&&s.getBoundingClientRect().top<140)atual=a});
    links.forEach(function(a){
      if(a===atual){if(!a.hasAttribute('aria-current')){a.setAttribute('aria-current','true');faixa.scrollLeft=a.offsetLeft-faixa.clientWidth/2+a.offsetWidth/2}}
      else a.removeAttribute('aria-current')});
  }
  addEventListener('scroll',marcar,{passive:true});marcar();
  var dica=document.getElementById('dica');
  function mostrar(el,x,y){
    dica.textContent=el.getAttribute('data-dica');dica.hidden=false;
    dica.style.left=Math.max(8,Math.min(x+14,innerWidth-dica.offsetWidth-8))+'px';
    dica.style.top=(y+20+dica.offsetHeight>innerHeight?y-dica.offsetHeight-12:y+20)+'px';
  }
  function sumir(){dica.hidden=true}
  document.querySelectorAll('[data-dica]').forEach(function(el){
    el.addEventListener('pointermove',function(ev){mostrar(el,ev.clientX,ev.clientY)});
    el.addEventListener('pointerleave',sumir);el.addEventListener('blur',sumir);
    el.addEventListener('focus',function(){var r=el.getBoundingClientRect();mostrar(el,r.left+40,r.bottom-16)});
  });
})();
