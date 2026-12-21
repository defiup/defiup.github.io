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
