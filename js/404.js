/* Staré adresy z Webnode, které nemají vlastní přesměrování (stránky jednotlivých fotek a článků). */
(function () {
  'use strict';
  var p = location.pathname;
  if (p.indexOf('/album/') === 0) location.replace('/#realizace');
  else if (p.indexOf('/news/') === 0) location.replace('/#clanky');
})();
