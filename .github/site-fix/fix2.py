#!/usr/bin/env python3
# Make /services/ state the single offer (15,000 EGP, 10 working days, 30 days support,
# optional 2,000/month after), matching site-clean-preview, and remove every other price.
import re, subprocess, sys

JS = 'art-assets/index-CxI_mjMk.js'

def rd(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()

def wr(p, s):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)

def commit(msg):
    subprocess.run(['git', 'add', '-A'], check=True)
    if subprocess.run(['git', 'diff', '--cached', '--quiet']).returncode == 0:
        print('nothing to commit: ' + msg)
        return
    subprocess.run(['git', '-c', 'user.name=github-actions[bot]',
                    '-c', 'user.email=41898282+github-actions[bot]@users.noreply.github.com',
                    'commit', '-m', msg], check=True)
    print('committed: ' + msg)

def cut(s, start_marker, end_marker, label):
    if s.count(start_marker) != 1:
        raise SystemExit('FAIL %s start %d' % (label, s.count(start_marker)))
    if s.count(end_marker) != 1:
        raise SystemExit('FAIL %s end %d' % (label, s.count(end_marker)))
    i = s.find(start_marker)
    j = s.find(end_marker)
    if j < i:
        raise SystemExit('FAIL %s order' % label)
    return s[:i], s[j:]

OFFER = '''      <!-- Single offer -->
      <div id="whatsapp-system" style="margin-bottom:44px;">
        <span class="section-kicker">${e?"سعر واحد، مكتوب هنا":"ONE PRICE, WRITTEN HERE"}</span>
        <h2 class="section-title" style="margin-bottom:6px;">${e?"نظام الرد والمتابعة على واتساب":"The WhatsApp reply and follow-up system"}</h2>
        <p style="font-size:0.88rem;color:var(--muted);margin-bottom:18px;">${e?"مفيش باكدجات، ومفيش سعر تاني على الموقع.":"No packages, and no other price on the site."}</p>
        <div class="offer-card offer-featured">
          <div class="offer-price">${e?"15,000 جنيه مصري":"EGP 15,000"}</div>
          <p style="font-size:0.88rem;color:var(--muted);margin:0 0 14px;">${e?"مرة واحدة · تسليم 10 أيام عمل · دعم 30 يوم بعد التسليم":"Once · delivered in 10 working days · 30 days of support included"}</p>
          <ul class="offer-list">
            ${(e?["بوت رد على واتساب مكتوب بصوتك","سجل العملاء في شيت مربوط بالنظام","تنبيهات وقائمة متابعة","التوثيق والكود بعد آخر قسط","2,000 جنيه شهريًا اختياري بعد أول 30 يوم"]:["A WhatsApp reply bot written in your voice","A customer log in a sheet wired to the system","Alerts and a follow-up list","Documentation and the code after the last instalment","Optional EGP 2,000/month after the first 30 days"]).map(a=>`<li><span>•</span><span>${a}</span></li>`).join("")}
          </ul>
          <div style="margin-top:18px;display:flex;gap:10px;flex-wrap:wrap;">
            <a href="https://wa.me/201008547934" target="_blank" rel="noopener" class="pill-btn active">${e?"كلّمني على واتساب":"Message me on WhatsApp"}</a>
            <a href="/whatsapp-lead-bot/" target="_blank" rel="noopener" class="pill-btn">${e?"جرّب الديمو ←":"Try the demo →"}</a>
          </div>
        </div>
        <div class="about-card" style="margin-top:16px;">
          <h3 style="font-size:1.05rem;font-weight:700;margin-bottom:8px;">${e?"أعمال أكبر، بالاتفاق":"Larger work, by agreement"}</h3>
          <p style="font-size:0.88rem;color:var(--muted);margin:0;">${e?"لو محتاج أكتر من نظام رد: لوحة تحكم، ربط أكتر من قناة (واتساب + ماسنجر + إيميل)، أو نظام مخصص لشغل معيّن. بنكتب النطاق والسعر في مكالمة قبل أي شغل.":"If you need more than a reply system: a dashboard, more than one channel (WhatsApp, Messenger, email), or something custom. Scope and price are written in a call before any work."}</p>
        </div>
      </div>

'''

def fix():
    s = rd(JS)
    o = s

    # 1. hero copy: no more ladder talk
    s = s.replace(
        '<span class="section-kicker">01 · ${e?"تحوّل الأعمال ومنظومة Growth OS":"ABTI & GROWTH OS ENGINE"}</span>',
        '<span class="section-kicker">01 · ${e?"الخدمة والسعر":"SERVICE & PRICE"}</span>')
    s = s.replace(
        '${e?"بنينا سُلّماً واحداً واضحاً للشركات المتوسطة والمصانع وشركات التشطيبات في مصر والخليج، وبيبدأ من المشكلة التجارية مش من الأداة.":"One clear ladder built for factories, finishing firms and SMEs in Egypt and the Gulf, and it starts from the commercial bottleneck, not the tool."}',
        '${e?"حاجة واحدة بعملها كويس، بسعر واحد. تحت كل تفصيلة: إيه اللي داخل في الشغل، وإيه اللي مش داخل، وإيه اللي بيحصل في العشرة أيام.":"One thing I do well, at one price. Below: what is included, what is not, and what happens in the ten days."}')

    # 2. drop the four-step price ladder
    a, b = cut(s, '      <!-- Unified 4-Step Service Ladder -->', '      <!-- WhatsApp Lead System -->', 'ladder')
    s = a + b

    # 3. the WhatsApp block becomes the single offer
    a, b = cut(s, '      <!-- WhatsApp Lead System -->', '      <!-- 6-Phase ABTI Execution Framework -->', 'offer')
    s = a + OFFER + b

    # 4. the home page preview of the same ladder
    a, b = cut(s, '      <!-- 02 · Solutions Ladder Preview -->', '      <!-- 03 · Verified Proof & Client Systems -->', 'home-ladder')
    s = a + b

    if s == o:
        raise SystemExit('FAIL no change made')
    wr(JS, s)

    # no stale prices left anywhere
    for bad in ['40,000', '10,000', '20,000', 'price_egp_label', 'servicesOffers']:
        left = s.count(bad)
        if left:
            print('note: %s still appears %d time(s)' % (bad, left))

    commit('Services page: one offer only, 15,000 EGP once with 10-day delivery and 30 days of support, optional 2,000/month after; remove the price ladder and its home page preview')

if __name__ == '__main__':
    fix()
    print('OK')
