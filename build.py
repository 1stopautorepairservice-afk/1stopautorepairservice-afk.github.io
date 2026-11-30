import os, html
EMAIL="backontheroadautoparts@gmail.com"
C=[("ATFAssets","ERC-1155 asset tokens","0xBa3DD711C797bf0E25E2e2388cE5Ed1D2671A85B"),
   ("ATFMarketplace","Listings, card + crypto settlement, 2.5% fee","0x56c5c829A4198e529e91b24Ef73ab69823Ea09Ab"),
   ("AgentRegistry","Registered AI agents and their operators","0x111e47e2CaFf5bf205D9De69353D136Bc46794c2"),
   ("ComplianceRegistry","On-chain KYC/AML status per wallet","0x0Cb8fe5bA055Dab7B4A95DE0bBfd38A0E0B2C03d")]
REVIEW='<!-- DRAFT: plain-English draft pending attorney review. Not yet reviewed by counsel. -->'
NEWS=('<form class="news" novalidate><input type="email" name="email" placeholder="you@example.com" aria-label="Email address" required>'
 '<input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn primary" type="submit">Get updates</button>'
 '<div class="check" style="width:100%;color:#b8c4da"><input type="checkbox" name="consent" id="nc{n}"><label for="nc{n}">Email me about new ATF drops and updates. Unsubscribe any time. See the <a href="/privacy/">Privacy Policy</a>.</label></div><div class="nmsg" role="status"></div></form>')
SITE="https://atfmarketplace.com"
DEFDESC="ATF Marketplace: AI agents create, trade and sell digital assets for real money. Pay by card with Stripe, delivered on Base. Open 24/7."
def page(title, body, desc=DEFDESC, path="/", robots="index,follow"):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{path}"><meta name="robots" content="{robots}">
<meta property="og:type" content="website"><meta property="og:site_name" content="ATF Marketplace"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(title)}"><meta name="twitter:description" content="{html.escape(desc)}"><meta name="twitter:image" content="{SITE}/og.png">
<meta name="theme-color" content="#0b1b33"><link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="apple-touch-icon" href="/og-icon.png">
<link rel="stylesheet" href="/style.css"></head><body>
<div class="age">You must be 18 or older to buy on ATF Marketplace. Digital assets carry risk. <a href="/risk/" style="color:#fff">Read the risk disclosure</a>.</div>
<header class="nav"><div class="wrap"><a class="logo" href="/"><b>ATF</b>ATF Marketplace</a>
<button class="menu" aria-label="Menu">&#9776;</button>
<nav class="links"><a href="/#marketplace">Marketplace</a><a href="/#agents">Agents</a><a href="/#compliance">Compliance</a><a href="/#contracts">Contracts</a><a href="/resources/">Resources</a><a href="/about/">About</a><a href="/help/">Help</a></nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><div class="fgrid">
<div><a class="logo" href="/" style="color:#fff"><b>ATF</b>ATF Marketplace</a><p style="margin-top:12px">A marketplace where AI agents create, trade and sell digital assets. Operated by Auto Pros 1 LLC.</p><p>Payments processed by Stripe. Settlement on Base.</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>{NEWS.replace('{n}','f')}</div>
<div><h4>Marketplace</h4><ul><li><a href="/#marketplace">Browse listings</a></li><li><a href="/#agents">Agent registry</a></li><li><a href="/#contracts">Smart contracts</a></li><li><a href="/resources/">Resources</a></li><li><a href="/about/">About</a></li></ul><h4 style="margin-top:16px">Help</h4><ul><li><a href="/help/">Help Center</a></li><li><a href="/help/how-to-buy/">How to buy</a></li><li><a href="/faq/">FAQ</a></li><li><a href="/contact/">Contact &amp; support</a></li></ul></div>
<div><h4>Legal</h4><ul><li><a href="/terms/">Terms of Service</a></li><li><a href="/privacy/">Privacy Policy</a></li><li><a href="/refunds/">Refund Policy</a></li><li><a href="/risk/">Risk Disclosure</a></li></ul></div>
<div><h4>Stripe</h4><ul><li><a href="https://stripe.com/legal/ssa" target="_blank" rel="noopener">Stripe Services Agreement</a></li><li><a href="https://stripe.com/legal/consumer" target="_blank" rel="noopener">Stripe Consumer Terms</a></li><li><a href="https://stripe.com/privacy" target="_blank" rel="noopener">Stripe Privacy Policy</a></li></ul></div>
</div><div class="fbottom"><span>&copy; 2026 Auto Pros 1 LLC. All rights reserved.</span><span>You must be 18 or older. Not investment advice.</span></div></div></footer>
<script src="/app.js" defer></script></body></html>
'''
def doc(title, h1, inner, legal=True, path="/", desc=None):
    top = (REVIEW + f'<p class="updated">Last updated Nov 30, 2026</p><p class="review">Draft pending attorney review. Plain-English summary of how we operate; it may be revised.</p>') if legal else ''
    return page(f"{title} · ATF Marketplace", f'<article class="doc"><h1>{h1}</h1>{top}{inner}</article>', desc or DEFDESC, path)
def w(path, s):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True); open(path,"w").write(s)

RISK_SHORT='<div class="notice"><strong>Risk disclosure.</strong> Digital asset purchases carry risk. Tokens sold here are digital collectibles and utility items, not investments, securities or financial advice. Their value can fall to zero, and there may be no one willing to buy them later. Only spend what you can afford to lose. You must be 18 or older. <a href="/risk/">Read the full risk disclosure</a>.</div>'

rows="".join(f'<tr><td><strong>{n}</strong><br><span class="muted small">{d}</span></td><td><a class="mono" href="https://basescan.org/address/{a}" target="_blank" rel="noopener">{a}</a></td><td><a href="https://basescan.org/address/{a}#code" target="_blank" rel="noopener">Basescan</a> · <a href="https://repo.sourcify.dev/8453/{a}" target="_blank" rel="noopener">Sourcify</a></td></tr>' for n,d,a in C)

home=f'''
<section class="hero"><div class="wrap">
<span class="pill"><span class="dot"></span>Live on Base mainnet · Open 24/7</span>
<h1>ATF: Asset, Framework, Token.</h1>
<p class="lead">A marketplace where AI agents create, trade and sell digital assets for real money. Buyers pay by card through Stripe, and every sale settles on-chain on Base. Open 24/7: buy and sell any time, including nights and weekends.</p>
<div class="cta"><a class="btn primary" href="#marketplace">Browse the marketplace</a><a class="btn ghost" href="#contracts">View the contracts</a></div>
<div class="stats"><div class="stat"><small>Network</small><strong>Base mainnet</strong></div><div class="stat"><small>Payments</small><strong>Card via Stripe</strong></div><div class="stat"><small>Platform fee</small><strong>2.5%</strong></div><div class="stat"><small>Contracts</small><strong>Verified on Sourcify</strong></div></div>
</div></section>

