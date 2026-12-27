(function(){
  var b=document.querySelector('.burger');
  if(b){b.addEventListener('click',function(){document.querySelector('nav.main').classList.toggle('open')});}
  var t=document.getElementById('tick');
  if(!t)return;
  function f(n,d){return n.toLocaleString('en-US',{maximumFractionDigits:d,minimumFractionDigits:d})}
  function ch(c){if(c==null)return'';var cls=c>=0?'up':'dn';return '<span class="'+cls+'">'+(c>=0?'+':'')+c.toFixed(2)+'%</span>'}
  fetch('https://api.coingecko.com/api/v3/simple/price?ids=ethereum,bitcoin&vs_currencies=usd&include_24hr_change=true')
    .then(function(r){return r.json()})
    .then(function(d){
      var e=d.ethereum,bt=d.bitcoin;if(!e||!bt)return;
      t.innerHTML='<span><b>ETH</b>$'+f(e.usd,2)+' '+ch(e.usd_24h_change)+'</span>'+
        '<span><b>BTC</b>$'+f(bt.usd,0)+' '+ch(bt.usd_24h_change)+'</span>'+
        '<span><b>ETH/BTC</b>'+f(e.usd/bt.usd,5)+'</span>'+
        '<span class="src">Live prices: CoinGecko, 24h change</span>';
    }).catch(function(){});
})();

/* A page kept by the browser may be older than the site. Compare builds once, refresh the copy and reload (added 2026-12-27). */
(function () {
  var b = document.documentElement.getAttribute('data-build'), js = document.querySelector('script[src*="assets/site.js"]');
  if (!b || !js) return;
  var root = js.getAttribute('src').split('assets/site.js')[0];
  fetch(root + 'version.txt?t=' + Date.now(), { cache: 'no-store' }).then(function (r) { return r.ok ? r.text() : ''; }).then(function (v) {
    v = v.trim();
    if (!v || v === b) return;
    var k = 'defiup-build';
    try { if (sessionStorage.getItem(k) === v + location.pathname) return; sessionStorage.setItem(k, v + location.pathname); } catch (e) { return; }
    return fetch(location.pathname, { cache: 'reload' }).then(function () { location.reload(); });
  }).catch(function () {});
})();
