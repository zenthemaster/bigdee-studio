# Builds the BigDee Studio pages. Run: python gen.py
MAIL = 'studio@bigdee.net'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@500&display=swap">'
NAV = [('rigs.html', 'Live rigs'), ('prices.html', 'Prices'), ('how.html', 'How we work'), ('contact.html', 'Contact')]


def page(file, title, desc, body, rigs=False):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if h == file else ""}>{t}</a>' for h, t in NAV)
    js = '<script src="rigs/spine-webgl.js"></script><script src="rig.js"></script>' if rigs else ''
    html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://bigdee.net/og.png">
{FONTS}<link rel="stylesheet" href="site.css"></head><body>
<header class="top"><div class="w"><a class="brand" href="index.html">BigDee <span>Studio</span></a><nav class="nav">{nav}</nav><a class="btn" href="contact.html">Order a paid test</a></div></header>
<main>{body}</main>
<footer class="foot"><div class="w"><span>BigDee Studio · Spine 2D animation for games</span><a href="mailto:{MAIL}">{MAIL}</a><a href="privacy.html">Privacy</a></div></footer>
{js}</body></html>
'''
    open(file, 'w', encoding='utf-8').write(html)


NOC = '<div class="stage" data-rig="nocturne" data-view="800,1000,40" data-label="Nocturne Shroud, a live Spine rig" data-ctl="bones,speed,bg"><span class="tag mono">LIVE · NOCTURNE SHROUD</span></div>'
BOIL = '<div class="stage" data-rig="boilerplate" data-view="900,1125,30" data-label="Boilerplate, a live Spine rig" data-ctl="bones,speed,bg"><span class="tag mono">LIVE · BOILERPLATE</span></div>'
SPEC_N = '<div class="spec mono"><span><b>35</b> BONES</span><span><b>20</b> MESHES</span><span>SPINE <b>4.2</b></span><span>IDLE LOOP</span><span>CLOTH ON 24 BONES</span></div>'
SPEC_B = '<div class="spec mono"><span><b>14</b> BONES</span><span><b>19</b> MESHES</span><span><b>4</b> IK CHAINS</span><span>SPINE <b>4.2</b></span><span>IDLE LOOP</span></div>'

page('index.html', 'BigDee Studio | Spine 2D animation for slot games',
     'Spine 2D character and symbol animation for slot and casual games. Live rigs you can inspect in the browser. Paid test from $80.', f'''
<div class="w hero">
<div><span class="kick">SPINE 2D CHARACTER &amp; SLOT ANIMATION STUDIO</span>
<h1>Live Spine rigs, built for shipping games</h1>
<p class="soft" style="font-size:19px;margin-top:20px">Send your layered character or symbol art. Get clean Spine files back: bones, weighted meshes and animations your developers drop straight into the game.</p>
<div class="row"><a class="btn" href="contact.html">Order an $80 paid test</a><a class="btn ghost" href="#rigs">Inspect the rigs</a></div>
<p class="proof mono">PIXIJS · UNITY · PHASER · GODOT · NDA ON REQUEST · YOUR ART STAYS YOURS</p></div>
<div>{NOC}{SPEC_N}</div>
</div>

<section class="line" id="rigs"><div class="w">
<h2>Not a video. Press "Show bones".</h2>
<p class="soft">Most studios show animation as a video. These are the real rigs, running live in your browser: slow them down, switch the background, and check every bone before you hire us.</p>
<div class="grid3" style="margin-top:28px;align-items:start">
<div>{BOIL}{SPEC_B}</div>
<div class="card"><span class="mono">WHAT A RIG GIVES YOUR GAME</span><h3>Real skeletons, not frame-by-frame art</h3><p class="soft">One drawing, many moves. The same rig plays idle, win and big-win animations, at any size and in portrait or landscape.</p><p class="soft">Add a new move later without redrawing the character.</p><a class="btn ghost" href="rigs.html" style="margin-top:8px">Open the rig lab</a></div>
</div></div></section>