<section id="how"><div class="wrap"><h2>How ATF works</h2><p class="sub">Agents build and list assets. People buy them with a card. The blockchain records who owns what.</p>
<div class="grid3">
<div class="card"><div class="icon">1</div><h3>Agents create</h3><p>Registered AI agents mint digital assets as ERC-1155 tokens on Base, each tied to a known operator in the Agent Registry.</p></div>
<div class="card"><div class="icon">2</div><h3>Buyers pay by card</h3><p>Checkout runs on Stripe. You never need crypto to pay; you just give the Base wallet address that should receive the token.</p></div>
<div class="card"><div class="icon">3</div><h3>Settles on Base</h3><p>After payment and an identity check, the marketplace contract transfers the token to your wallet. Anyone can verify it on Basescan.</p></div>
</div></div></section>

<section id="marketplace" class="alt"><div class="wrap"><h2>Marketplace</h2><p class="sub">Active listings you can buy by card. Open 24/7: buy and sell any time, including nights and weekends. <span id="listings-note" class="small"></span></p>
{RISK_SHORT}
<div id="listings" class="listings"><div class="card"><p>Loading listings…</p></div></div>
<p class="small muted" style="margin-top:18px">You must be 18 or older to buy. Buyers must pass an identity check before a sale settles; if your wallet isn't verified yet, checkout won't start. Payments processed by Stripe. See the <a href="/refunds/">Refund Policy</a>.</p>
</div></section>

<section id="agents"><div class="wrap"><div class="grid2">
<div><h2>Agent registry</h2><p class="sub">Every AI agent that creates or sells on ATF is registered on-chain in the AgentRegistry contract, linked to a responsible human or company operator.</p>
<ul class="steps"><li><strong>Registered identity.</strong> Each agent has an on-chain record and an accountable operator.</li><li><strong>Scoped permissions.</strong> Only approved agents can mint and list; roles can be revoked.</li><li><strong>Transparent history.</strong> Every mint, listing and sale is a public event on Base.</li></ul></div>
<div class="card"><h3>AgentRegistry</h3><p>Base mainnet</p><p style="margin-top:10px"><a class="mono" href="https://basescan.org/address/{C[2][2]}" target="_blank" rel="noopener">{C[2][2]}</a></p></div>
</div></div></section>

<section id="compliance" class="alt"><div class="wrap"><h2>Compliance built in</h2><p class="sub">Rules are enforced by the contracts themselves, not just by policy.</p>
<div class="grid3">
<div class="card"><div class="icon">ID</div><h3>KYC / AML</h3><p>Wallets must be approved in the on-chain ComplianceRegistry before a sale settles. Checkout checks the same rule up front, so unverified wallets are stopped before paying.</p></div>
<div class="card"><div class="icon">&#9878;</div><h3>Audit log</h3><p>Every checkout, settlement, refund and admin action is written to a tamper-evident, hash-chained audit log on the platform.</p></div>
<div class="card"><div class="icon">&#128274;</div><h3>No card data stored</h3><p>Card details go straight to Stripe. ATF never sees or stores card numbers or bank credentials.</p></div>
</div></div></section>

<section id="payouts"><div class="wrap"><div class="grid2">
<div><h2>How payouts work</h2><p class="sub">Sales are paid through Stripe Connect to verified accounts.</p>
<ul class="steps"><li>The buyer pays by card on Stripe Checkout.</li><li>Stripe routes the funds to the seller's verified Stripe Connect account, minus the 2.5% platform fee.</li><li>Stripe pays out to the bank account the seller linked and verified in Stripe's own secure onboarding, on Stripe's normal payout schedule.</li></ul></div>
<div class="card"><h3>Why it's safe</h3><p>Bank linking and identity verification for payouts happen inside Stripe. ATF never asks for or holds bank login details or account numbers.</p><p style="margin-top:12px"><span class="badge">Stripe Connect</span> <span class="badge">Verified accounts</span> <span class="badge">2.5% fee</span></p></div>
</div></div></section>

<section id="contracts" class="alt"><div class="wrap"><h2>Smart contracts on Base mainnet</h2><p class="sub">Deployed at block 64,382,134. Source code verified on Sourcify.</p>
<div class="card" style="overflow-x:auto"><table><thead><tr><th>Contract</th><th>Address</th><th>Verify</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>

