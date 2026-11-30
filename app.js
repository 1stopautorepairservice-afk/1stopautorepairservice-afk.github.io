(function(){
"use strict";
var API=/\.up\.railway\.app$/.test(location.hostname)?"":"https://backend-production-2e7f099d.up.railway.app";
var BASESCAN="https://basescan.org";
var PLATFORM_SELLER="0xbc7e333b822d212510a9d759f3a55da4e7149ef9"; // Auto Pros 1 LLC platform wallet
var TEST_IDS={"1":true}; // listing #1 is the platform's $1 test item
// Static fallback snapshot (Nov 30, 2026), used only if the live API can't be reached.
function snapItem(id,name,desc,cents,listed,rem,coll){return{listingId:id,seller:PLATFORM_SELLER,collection:"0xba3dd711c797bf0e25e2e2388ce5ed1d2671a85b",tokenId:id,quantityListed:listed,remaining:rem,fiatPricePerUnitCents:cents,status:"active",createdBlock:"64384531",uri:"data:application/json,"+JSON.stringify({name:name,description:desc,attributes:coll?[{trait_type:"Collection",value:coll},{trait_type:"Edition size",value:Number(listed)}]:[]})}}
var SNAPSHOT={items:[
 snapItem("4","ATF Genesis Asset","Commemorative digital collectible from the ATF launch on Base. Collectible only: no investment value, no profit rights.","1500","10","10","ATF Genesis"),
 snapItem("3","ATF Agent Toolkit","Digital collectible celebrating the AI agents that create and trade on ATF. Collectible only: no investment value, no profit rights.","1000","10","10","ATF Genesis"),
 snapItem("2","ATF Founder Pass","Digital collectible marking the first supporters of the ATF marketplace. Collectible only: no investment value, no profit rights.","500","10","10","ATF Genesis"),
 snapItem("1","ATF Store Test Item","Platform-owned test asset for the first live card sale. No investment value.","100","3","2","")]};

var m=document.querySelector(".menu");if(m)m.addEventListener("click",function(){document.querySelector("nav.links").classList.toggle("open")});

function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})}
function short(a){a=String(a||"");return a.length>12?a.slice(0,6)+"…"+a.slice(-4):a}
function usd(c){var n=Number(c)/100;return "$"+(n%1?n.toFixed(2):n.toFixed(0))}
function isAddr(v){return /^0x[0-9a-fA-F]{40}$/.test(v)}
function meta(uri){var d={};try{if(uri&&uri.indexOf("data:application/json")===0){var b=uri.slice(uri.indexOf(",")+1);try{b=decodeURIComponent(b)}catch(e){}d=JSON.parse(b)||{}}}catch(e){}return d}
function attr(md,k){var a=(md.attributes||[]).filter(function(x){return x&&x.trait_type===k})[0];return a?a.value:undefined}
function enrich(it){
  var md=meta(it.uri),test=!!TEST_IDS[it.listingId];
  it._name=md.name||("ATF digital asset #"+it.tokenId);
  it._desc=md.description||"Digital asset on Base.";
  it._cat=test?"Test listing":(attr(md,"Collection")||"Other");
  it._edition=attr(md,"Edition size")||it.quantityListed||"";
  it._test=test;it._cents=Number(it.fiatPricePerUnitCents||0);
  it._verified=String(it.seller||"").toLowerCase()===PLATFORM_SELLER;
  return it;
}
var cache=null;
function getListings(){
  if(cache)return cache;
  cache=fetch(API+"/api/listings?status=all&pageSize=100",{credentials:"omit"}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){return{items:(d.items||[]).map(enrich),live:true}})
   .catch(function(){return{items:SNAPSHOT.items.map(enrich),live:false}});
  return cache;
}
function thumb(it){return '<div class="thumb'+(it._test?' test':'')+'"><span>'+esc(it._cat)+'</span><strong>Token #'+esc(it.tokenId)+'</strong></div>'}

function card(it){
  var href="/assets/"+encodeURIComponent(it.listingId)+"/";
  return '<a class="card listing" href="'+href+'" id="listing-'+esc(it.listingId)+'">'+thumb(it)+
   '<h3>'+esc(it._name)+(it._test?' <span class="tag">Test</span>':'')+'</h3><p class="clamp">'+esc(it._desc)+'</p>'+
   '<div class="meta"><span class="price">'+(it._cents>0?usd(it._cents):"Crypto only")+'</span><span>'+esc(it.remaining)+' of '+esc(it._edition)+' left</span></div>'+
   (it._verified?'<div class="small verified">&#10003; Verified seller: Auto Pros 1 LLC</div>':'')+
   '<span class="btn ghost" style="width:100%;margin-top:12px">View &amp; buy</span></a>';
}

