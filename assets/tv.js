// TV mode: arrow keys or a remote move focus between items; Enter activates.
(function () {
  var sel = 'a, button, [tabindex="0"]';
  function items() {
    return Array.prototype.filter.call(document.querySelectorAll(sel), function (el) {
      var r = el.getBoundingClientRect();
      return r.width > 0 && r.height > 0;
    });
  }
  function move(dir) {
    var list = items();
    if (!list.length) return;
    var i = list.indexOf(document.activeElement);
    if (i === -1) { list[0].focus(); return; }
    var cur = list[i].getBoundingClientRect();
    var cx = cur.left + cur.width / 2, cy = cur.top + cur.height / 2;
    var best = null, bestScore = Infinity;
    for (var j = 0; j < list.length; j++) {
      if (j === i) continue;
      var r = list[j].getBoundingClientRect();
      var x = r.left + r.width / 2, y = r.top + r.height / 2;
      var dx = x - cx, dy = y - cy;
      var forward = (dir === 'right' && dx > 8) || (dir === 'left' && dx < -8) ||
                    (dir === 'down' && dy > 8) || (dir === 'up' && dy < -8);
      if (!forward) continue;
      var score = (dir === 'left' || dir === 'right') ? Math.abs(dx) + Math.abs(dy) * 3
                                                      : Math.abs(dy) + Math.abs(dx) * 3;
      if (score < bestScore) { bestScore = score; best = list[j]; }
    }
    if (best) { best.focus(); best.scrollIntoView({ block: 'center', inline: 'center' }); }
  }
  document.addEventListener('keydown', function (e) {
    var k = e.key;
    if (k === 'ArrowRight') { move('right'); e.preventDefault(); }
    else if (k === 'ArrowLeft') { move('left'); e.preventDefault(); }
    else if (k === 'ArrowDown') { move('down'); e.preventDefault(); }
    else if (k === 'ArrowUp') { move('up'); e.preventDefault(); }
    else if (k === 'Home') { var l = items(); if (l.length) { l[0].focus(); e.preventDefault(); } }
  });
})();