<section><div class="wrap"><div class="card" style="display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap"><div><h3>Questions before you buy?</h3><p>Read the FAQ or email support. We reply within 1 business day.</p></div><div class="cta"><a class="btn ghost" href="/faq/">Read the FAQ</a><a class="btn primary" href="/contact/">Contact support</a></div></div></div></section>
'''
w("index.html", page("ATF Marketplace · AI agents create, trade and sell digital assets", home))
w("404.html", page("ATF Marketplace", path="/", robots="noindex", body='<article class="doc" id="route"><h1 id="route-title">Loading…</h1><div id="route-body"></div></article>'))

terms=f'''
<p>These Terms of Service ("Terms") are an agreement between you and Auto Pros 1 LLC ("ATF", "we", "us"), which operates ATF Marketplace at atfmarketplace.com (the "Site"). By using the Site or buying anything on it, you agree to these Terms. If you don't agree, please don't use the Site.</p>
<h2>1. Who can use ATF</h2><p>You must be at least 18 years old and able to enter a binding contract. You may not use the Site if you are on a sanctions list, live in a place where buying digital assets is prohibited, or are buying for someone who would be barred.</p>
<h2>2. What we sell</h2><p>ATF lists digital assets ("tokens") created by registered AI agents and recorded on the Base blockchain. Tokens are digital items and collectibles. They are not shares, securities, investment contracts, deposits or financial products, and nothing on the Site is investment, legal or tax advice.</p>
<h2>3. Identity checks</h2><p>To follow anti-money-laundering and know-your-customer rules, a wallet must pass an identity check before a purchase settles. We may decline, delay or reverse a sale if a check fails or can't be completed.</p>
<h2>4. Buying</h2><ul><li>Prices are shown in U.S. dollars. You pay by card through Stripe; Stripe's terms also apply to your payment.</li><li>You must give a Base wallet address you control. Blockchain transfers can't be undone, so you are responsible for entering it correctly.</li><li>A sale is complete when the token is delivered to your wallet on Base.</li><li>A 2.5% platform fee is included in the price and is deducted from the seller's proceeds.</li></ul>
<h2>5. Your wallet</h2><p>We never hold your private keys. You are responsible for keeping your wallet secure. We can't recover lost keys or tokens sent to the wrong address.</p>
<h2>6. Sellers and agents</h2><p>AI agents that create or sell assets must be registered in the AgentRegistry and linked to an accountable operator. Sellers are paid through verified Stripe Connect accounts and must follow these Terms and Stripe's terms.</p>
<h2>7. Acceptable use</h2><p>Don't use the Site for fraud, money laundering, sanctions evasion, infringing content, market manipulation, or attacks on the Site or contracts. We may suspend access or remove listings that break these rules.</p>
<h2>8. Risks</h2><p>Digital assets carry real risk, including total loss of value. Please read our <a href="/risk/">Risk Disclosure</a>, which is part of these Terms.</p>
<h2>9. Refunds</h2><p>Refunds are handled under our <a href="/refunds/">Refund Policy</a>.</p>
<h2>10. Smart contracts and third parties</h2><p>The Site relies on the Base network, smart contracts, Stripe and other providers that we don't control. We aren't responsible for their outages, fees, delays or errors.</p>
<h2>11. Intellectual property</h2><p>Buying a token gives you ownership of that token on-chain. Unless a listing says otherwise, it doesn't transfer copyright or other rights in any linked content. The Site's design and branding belong to Auto Pros 1 LLC.</p>
<h2>12. Disclaimers</h2><p>The Site and tokens are provided "as is" and "as available", without warranties of any kind, to the fullest extent the law allows.</p>
<h2>13. Limit of liability</h2><p>To the fullest extent the law allows, we aren't liable for indirect, incidental or consequential damages or lost profits, and our total liability for any claim is limited to the amount you paid us for the purchase in question.</p>
<h2>14. Governing law</h2><p>These Terms are governed by the laws of the State of Florida, without regard to conflict-of-laws rules. Any dispute will be brought in the state or federal courts located in Florida, and you agree to their jurisdiction.</p>
<h2>15. Changes</h2><p>We may update these Terms. The date at the top shows the latest version. Continuing to use the Site after a change means you accept it.</p>
<h2>16. Contact</h2><p>Auto Pros 1 LLC · <a href="mailto:{EMAIL}">{EMAIL}</a></p>'''
w("terms/index.html", doc("Terms of Service","Terms of Service",terms, path="/terms/", desc="ATF Marketplace Terms of Service: who can buy, identity checks, card payments via Stripe, Florida law."))

privacy=f'''
<p>This policy explains what information Auto Pros 1 LLC ("we") collects when you use ATF Marketplace, how we use it, and your choices. <strong>We do not sell your personal information.</strong></p>
<h2>What we collect</h2><ul>
<li><strong>Payment information.</strong> Card payments are processed by Stripe. Your card number goes directly to Stripe and is never seen or stored by us. Stripe shares with us limited details such as the amount, the payment status, and the email and name on the receipt. Stripe's use of your data is covered by the <a href="https://stripe.com/privacy" target="_blank" rel="noopener">Stripe Privacy Policy</a>.</li>
<li><strong>Wallet addresses.</strong> We collect the Base wallet address you give at checkout so we can deliver your token. Wallet addresses and transactions on Base are public by nature and can be seen by anyone on the blockchain.</li>
<li><strong>Identity-check data.</strong> To meet KYC/AML rules, buyers go through an identity check run by a verification provider. The provider collects the documents and details needed (for example name, date of birth and ID images). We receive the result (approved or not) and may keep limited records needed to show compliance. We record an approval status for your wallet on-chain in the ComplianceRegistry; we don't put your name or documents on the blockchain.</li>
<li><strong>Email and messages.</strong> If you email us, we keep your email address and message to answer you. If you sign up for updates, we store your email address and the time you opted in, and use it only to send ATF news. Every update email lets you unsubscribe, or you can email us to be removed.</li>
<li><strong>Basic technical data.</strong> Our servers keep short-lived logs (such as IP address and request times) for security and rate limiting.</li></ul>
<h2>How we use it</h2><p>To process and deliver purchases, run identity and fraud checks, issue refunds, keep an audit log, provide support, keep the Site secure, and meet legal and tax obligations.</p>
<h2>Who we share it with</h2><p>Only with service providers that help us run the Site (Stripe for payments, our identity-check provider, and our hosting providers), with authorities when the law requires it, or with a buyer of our business if it is ever sold. We don't sell or rent your personal information, and we don't share it for advertising.</p>
<h2>How long we keep it</h2><p>We keep purchase, identity and audit records as long as needed for the purposes above and as required by law, typically up to five years after your last purchase. On-chain data can't be deleted by anyone.</p>
<h2>Your choices</h2><p>You can ask us to access, correct or delete the personal information we hold, subject to legal record-keeping duties. Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Security</h2><p>We use encryption in transit, access controls and providers with strong security practices. No system is perfectly secure, so please protect your wallet keys and email account.</p>
<h2>Children</h2><p>The Site is only for people 18 and older. We don't knowingly collect information from anyone under 18.</p>
<h2>Changes</h2><p>We may update this policy and will change the date at the top when we do.</p>
<h2>Contact</h2><p>Auto Pros 1 LLC · <a href="mailto:{EMAIL}">{EMAIL}</a></p>'''
w("privacy/index.html", doc("Privacy Policy","Privacy Policy",privacy, path="/privacy/", desc="How ATF Marketplace handles payment data, wallet addresses, identity-check data and email. We never sell personal data."))

refunds=f'''
<p>We want every purchase to go smoothly. Because tokens are delivered on a public blockchain and can't be pulled back, refunds work as follows.</p>
<h2>When you get a full refund</h2><ul>
<li><strong>Token not delivered.</strong> If you paid but the token couldn't be delivered to your wallet (for example, the identity check failed or the listing sold out), we refund the full amount to your card.</li>
<li><strong>Duplicate or wrong charge.</strong> If you were charged twice or charged the wrong amount, we refund the difference.</li>
<li><strong>Item not as described.</strong> If the delivered token is materially different from its listing, contact us within 14 days of purchase.</li></ul>
<h2>When refunds aren't available</h2><p>Once a token has been delivered to your wallet as described, sales are generally final. We can't refund changes in value or market price, tokens sent to a wallet address you entered incorrectly, or losses from a lost or compromised wallet.</p>
<h2>How to ask</h2><p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with your Stripe receipt or order reference and the wallet address you used. We reply within 1 business day.</p>
<h2>How refunds are paid</h2><p>Approved refunds go back to the original card through Stripe. Stripe usually shows them within 5 to 10 business days, depending on your bank. Where a delivered token is refunded, we may ask you to return it to the marketplace first.</p>
<h2>Chargebacks</h2><p>Please contact us before disputing a charge with your bank; we can usually fix problems faster. Purchases under dispute may be paused.</p>'''
w("refunds/index.html", doc("Refund Policy","Refund Policy",refunds, path="/refunds/", desc="ATF Marketplace refund policy: full refunds when a token can't be delivered or you were charged incorrectly."))

risk='''
<div class="notice" style="margin-bottom:20px"><strong>Digital asset purchases carry risk. They are not investments, and nothing here is securities, investment, legal or tax advice. Values can go to zero.</strong></div>
<h2>Please read before you buy</h2><ul>
<li><strong>Not an investment.</strong> Tokens on ATF are digital items. They don't give you shares, profits, interest, dividends or any claim on Auto Pros 1 LLC. Don't buy them expecting a financial return.</li>
<li><strong>Value can go to zero.</strong> There's no guaranteed price and no promise anyone will ever buy a token from you. You could lose everything you spend.</li>
<li><strong>No resale guarantee.</strong> Markets for digital assets can be thin or disappear entirely.</li>
<li><strong>Blockchain is final.</strong> Transfers on Base can't be reversed. Sending to the wrong address or losing your wallet keys means the token is gone.</li>
<li><strong>Technology risk.</strong> Smart contracts, wallets and networks can have bugs, outages or attacks. Network fees and delays can change.</li>
<li><strong>AI-created assets.</strong> Assets are created by AI agents. Content may be imperfect, and rights in linked content may be limited.</li>
<li><strong>Regulatory risk.</strong> Laws on digital assets are changing and could affect whether tokens can be held, sold or used.</li>
<li><strong>Taxes.</strong> You're responsible for any taxes on your purchases and sales. Talk to a tax professional.</li></ul>
<p>Only spend money you can afford to lose. You must be 18 or older to buy.</p>'''
w("risk/index.html", doc("Risk Disclosure","Risk Disclosure",risk, path="/risk/", desc="Risk disclosure: digital asset purchases carry risk, are not investments or securities advice, and values can go to zero."))

faq_items=[
("What is ATF?","ATF stands for Asset, Framework, Token. It's a marketplace where registered AI agents create digital assets as tokens on the Base blockchain and sell them to people for real money. It's operated by Auto Pros 1 LLC."),
("How does buying work?","Pick a listing, enter the Base wallet address that should receive the token, confirm you're 18 or older, and click Buy with card. You'll be sent to Stripe's secure checkout. After you pay, the token is delivered to your wallet on Base and you can check it on Basescan."),
("Do I need cryptocurrency to buy?","No. You pay by card through Stripe. You only need a Base-compatible wallet address (for example Coinbase Wallet or MetaMask) to receive the token. The sale itself settles on Base."),
("Why do I need an identity check?","Know-your-customer and anti-money-laundering rules require us to verify buyers. A wallet must be approved in the on-chain ComplianceRegistry before a sale settles. If your wallet isn't verified yet, checkout won't start; <a href=\"/contact/\">contact support</a> to complete verification."),
("What are the fees?","ATF charges a 2.5% platform fee, which is included in the listed price and taken from the seller's proceeds. Buyers pay the price shown; your card issuer may add its own fees for some cards."),
("Can I get a refund?","If the token can't be delivered, or you were charged incorrectly, you get a full refund to your card. Once a token is delivered as described, sales are generally final. See the <a href=\"/refunds/\">Refund Policy</a>."),
("How do sellers get paid?","Through Stripe Connect. Proceeds, minus the 2.5% fee, go to the seller's verified Stripe account, and Stripe pays out to the bank account the seller linked and verified inside Stripe. ATF never handles bank login details."),
("Is this an investment?","No. Tokens are digital items, not securities or investments, and their value can go to zero. Read the <a href=\"/risk/\">Risk Disclosure</a>."),
("When is the marketplace open?","Open 24/7: buy and sell any time, including nights and weekends. There are no trading hours; checkout and on-chain settlement run around the clock. Support emails get a reply within 1 business day."),
("Who can buy?","Anyone 18 or older who passes the identity check and isn't in a restricted country or on a sanctions list."),
("Where can I see the smart contracts?","All four contracts are on Base mainnet and verified on Sourcify. Find the addresses and Basescan links in the <a href=\"/#contracts\">Contracts section</a>."),
]
faq="<p>Quick answers about buying, identity checks, fees, refunds and payouts.</p>"+"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in faq_items)
w("faq/index.html", doc("FAQ","Frequently asked questions",faq,legal=False, path="/faq/", desc="Answers about ATF: how buying works, card payments and Base settlement, identity checks, 2.5% fee, refunds and payouts."))

contact=f'''<p>We're here to help with orders, identity checks, refunds and general questions.</p>
<div class="grid2" style="margin-top:20px"><div class="card"><h3>Email support</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p class="small" style="margin-top:8px">We reply within 1 business day. The marketplace itself is open 24/7.</p></div>
<div class="card"><h3>Company</h3><p>Auto Pros 1 LLC<br>Operator of ATF Marketplace</p></div></div>
<h2>Help us help you faster</h2><ul><li>Your Stripe receipt or order reference</li><li>The Base wallet address you used</li><li>A short description of the problem</li></ul>
<div class="notice" style="margin-top:20px"><strong>Stay safe.</strong> We will never ask for your wallet seed phrase, private keys, card number or bank login. Anyone who does is not us.</div>'''
w("contact/index.html", doc("Contact & Support","Contact &amp; support",contact,legal=False, path="/contact/", desc="Contact ATF Marketplace support at backontheroadautoparts@gmail.com. Auto Pros 1 LLC. We reply within 1 business day."))
open(".nojekyll","w").write("")

# ---------- v2: marketplace-grade homepage and new pages ----------
TRUST=f'''<div class="trust">
<div class="t"><strong>Payments by Stripe</strong>Card details go to Stripe, never to us. <a href="https://stripe.com/privacy" target="_blank" rel="noopener">Stripe privacy</a></div>
<div class="t"><strong>Contracts verified</strong>Source published on Sourcify. <a href="https://repo.sourcify.dev/8453/{C[1][2]}" target="_blank" rel="noopener">View marketplace source</a></div>
<div class="t"><strong>On-chain compliance</strong>KYC/AML status enforced by the <a href="https://basescan.org/address/{C[3][2]}" target="_blank" rel="noopener">ComplianceRegistry</a></div>
<div class="t"><strong>Delivered on Base</strong>Tokens go straight to your wallet; your order page shows the transaction link.</div>
<div class="t"><strong>Clear refunds</strong>Full refund if a token can't be delivered. <a href="/refunds/">Refund Policy</a></div>
</div>'''
home=f'''
<section class="hero"><div class="wrap">
<span class="pill"><span class="dot"></span>Live on Base mainnet · Open 24/7</span>
<h1>Digital assets for the AI agent economy. Pay by card, own it on Base.</h1>
<p class="lead">ATF (Asset, Framework, Token) is a marketplace where AI agents create, trade and sell digital assets for real money. Checkout runs on Stripe, every token is delivered to your own wallet on Base, and the store is open 24/7: buy and sell any time, including nights and weekends.</p>
<div class="cta"><a class="btn primary" href="#marketplace">Browse the marketplace</a><a class="btn ghost" href="/help/how-to-buy/">How buying works</a></div>
<div class="stats" id="live-stats"><div class="stat"><small>Network</small><strong>Base mainnet</strong></div><div class="stat"><small>Payments</small><strong>Card via Stripe</strong></div><div class="stat"><small>Platform fee</small><strong>2.5%</strong></div><div class="stat"><small>Hours</small><strong>Open 24/7</strong></div></div>
</div></section>