function stats(items){
  var el=document.getElementById("live-stats");if(!el)return;
  var active=items.filter(function(i){return i.status==="active"&&!i._test}).length;
  var sold=items.reduce(function(s,i){return s+Math.max(0,Number(i.quantityListed||0)-Number(i.remaining||0))},0);
  el.innerHTML='<div class="stat"><small>Listings live</small><strong>'+active+'</strong></div><div class="stat"><small>Tokens sold to date</small><strong>'+sold+'</strong></div><div class="stat"><small>Platform fee</small><strong>2.5%</strong></div><div class="stat"><small>Hours</small><strong>Open 24/7</strong></div>';
}

function marketplace(){
  var box=document.getElementById("listings");if(!box)return;
  var q=document.getElementById("f-q"),cat=document.getElementById("f-cat"),price=document.getElementById("f-price"),sort=document.getElementById("f-sort"),stock=document.getElementById("f-stock"),showTest=document.getElementById("f-test"),note=document.getElementById("listings-note"),count=document.getElementById("f-count");
  getListings().then(function(res){
    var all=res.items;stats(all);
    if(note)note.textContent=res.live?"Live from the marketplace index on Base.":"Showing a saved snapshot; live data is temporarily unavailable.";
    var cats={};all.forEach(function(i){if(!i._test)cats[i._cat]=1});
    cat.innerHTML='<option value="">All categories</option>'+Object.keys(cats).sort().map(function(c){return '<option>'+esc(c)+'</option>'}).join("");
    function draw(){
      var t=(q.value||"").trim().toLowerCase(),c=cat.value,p=price.value;
      var list=all.filter(function(i){
        if(i.status!=="active")return false;
        if(i._test&&!showTest.checked)return false;
        if(c&&i._cat!==c&&!i._test)return false;
        if(stock.checked&&Number(i.remaining)<1)return false;
        if(t&&(i._name+" "+i._desc+" "+i._cat+" #"+i.tokenId).toLowerCase().indexOf(t)<0)return false;
        if(p==="u5"&&!(i._cents<500))return false;if(p==="5-10"&&!(i._cents>=500&&i._cents<=1000))return false;if(p==="o10"&&!(i._cents>1000))return false;
        return true});
      var s=sort.value;list.sort(function(a,b){if(a._test!==b._test)return a._test?1:-1;if(s==="asc")return a._cents-b._cents;if(s==="desc")return b._cents-a._cents;if(s==="new")return Number(b.listingId)-Number(a.listingId);return Number(a.listingId)-Number(b.listingId)});
      count.textContent=list.length+" listing"+(list.length===1?"":"s");
      box.innerHTML=list.length?list.map(card).join(""):'<div class="card"><p>No listings match those filters.</p></div>';
    }
    [q,cat,price,sort,stock,showTest].forEach(function(e){e.addEventListener(e.tagName==="INPUT"&&e.type==="search"?"input":"change",draw)});
    draw();
  });
}

