
(function(){
  var f=document.getElementById('sp-form'); if(!f) return;
  var ids=['total','free','photos','video','apps','chat','music','games','system','target'];
  function num(id){var v=parseFloat(document.getElementById('sp-'+id).value);return isFinite(v)&&v>=0?v:0;}
  function gb(v){return (Math.round(v*10)/10).toFixed(1)+' GB';}
  function setTargetDefault(){
    var t=num('total'); var el=document.getElementById('sp-target');
    if(!el.dataset.touched){ el.value=(Math.round(t*0.1*10)/10); }
  }
  function calc(){
    setTargetDefault();
    var total=num('total'), free=num('free'), target=num('target');
    var cats=[['Photos',num('photos'),1],['Video',num('video'),1],['Apps',num('apps'),0],
              ['Chat and downloads',num('chat'),1],['Music and audio',num('music'),1],
              ['Games',num('games'),0],['System and other',num('system'),0]];
    var listed=cats.reduce(function(s,c){return s+c[1];},0);
    var used=Math.max(0,total-free);
    var rest=Math.max(0,used-listed);
    var out=document.getElementById('sp-out');
    if(!total){out.innerHTML='<p class="hint">Put in the total storage first.</p>';return;}
    var pct=total?Math.round(used/total*100):0;
    var need=Math.max(0,target-free);
    var h=[];
    h.push('<div class="big">'+gb(used)+' used of '+gb(total)+' &middot; '+gb(free)+' free ('+pct+'% full)</div>');
    h.push('<div class="bar"><span style="width:'+Math.min(100,pct)+'%"></span></div>');
    if(rest>0.05){h.push('<p class="hint">Unlisted categories take '+gb(rest)+' of the used space. Add them to one of the lines above if you know where they belong.</p>');}
    if(need<=0.05){
      h.push('<p class="big ok">You are above your target: '+gb(free)+' free, target '+gb(target)+'.</p>');
      h.push('<p class="hint">Nothing has to go today. Recheck when free space drops under '+gb(target)+'.</p>');
    } else {
      h.push('<p class="big warn">To reach '+gb(target)+' free you have to free '+gb(need)+'.</p>');
      var mov=cats.filter(function(c){return c[2];}).sort(function(a,b){return b[1]-a[1];});
      var acc=0, li=[];
      for(var i=0;i<mov.length;i++){
        if(acc>=need) break;
        var take=Math.min(mov[i][1], need-acc);
        acc+=take;
        li.push('<li><strong>'+mov[i][0]+'</strong> ('+gb(mov[i][1])+'): free '+gb(take)+(take<mov[i][1]?' of it':'')+'</li>');
      }
      h.push('<p>Largest reclaimable first:</p><ol>'+li.join('')+'</ol>');
      var moveable=cats.filter(function(c){return c[2];}).reduce(function(s,c){return s+c[1];},0);
      if(moveable+0.05>=need){
        h.push('<p class="hint">Moveable files (photos, video, music, chat) add up to '+gb(moveable)+', so moving files is enough and nothing has to be deleted.</p>');
      } else {
        h.push('<p class="hint">Moveable files add up to only '+gb(moveable)+'. Moving alone does not reach the target: you also have to uninstall or clear apps and games.</p>');
      }
      h.push('<p class="hint">The split above is arithmetic on your own numbers: it does not assume how much of a category can be cleared, only that you clear whole categories, largest first.</p>');
    }
    out.innerHTML=h.join('');
  }
  f.addEventListener('input',calc);
  f.addEventListener('change',calc);
  var t=document.getElementById('sp-target');
  t.addEventListener('input',function(){t.dataset.touched='1';});
  document.getElementById('sp-reset').addEventListener('click',function(){
    f.reset(); t.dataset.touched=''; calc();
  });
  calc();
})();