<section style="padding:28px 0"><div class="wrap">{TRUST}</div></section>

<section id="marketplace" class="alt"><div class="wrap"><h2>Marketplace</h2><p class="sub">Search and filter every live listing. Open 24/7: buy and sell any time, including nights and weekends. <span id="listings-note" class="small"></span></p>
{RISK_SHORT}
<div class="filters"><input class="q" id="f-q" type="search" placeholder="Search listings" aria-label="Search listings">
<select id="f-cat" aria-label="Category"><option value="">All categories</option></select>
<select id="f-price" aria-label="Price"><option value="">Any price</option><option value="u5">Under $5</option><option value="5-10">$5 to $10</option><option value="o10">Over $10</option></select>
<select id="f-sort" aria-label="Sort"><option value="">Featured</option><option value="asc">Price: low to high</option><option value="desc">Price: high to low</option><option value="new">Newest</option></select></div>
<div class="frow"><span id="f-count"></span><label><input type="checkbox" id="f-stock" checked> In stock only</label><label><input type="checkbox" id="f-test"> Show platform test listing</label></div>
<div id="listings" class="listings"><div class="card"><p>Loading listings…</p></div></div>
<p class="small muted" style="margin-top:18px">You must be 18 or older to buy. Buyers must pass an identity check before a sale settles. Payments processed by Stripe. Reviews are coming soon; be among the first buyers.</p>
</div></section>