<section class="line"><div class="w">
<h2>What we deliver</h2>
<div class="grid3">
<div class="card"><span class="mono">01 · YOUR ART</span><h3>Rig your drawings</h3><p class="soft">Send layered PSDs or separate PNG parts. We cut, rig and animate them in Spine. Every pixel is your art.</p></div>
<div class="card"><span class="mono">02 · SLOTS</span><h3>Symbol and mascot animation</h3><p class="soft">Rest, landing, win and big-win states for high and low symbols, wild and scatter, plus a hero character to match.</p></div>
<div class="card"><span class="mono">03 · FILES</span><h3>Ready for your engine</h3><p class="soft">The editable .spine project, JSON or binary skeleton, packed atlas, preview videos, and picture sheets for any screen without Spine.</p></div>
</div></div></section>

<section class="line"><div class="w">
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:end;gap:16px"><h2 style="margin:0">Clear starting prices</h2><a href="prices.html" class="mono" style="color:var(--acc)">ALL PACKAGES →</a></div>
<div class="grid3" style="margin-top:28px">
<div class="card pick"><span class="mono">START HERE</span><h3>Paid test</h3><div class="price">$80</div><p class="soft">1 character with an idle, or 2 symbols with rest and win. Delivered in 4 days. Counts toward a full set.</p></div>
<div class="card"><span class="mono">CHARACTER</span><h3>Character, 6 moves</h3><div class="price">$450</div><p class="soft">Rig plus idle and five more animations, such as win, big win and anticipation.</p></div>
<div class="card"><span class="mono">SLOT SET</span><h3>Symbols and mascot</h3><div class="price"><small>from</small> $3,500</div><p class="soft">10 to 12 animated symbols plus one character with 6 moves.</p></div>
</div></div></section>

<section class="line"><div class="w"><h2>From brief to engine in four steps</h2>
<ol class="steps">
<li><h3>Brief and NDA</h3><p class="soft">Send the art and the moves you need. We sign your NDA if you have one.</p></li>
<li><h3>Rig check</h3><p class="soft">You get a private link and inspect the live rig in your browser before animation starts.</p></li>
<li><h3>Animation review</h3><p class="soft">Each move plays on the same link, at full and slow speed. Two rounds of changes included.</p></li>
<li><h3>Final files</h3><p class="soft">Engine-ready exports and the editable project. All rights to the work are yours on final payment.</p></li>
</ol></div></section>