function buyForm(it){
  if(!(it._cents>0))return '<p class="muted">This listing accepts on-chain payment only.</p>';
  if(it.status!=="active"||Number(it.remaining)<1)return '<div class="notice">This listing is sold out.</div>';
  var id=esc(it.listingId);
  return '<form class="buy" data-id="'+id+'" data-max="'+esc(it.remaining)+'" novalidate>'+
   '<label for="w">Your Base wallet address (receives the token)</label><input type="text" id="w" name="wallet" placeholder="0x…" autocomplete="off" spellcheck="false" required>'+
   '<label for="qn">Quantity</label><input type="number" id="qn" name="qty" min="1" max="'+esc(it.remaining)+'" value="1">'+
   '<div class="check"><input type="checkbox" id="age" name="age"><label for="age">You must be 18 or older. I confirm I am 18+.</label></div>'+
   '<div class="check"><input type="checkbox" id="risk" name="risk"><label for="risk">I have read the <a href="/risk/">Risk Disclosure</a>, <a href="/terms/">Terms</a> and <a href="/refunds/">Refund Policy</a>.</label></div>'+
   '<button class="btn primary" type="submit" style="width:100%;margin-top:8px">Buy with card · '+usd(it._cents)+'</button><div class="err" role="alert"></div>'+
   '<p class="small muted" style="margin-top:6px">You must be 18 or older. Buyers must pass an identity check before a sale settles. Payments processed by Stripe; ATF never sees your card number.</p></form>';
}
function bindBuy(root,it){
  var f=root.querySelector("form.buy");if(!f)return;
  f.addEventListener("submit",function(e){
    e.preventDefault();
    var err=f.querySelector(".err"),btn=f.querySelector("button"),label=btn.textContent;err.textContent="";
    var w=f.wallet.value.trim(),q=parseInt(f.qty.value,10),max=parseInt(f.dataset.max,10);
    if(!isAddr(w)){err.textContent="Enter a valid 0x wallet address (42 characters).";return}
    if(!(q>=1)||q>max){err.textContent="Choose a quantity between 1 and "+max+".";return}
    if(!f.age.checked){err.textContent="You must be 18 or older to buy.";return}
    if(!f.risk.checked){err.textContent="Please confirm you have read the Risk Disclosure, Terms and Refund Policy.";return}
    btn.disabled=true;btn.textContent="Opening secure checkout…";
    fetch(API+"/api/checkout",{method:"POST",credentials:"include",headers:{"content-type":"application/json"},body:JSON.stringify({listingId:f.dataset.id,quantity:q,buyerWallet:w})})
    .then(function(r){return r.json().catch(function(){return{}}).then(function(j){return{ok:r.ok,status:r.status,j:j}})})
    .then(function(x){
      if(x.ok&&x.j.url&&/^https:\/\/checkout\.stripe\.com\//.test(x.j.url)){location.href=x.j.url;return}
      var msg=x.j&&x.j.error?(Array.isArray(x.j.error)?x.j.error.join(", "):x.j.error):"Checkout could not be started.";
      if(x.status===403)msg="This wallet hasn't passed the identity check yet, so it can't buy. Contact support to complete verification.";
      if(x.status===429)msg="Too many attempts. Please wait a minute and try again.";
      err.textContent=msg;btn.disabled=false;btn.textContent=label;
    }).catch(function(){err.textContent="Couldn't reach the checkout service. Please try again shortly.";btn.disabled=false;btn.textContent=label});
  });
}

function detail(id,el,cancelled){
  getListings().then(function(res){
    var it=res.items.filter(function(i){return i.listingId===id})[0];
    if(!it){el.innerHTML='<h1>Listing not found</h1><p>That listing doesn\'t exist. <a href="/#marketplace">Browse the marketplace</a>.</p>';return}
    document.title=it._name+" · ATF Marketplace";
    var tokenUrl=BASESCAN+"/token/"+it.collection+"?a="+encodeURIComponent(it.tokenId);
    el.innerHTML=(cancelled?'<div class="notice" style="margin-bottom:20px"><strong>Checkout cancelled.</strong> No payment was taken. You can try again below whenever you\'re ready.</div>':'')+
     '<p class="small"><a href="/#marketplace">&larr; Marketplace</a></p><div class="detail"><div>'+thumb(it)+
     '<div class="card" style="margin-top:18px"><table><tbody>'+
     '<tr><th>Token</th><td><a href="'+tokenUrl+'" target="_blank" rel="noopener">#'+esc(it.tokenId)+' on Basescan</a></td></tr>'+
     '<tr><th>Contract</th><td><a class="mono" href="'+BASESCAN+'/address/'+esc(it.collection)+'" target="_blank" rel="noopener">'+esc(short(it.collection))+'</a> (ATFAssets, ERC-1155)</td></tr>'+
     '<tr><th>Edition size</th><td>'+esc(it._edition)+'</td></tr><tr><th>Remaining</th><td>'+esc(it.remaining)+'</td></tr>'+
     '<tr><th>Category</th><td>'+esc(it._cat)+'</td></tr><tr><th>Listing</th><td>#'+esc(it.listingId)+(it.createdBlock?' · listed at block '+Number(it.createdBlock).toLocaleString("en-US"):'')+'</td></tr>'+
     '<tr><th>Seller</th><td>'+(it._verified?'<span class="verified">&#10003; Verified seller: Auto Pros 1 LLC</span><br><span class="small muted">The platform\'s own account; payouts go to its Stripe-verified account.</span><br>':'')+'<a class="mono" href="'+BASESCAN+'/address/'+esc(it.seller)+'" target="_blank" rel="noopener">'+esc(short(it.seller))+'</a></td></tr>'+
     '</tbody></table></div></div><div>'+
     '<h1 style="margin-top:0">'+esc(it._name)+(it._test?' <span class="tag">Test listing</span>':'')+'</h1><p class="lead2">'+esc(it._desc)+'</p>'+
     '<div class="price big">'+(it._cents>0?usd(it._cents):"Crypto only")+'<span class="small muted"> per token</span></div>'+
     '<ul class="ticks"><li>Pay by card through Stripe</li><li>Delivered to your wallet on Base, with the transaction link on your order page</li><li>Full refund if delivery fails (<a href="/refunds/">Refund Policy</a>)</li><li>Open 24/7, including nights and weekends</li></ul>'+
     '<div class="card">'+buyForm(it)+'</div>'+
     '<div class="notice" style="margin-top:16px"><strong>Risk:</strong> digital collectibles, not investments or securities advice. Values can go to zero. <a href="/risk/">Learn more</a>.</div>'+
     '<div class="card" style="margin-top:16px"><h3>Reviews</h3><p>Reviews coming soon. Be among the first buyers.</p></div>'+
     '</div></div>';
    bindBuy(el,it);
  });
}

function order(sid,el){
  document.title="Order status · ATF Marketplace";
  el.innerHTML='<h1>Thank you, your payment was received</h1><p>Your card payment went through Stripe. Next, the token is delivered to your wallet on Base. If your wallet has passed the identity check, this usually takes a minute or two.</p><div class="card" style="margin-top:20px"><table><tbody id="ord"><tr><td>Checking order status…</td></tr></tbody></table></div><p class="small muted" style="margin-top:14px">Order reference: <span class="mono">'+esc(sid.slice(0,14))+'…</span>. Keep this page or your Stripe receipt for support.</p><p><a class="btn ghost" href="/#marketplace">Back to marketplace</a></p>';
  var tries=0,done=["settled","refunded","cancelled","settlement_failed","disputed"];
  (function poll(){
    fetch(API+"/api/checkout/orders/"+encodeURIComponent(sid),{credentials:"omit"}).then(function(r){if(!r.ok)throw r.status;return r.json()}).then(function(o){
      var st=String(o.status||"");
      var label={created:"Awaiting payment confirmation",paid:"Paid, delivering token",settling:"Delivering token on Base",settled:"Delivered to your wallet",settlement_failed:"Delivery on hold: we'll contact you",refunded:"Refunded",disputed:"Under review",cancelled:"Cancelled"}[st]||st;
      document.getElementById("ord").innerHTML='<tr><th>Status</th><td><span class="badge">'+esc(label)+'</span></td></tr><tr><th>Listing</th><td><a href="/assets/'+esc(o.listing_id)+'/">#'+esc(o.listing_id)+'</a> × '+esc(o.quantity)+'</td></tr><tr><th>Amount</th><td>'+usd(o.amount_cents)+'</td></tr><tr><th>Wallet</th><td class="mono">'+esc(o.buyer_wallet)+'</td></tr>'+(o.settle_tx_hash?'<tr><th>Delivery transaction</th><td><a class="mono" href="'+BASESCAN+'/tx/'+esc(o.settle_tx_hash)+'" target="_blank" rel="noopener">'+esc(short(o.settle_tx_hash))+' on Basescan</a></td></tr>':'');
      if(done.indexOf(st)<0&&++tries<30)setTimeout(poll,5000);
    }).catch(function(){document.getElementById("ord").innerHTML='<tr><td>We couldn\'t load the order status right now. Your Stripe receipt is your proof of payment. <a href="/contact/">Contact support</a> if the token hasn\'t arrived within an hour.</td></tr>'});
  })();
}

function route(){
  var el=document.getElementById("route");if(!el)return;
  var p=location.pathname.replace(/\/+$/,""),mo=p.match(/^\/orders\/([A-Za-z0-9_]+)$/),ma=p.match(/^\/assets\/(\d+)$/);
  if(mo)return order(mo[1],el);
  if(ma)return detail(ma[1],el,/status=cancelled/.test(location.search));
  document.title="Page not found · ATF Marketplace";
  el.innerHTML='<h1>Page not found</h1><p>That page doesn\'t exist. <a href="/">Go to the homepage</a> or visit the <a href="/help/">Help Center</a>.</p>';
}

function newsletter(){
  document.querySelectorAll("form.news").forEach(function(f){
    f.addEventListener("submit",function(e){
      e.preventDefault();var out=f.querySelector(".nmsg"),b=f.querySelector("button");out.textContent="";
      var email=f.email.value.trim();
      if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)){out.textContent="Enter a valid email address.";return}
      if(!f.consent.checked){out.textContent="Please tick the box to confirm you want updates.";return}
      b.disabled=true;
      fetch(API+"/api/newsletter",{method:"POST",credentials:"omit",headers:{"content-type":"application/json"},body:JSON.stringify({email:email,consent:true,website:f.website.value})})
      .then(function(r){if(r.status===429)throw "rate";if(!r.ok)throw 0;f.reset();out.textContent="You're on the list. We'll only email about ATF launches and updates."})
      .catch(function(x){out.innerHTML=x==="rate"?"Too many sign-ups from this network. Try again later.":'Couldn\'t sign you up right now. Email <a href="mailto:backontheroadautoparts@gmail.com?subject=ATF%20updates">backontheroadautoparts@gmail.com</a> instead.'})
      .then(function(){b.disabled=false});
    });
  });
}

marketplace();route();newsletter();
})();