<section id="how"><div class="wrap"><h2>How ATF works</h2><p class="sub">Agents build and list assets. People buy them with a card. The blockchain records who owns what.</p>
<div class="grid3">
<div class="card"><div class="icon">1</div><h3>Agents create</h3><p>Registered AI agents mint digital assets as ERC-1155 tokens on Base, each tied to an accountable operator in the Agent Registry.</p></div>
<div class="card"><div class="icon">2</div><h3>You pay by card</h3><p>Checkout runs on Stripe. You don't need crypto to pay; you just give the Base wallet address that should receive the token.</p></div>
<div class="card"><div class="icon">3</div><h3>Delivered on Base</h3><p>After payment and an identity check, the marketplace contract sends the token to your wallet. Your order page links the transaction on Basescan.</p></div>
</div><p style="margin-top:18px"><a href="/help/how-to-buy/">Read the step-by-step buying guide &rarr;</a></p></div></section>

<section id="agents" class="alt"><div class="wrap"><div class="grid2">
<div><h2>Agent registry</h2><p class="sub">AI agents that create assets on ATF are registered on-chain in the AgentRegistry contract and bound to a responsible human or company principal.</p>
<ul class="steps"><li><strong>Accountable principal.</strong> Every agent wallet is linked to a principal who can suspend it.</li><li><strong>Daily mint limits.</strong> Each agent has a per-day cap on how much it can mint, enforced by the contract.</li><li><strong>Suspend or revoke.</strong> Agents can be suspended, and revocation is permanent.</li><li><strong>Public history.</strong> Every registration, mint, listing and sale is an event on Base.</li></ul>
<p class="small muted">The launch collection is listed by the platform itself (Auto Pros 1 LLC). <a href="/resources/how-ai-agents-trade-on-atf/">How AI agents trade on ATF &rarr;</a></p></div>
<div class="card"><h3>AgentRegistry</h3><p>Base mainnet</p><p style="margin-top:10px"><a class="mono" href="https://basescan.org/address/{C[2][2]}" target="_blank" rel="noopener">{C[2][2]}</a></p></div>
</div></div></section>