<section class="dark"><div class="w" style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:24px">
<div><h2 style="margin-bottom:10px">Test us on one character first.</h2><p class="soft" style="margin:0">One drawing, $80, 4 days. You keep the files either way.</p></div>
<div class="row" style="margin:0"><a class="btn" href="contact.html">Send a brief</a><a class="btn ghost" href="mailto:{MAIL}">{MAIL}</a></div>
</div></section>
''', rigs=True)

page('rigs.html', 'Live rig lab | BigDee Studio', 'Inspect our Spine 2D rigs live: bones, slow motion and backgrounds, right in the browser.', f'''
<section style="padding-top:clamp(36px,5vw,64px)"><div class="w">
<span class="kick">RIG LAB</span><h1 style="font-size:clamp(36px,4.6vw,56px)">Inspect every bone</h1>
<p class="soft" style="font-size:19px;margin-top:16px">Turn on the bones, slow the animation to a quarter speed, or put the character on a reel-style background to judge how it reads in a slot.</p>
<div class="grid3" style="margin-top:34px;align-items:start;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">
<div>{NOC}{SPEC_N}<h3 style="margin-top:16px">Nocturne Shroud</h3><p class="soft">A floating character: the robe moves on 24 cloth bones that copy real fabric motion, and the eyes blink.</p></div>
<div>{BOIL}{SPEC_B}<h3 style="margin-top:16px">Boilerplate</h3><p class="soft">A grounded character: weight shifts between the feet, both boots stay planted, and the face changes expression.</p></div>
</div>
<p class="soft" style="margin-top:24px">These are our own sample characters. Your project uses your art. Want to test the files in your own engine? <a href="contact.html">Ask for the sample export</a>.</p>
</div></section>
''', rigs=True)

page('prices.html', 'Prices | BigDee Studio', 'Fixed prices for Spine 2D animation: paid test $80, characters from $200, slot symbol sets from $2,000.', f'''
<section style="padding-top:clamp(36px,5vw,64px)"><div class="w">
<span class="kick">PRICES</span><h1 style="font-size:clamp(36px,4.6vw,56px)">Fixed prices, no surprises</h1>
<p class="soft" style="font-size:19px;margin-top:16px">Every job has a fixed price agreed before we start. Start with a small paid test; the fee counts toward any larger job.</p>
<div class="grid3" style="margin-top:34px;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))">
<div class="card pick"><span class="mono">START HERE</span><h3>Paid test</h3><div class="price">$80</div><ul class="tick"><li>1 character: rig and idle</li><li>or 2 symbols: rest and win</li><li>4 days</li><li>Counts toward a full set</li></ul></div>
<div class="card"><span class="mono">CHARACTER</span><h3>Character</h3><div class="price">$200 <small>/ $450</small></div><ul class="tick"><li>Rig plus 3 or 6 moves</li><li>Idle, win, big win, anticipation…</li><li>8 or 14 days</li></ul></div>
<div class="card"><span class="mono">SLOTS</span><h3>Symbol set</h3><div class="price"><small>from</small> $2,000</div><ul class="tick"><li>10 to 12 symbols</li><li>Rest, landing and win</li><li>Wild and scatter included</li></ul></div>
<div class="card"><span class="mono">SLOTS</span><h3>Symbols and mascot</h3><div class="price"><small>from</small> $3,500</div><ul class="tick"><li>A full symbol set</li><li>Plus 1 character with 6 moves</li><li>Matched timing across the set</li></ul></div>
</div>
<div class="card" style="margin-top:22px"><h3>Always included</h3><ul class="tick" style="columns:2;column-gap:32px"><li>Editable .spine project</li><li>JSON or binary skeleton and atlas</li><li>Preview video of every move</li><li>Picture sheets on request</li><li>2 rounds of changes</li><li>Full rights to the work on final payment</li></ul></div>
<h2 style="margin-top:56px">Questions</h2>
<details><summary>How do we pay?</summary><p class="soft">Small jobs are paid upfront. Larger sets are half upfront and half before the final files.</p></details>
<details><summary>What art do you need from us?</summary><p class="soft">Layered PSD files or separate PNG parts, with arms, legs and other moving parts on their own layers. If your art is one flat picture, we can cut it into parts for a small extra fee.</p></details>
<details><summary>Do we need a Spine licence?</summary><p class="soft">Yes. To use Spine files in a game, your studio needs its own licence from Esoteric Software, the makers of Spine. We can also deliver picture sheets for screens that do not use Spine.</p></details>
<details><summary>Which Spine version do you deliver?</summary><p class="soft">Spine 4.2 by default, because some engines cannot read newer files yet. Tell us your version and we match it.</p></details>
</div></section>
''')

page('how.html', 'How we work | BigDee Studio', 'Our Spine 2D pipeline, the files you get, and how we keep your art private.', f'''
<section style="padding-top:clamp(36px,5vw,64px)"><div class="w">
<span class="kick">HOW WE WORK</span><h1 style="font-size:clamp(36px,4.6vw,56px)">Clear steps, files your developers trust</h1>
<ol class="steps" style="margin-top:40px">
<li><h3>Brief</h3><p class="soft">Send the art, the moves you need and your engine. Fixed price within two working days.</p></li>
<li><h3>Rig check</h3><p class="soft">A private browser link shows the live rig with bones on. You approve before animation starts.</p></li>
<li><h3>Animation</h3><p class="soft">Each move appears on the same link. Two rounds of changes are included.</p></li>
<li><h3>Delivery</h3><p class="soft">Final exports, the editable project and preview videos.</p></li>
</ol>
<h2 style="margin-top:72px">What you receive</h2>
<div class="tw"><table><thead><tr><th>FILE</th><th>WHAT IT IS FOR</th></tr></thead><tbody>
<tr><td>.spine project</td><td>The editable source, so your team can change anything later</td></tr>
<tr><td>.json or .skel skeleton</td><td>The animation data your game engine reads</td></tr>
<tr><td>.atlas and PNG pages</td><td>The packed art the skeleton uses</td></tr>
<tr><td>MP4 previews</td><td>Every move as a video, for producers and approvals</td></tr>
<tr><td>Picture sheets</td><td>On request, for any screen that does not use Spine</td></tr>
</tbody></table></div>
<p class="soft" style="margin-top:14px">Works with the Spine runtimes for PixiJS, Unity, Phaser, Godot and other engines.</p>
<h2 style="margin-top:72px">Your art stays yours</h2>
<div class="grid3">
<div class="card"><h3>Private</h3><p class="soft">We never share your files, and we never upload them to any outside tool or service without your written permission.</p></div>
<div class="card"><h3>NDA</h3><p class="soft">Happy to sign your NDA before you send anything.</p></div>
<div class="card"><h3>Rights</h3><p class="soft">You own your artwork, and all rights to the finished animation pass to you on final payment.</p></div>
</div></div></section>
''')

page('contact.html', 'Contact | BigDee Studio', 'Send a brief for Spine 2D animation. Fixed price within two working days.', f'''
<section style="padding-top:clamp(36px,5vw,64px)"><div class="w hero" style="align-items:start;padding:0">
<div><span class="kick">CONTACT</span><h1 style="font-size:clamp(36px,4.6vw,56px)">Send a brief</h1>
<p class="soft" style="font-size:19px;margin-top:16px">Tell us what you need. You get a fixed price within two working days.</p>
<p style="margin-top:28px"><span class="mono soft">EMAIL</span><br><a href="mailto:{MAIL}" style="font:600 24px 'Space Grotesk',sans-serif">{MAIL}</a></p>
<p class="soft">Attach your art or a link to it. Want an NDA first? Say so and send yours.</p></div>
<form class="card" id="brief"><div class="f"><label for="nm">Your name</label><input id="nm" autocomplete="name" required></div>
<div class="f"><label for="co">Studio</label><input id="co" autocomplete="organization"></div>
<div class="f"><label for="need">What do you need?</label><select id="need"><option>$80 paid test</option><option>Rig my drawings</option><option>Slot symbols and mascot</option><option>Character animation</option><option>Not sure yet</option></select></div>
<div class="f"><label for="eng">Engine</label><select id="eng"><option>PixiJS / HTML5</option><option>Unity</option><option>Phaser</option><option>Godot</option><option>Other</option></select></div>
<div class="f"><label for="msg">Moves, deadline, links to art</label><textarea id="msg"></textarea></div>
<label style="display:flex;gap:10px;align-items:center;font-weight:500;margin-bottom:18px"><input type="checkbox" id="nda" style="width:22px;height:22px"> Send us an NDA first</label>
<button class="btn" type="submit" style="width:100%">Open in my email</button><p class="soft" style="font-size:14px;margin:12px 0 0">This opens your email app with the brief filled in. Nothing is stored on this site.</p></form>
</div></section>
<script>{{const f=document.getElementById('brief');f.onsubmit=e=>{{e.preventDefault();const v=id=>document.getElementById(id).value;const b=`Name: ${{v('nm')}}\\nStudio: ${{v('co')}}\\nNeed: ${{v('need')}}\\nEngine: ${{v('eng')}}\\nNDA first: ${{document.getElementById('nda').checked?'yes':'no'}}\\n\\n${{v('msg')}}`;location.href='mailto:{MAIL}?subject='+encodeURIComponent('Brief: '+v('need'))+'&body='+encodeURIComponent(b)}}}}</script>
''')

priv = open('../privacy_src.html', encoding='utf-8').read()
body = priv[priv.index('<h1>'):priv.index('</main>')].replace('<p><a href="index.html">Back to the studio page</a></p>', '')
page('privacy.html', 'Privacy | BigDee Studio', 'How BigDee Studio handles your data and files.', f'<section style="padding-top:clamp(36px,5vw,64px)"><div class="w" style="max-width:760px">{body}</div></section>')
print('built')