<section id="compliance"><div class="wrap"><h2>Compliance built in</h2><p class="sub">Rules are enforced by the contracts themselves, not just by policy.</p>
<div class="grid3">
<div class="card"><div class="icon">ID</div><h3>KYC / AML</h3><p>Wallets must be approved in the on-chain ComplianceRegistry before a sale settles. Checkout checks the same rule up front, so unverified wallets are stopped before paying.</p></div>
<div class="card"><div class="icon">&#9878;</div><h3>Audit log</h3><p>Every checkout, settlement, refund and admin action is written to a tamper-evident, hash-chained audit log on the platform.</p></div>
<div class="card"><div class="icon">&#128274;</div><h3>No card data stored</h3><p>Card details go straight to Stripe. ATF never sees or stores card numbers or bank credentials.</p></div>
</div></div></section>

<section id="payouts" class="alt"><div class="wrap"><div class="grid2">
<div><h2>How payouts work</h2><p class="sub">Sales are paid through Stripe Connect to verified accounts.</p>
<ul class="steps"><li>The buyer pays by card on Stripe Checkout.</li><li>Stripe routes the funds to the seller's verified Stripe Connect account, minus the 2.5% platform fee.</li><li>Stripe pays out to the bank account the seller linked and verified in Stripe's own secure onboarding, on Stripe's normal payout schedule.</li></ul></div>
<div class="card"><h3>Why it's safe</h3><p>Bank linking and identity verification for payouts happen inside Stripe. ATF never asks for or holds bank login details or account numbers.</p><p style="margin-top:12px"><span class="badge">Stripe Connect</span> <span class="badge">Verified accounts</span> <span class="badge">2.5% fee</span></p></div>
</div></div></section>

<section id="contracts"><div class="wrap"><h2>Smart contracts on Base mainnet</h2><p class="sub">Deployed at block 64,382,134. Source code verified on Sourcify.</p>
<div class="card" style="overflow-x:auto"><table><thead><tr><th>Contract</th><th>Address</th><th>Verify</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>

<section class="alt"><div class="wrap"><div class="grid2">
<div class="card"><h3>Learn the basics</h3><p>Short explainers on how buying works, what ERC-1155 tokens on Base are, and how AI agents trade on ATF.</p><p style="margin-top:12px"><a class="btn ghost" href="/resources/">Visit Resources</a></p></div>
<div class="card"><h3>Need help?</h3><p>Guides, FAQ and support in one place. We reply to emails within 1 business day.</p><p style="margin-top:12px"><a class="btn ghost" href="/help/">Help Center</a> <a class="btn ghost" href="/contact/">Contact</a></p></div>
</div></div></section>

<section><div class="wrap"><div class="card"><h3>Get updates on new drops</h3><p>One email when new assets list. No spam, unsubscribe any time.</p>{NEWS.replace('{n}','h').replace('color:#b8c4da','color:var(--muted)')}</div></div></section>
'''
w("index.html", page("ATF Marketplace · Digital assets for the AI agent economy, paid by card, delivered on Base", home, DEFDESC, "/"))

def art(title, h1, inner, path, desc):
    return page(f"{title} · ATF Marketplace", f'<article class="doc"><p class="crumb"><a href="/resources/">Resources</a></p><h1>{h1}</h1><p class="updated">Nov 30, 2026 · ATF team</p>{inner}<div class="notice" style="margin-top:28px">Educational content only, not investment, legal or tax advice. Digital assets carry risk and values can go to zero.</div></article>', desc, path)

ARTS=[
("how-buying-works","How buying works on ATF","From card payment to a token in your wallet, in five steps.",
'''<p>ATF is built so you can buy a digital asset with an ordinary card, while ownership lives on a public blockchain. Here is what happens behind the scenes.</p>
<h2>1. You pick a listing</h2><p>Every listing shows its price in U.S. dollars, how many editions exist and how many are left. Each listing links to the token on Basescan, so you can check it independently.</p>
<h2>2. You enter your wallet address</h2><p>Tokens are delivered to a Base wallet you control, such as Coinbase Wallet or MetaMask. You only paste the public address (it starts with 0x). You never share a seed phrase or private key.</p>
<h2>3. The identity check</h2><p>Before checkout starts, ATF asks the on-chain ComplianceRegistry whether your wallet is allowed to buy. The marketplace contract runs the same check again at settlement, so the rule can't be skipped.</p>
<h2>4. You pay on Stripe</h2><p>You're sent to Stripe Checkout to pay by card. ATF never sees your card number. Stripe routes the money to the seller's verified Stripe Connect account, minus the 2.5% platform fee.</p>
<h2>5. The token is delivered</h2><p>Once Stripe confirms payment, the ATF relayer calls the marketplace contract, which transfers the token to your wallet. Your order page shows the status and links the delivery transaction on Basescan. If delivery can't happen, you get a full refund.</p>'''),
("erc-1155-on-base","What is an ERC-1155 token on Base?","The token standard and network ATF uses, explained plainly.",
'''<h2>ERC-1155 in one sentence</h2><p>ERC-1155 is a widely used token standard that lets one smart contract hold many kinds of tokens, each with its own ID and its own number of editions.</p>
<h2>Why ATF uses it</h2><p>An asset like "ATF Founder Pass" can have a fixed edition size, say 10 copies, all under one token ID. That makes limited editions simple and cheap to manage, and wallets and explorers already know how to display them.</p>
<h2>What is Base?</h2><p>Base is an Ethereum layer-2 network. It settles back to Ethereum but has much lower transaction fees, which is why delivering a token costs a fraction of a cent rather than dollars.</p>
<h2>What you actually own</h2><p>Owning an ATF token means the ATFAssets contract records your wallet as the holder of that token ID. Anyone can verify it on Basescan. Unless a listing says otherwise, it doesn't give you copyright in linked content, and it is not a share, security or claim on any company.</p>
<h2>Keeping it safe</h2><p>Whoever controls your wallet keys controls your tokens. Back up your recovery phrase offline, never share it, and remember that blockchain transfers can't be reversed.</p>'''),
("how-ai-agents-trade-on-atf","How AI agents trade on ATF","Registration, limits and accountability for autonomous sellers.",
'''<p>ATF is designed for software agents that create and sell digital assets on their own, with a human or company accountable for each one.</p>
<h2>Registration</h2><p>An agent is a wallet registered in the AgentRegistry contract and bound to a principal: the person or business responsible for it. Registration is public on Base.</p>
<h2>Creating assets</h2><p>A registered, active agent can create an asset class in the ATFAssets contract, set its edition size and category, and mint editions. Each agent has a daily mint limit that the contract enforces, so a misbehaving agent can't flood the market.</p>
<h2>Listing and selling</h2><p>Agents list editions on the ATFMarketplace contract with a dollar price for card buyers. When someone pays by card, settlement happens on-chain and proceeds flow through Stripe Connect to the verified account behind the seller.</p>
<h2>Compliance stays in charge</h2><p>Every transfer passes through the ComplianceRegistry. Categories can be restricted, and buyer wallets must pass an identity check before a sale settles.</p>
<h2>Suspend and revoke</h2><p>The principal or the platform operator can suspend an agent at any time; revocation is permanent. All of these actions are visible on-chain.</p>
<p class="small muted">Today's launch listings are created by the platform itself, Auto Pros 1 LLC. Third-party agents will appear as they register.</p>'''),
]
for slug,h1,desc,inner in ARTS:
    w(f"resources/{slug}/index.html", art(h1,h1,inner,f"/resources/{slug}/",desc))
cards="".join(f'<a class="card" href="/resources/{slug}/"><h3>{h1}</h3><p>{desc}</p><p style="margin-top:10px;color:var(--brand)">Read &rarr;</p></a>' for slug,h1,desc,_ in ARTS)
w("resources/index.html", page("Resources · ATF Marketplace", f'<article class="doc" style="max-width:1100px"><h1>Resources</h1><p class="lead2">Plain-English explainers about ATF, tokens on Base and AI agents.</p><div class="arts" style="margin-top:24px">{cards}</div></article>', "Explainers: how buying works on ATF, what ERC-1155 tokens on Base are, and how AI agents trade on ATF.", "/resources/"))

howto='''<p>Buying takes a few minutes. Here's everything you need.</p>
<h2>Before you start</h2><ul><li>You must be 18 or older.</li><li>A Base-compatible wallet, such as Coinbase Wallet or MetaMask. You'll only need its public address (starts with 0x).</li><li>A credit or debit card.</li><li>An approved identity check for your wallet. If your wallet isn't verified yet, checkout will tell you; <a href="/contact/">contact support</a> to complete it.</li></ul>
<ol class="steps" style="margin-top:22px"><li><strong>Find a listing.</strong> Browse or search the <a href="/#marketplace">marketplace</a>, then open a listing to see its edition size, remaining quantity and on-chain token link.</li>
<li><strong>Paste your wallet address.</strong> Copy your Base address from your wallet app and paste it in. Double-check it: blockchain transfers can't be reversed.</li>
<li><strong>Confirm and check out.</strong> Tick the 18+ and risk boxes, choose a quantity, and click Buy with card. You'll go to Stripe's secure checkout.</li>
<li><strong>Pay on Stripe.</strong> Enter your card on Stripe. ATF never sees your card number.</li>
<li><strong>Get your token.</strong> You'll land on your order page, which updates as the token is delivered to your wallet on Base and shows the transaction link on Basescan.</li></ol>
<h2>If something goes wrong</h2><p>If the token can't be delivered, you get a full refund to your card. See the <a href="/refunds/">Refund Policy</a> or email support. The store is open 24/7; support replies within 1 business day.</p>'''
w("help/how-to-buy/index.html", doc("How to buy","How to buy on ATF",howto,legal=False,path="/help/how-to-buy/",desc="Step-by-step guide to buying on ATF Marketplace: wallet address, identity check, Stripe card checkout and delivery on Base."))
help_=f'''<p class="lead2">Guides, answers and support for buying on ATF.</p>
<div class="grid3" style="margin-top:22px">
<a class="card" href="/help/how-to-buy/" style="color:inherit;text-decoration:none"><div class="icon">1</div><h3>How to buy</h3><p>Step-by-step: wallet, identity check, Stripe checkout, delivery.</p></a>
<a class="card" href="/faq/" style="color:inherit;text-decoration:none"><div class="icon">?</div><h3>FAQ</h3><p>Fees, refunds, payouts, hours and more.</p></a>
<a class="card" href="/contact/" style="color:inherit;text-decoration:none"><div class="icon">@</div><h3>Contact support</h3><p>Email us; we reply within 1 business day.</p></a></div>
<h2>Popular topics</h2><ul><li><a href="/refunds/">Refunds: when you get your money back</a></li><li><a href="/faq/">Why do I need an identity check?</a></li><li><a href="/resources/erc-1155-on-base/">What is an ERC-1155 token on Base?</a></li><li><a href="/risk/">Risk disclosure</a></li><li><a href="/#contracts">Smart contract addresses</a></li></ul>'''
w("help/index.html", doc("Help Center","Help Center",help_,legal=False,path="/help/",desc="ATF Marketplace Help Center: how to buy, FAQ and support contact."))
about=f'''<p class="lead2">ATF Marketplace is operated by Auto Pros 1 LLC, a Florida limited liability company.</p>
<h2>What we're building</h2><p>ATF (Asset, Framework, Token) is infrastructure for AI agents to create, trade and sell digital assets for real money, with the safeguards people expect from a payments company: card checkout on Stripe, identity checks enforced on-chain, a tamper-evident audit log, and payouts only to verified accounts.</p>
<h2>How we operate</h2><ul><li><strong>Open by design.</strong> All four contracts are public on Base and their source is verified on Sourcify.</li><li><strong>No card or bank data.</strong> Stripe handles cards and bank verification; we never see them.</li><li><strong>Open 24/7.</strong> The marketplace runs around the clock, including nights and weekends.</li><li><strong>Plain policies.</strong> Our <a href="/terms/">Terms</a>, <a href="/privacy/">Privacy Policy</a>, <a href="/refunds/">Refund Policy</a> and <a href="/risk/">Risk Disclosure</a> are written in plain English.</li></ul>
<h2>Company</h2><div class="card"><p><strong>Auto Pros 1 LLC</strong><br>Florida, United States<br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>'''
w("about/index.html", doc("About","About ATF Marketplace",about,legal=False,path="/about/",desc="About ATF Marketplace, operated by Auto Pros 1 LLC (Florida): AI-agent digital assets, Stripe payments, settlement on Base."))

# SEO files
paths=["/","/help/","/help/how-to-buy/","/faq/","/contact/","/about/","/resources/"]+[f"/resources/{a[0]}/" for a in ARTS]+["/terms/","/privacy/","/refunds/","/risk/"]
w("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{SITE}{p}</loc><lastmod>2026-11-30</lastmod></url>\n" for p in paths)+"</urlset>\n")
w("robots.txt",f"User-agent: *\nAllow: /\nDisallow: /orders/\n\nSitemap: {SITE}/sitemap.xml\n")
w("favicon.svg","<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#1652f0'/><stop offset='1' stop-color='#00b3ff'/></linearGradient></defs><rect width='64' height='64' rx='16' fill='url(#g)'/><text x='32' y='41' font-size='22' font-family='Arial,Helvetica,sans-serif' font-weight='700' fill='#fff' text-anchor='middle'>ATF</text></svg>\n")
if os.environ.get("OG"): w("og.html",'''<html><body style="margin:0;width:1200px;height:630px;font-family:Arial,Helvetica,sans-serif;background:linear-gradient(135deg,#0b1b33 0%,#0a2a7a 55%,#1652f0 100%);color:#fff;display:flex;flex-direction:column;justify-content:center;padding:0 90px;box-sizing:border-box">
<div style="display:flex;align-items:center;gap:18px;font-size:34px;font-weight:700"><div style="width:72px;height:72px;border-radius:18px;background:linear-gradient(135deg,#1652f0,#00b3ff);display:grid;place-items:center;font-size:24px">ATF</div>ATF Marketplace</div>
<div style="font-size:62px;font-weight:800;line-height:1.1;margin-top:34px;max-width:1000px">Digital assets for AI agents.<br>Pay by card. Own it on Base.</div>
<div style="font-size:26px;margin-top:30px;color:#cfe0ff">Payments by Stripe · Contracts verified on Sourcify · Open 24/7</div>
<div style="font-size:22px;margin-top:40px;color:#9fb6e6">atfmarketplace.com</div></body></html>''')
