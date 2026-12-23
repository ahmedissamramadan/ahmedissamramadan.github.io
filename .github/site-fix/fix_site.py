#!/usr/bin/env python3
# Repairs for ahmedissamramadan.github.io, run from the repo root.
# Each fix is committed separately by the workflow that calls this script.
import os, re, subprocess, sys, glob

JS  = 'art-assets/index-CxI_mjMk.js'
CSS = 'art-assets/index-vfcb3M4J.css'

def rd(p):
    with open(p, encoding='utf-8', newline='') as f:
        return f.read()

def wr(p, s):
    with open(p, 'w', encoding='utf-8', newline='') as f:
        f.write(s)

def sub_once(s, old, new, label):
    n = s.count(old)
    if n != 1:
        raise SystemExit('FAIL %s: expected 1 occurrence, found %d' % (label, n))
    return s.replace(old, new)

def commit(msg):
    subprocess.run(['git', 'add', '-A'], check=True)
    subprocess.run(['git', '-c', 'user.name=github-actions[bot]',
                    '-c', 'user.email=41898282+github-actions[bot]@users.noreply.github.com',
                    'commit', '-m', msg], check=True)
    print('committed: ' + msg)

# ---------------------------------------------------------------- fix 1: /lab
def fix1():
    s = rd(JS)
    # desktop header nav link
    old = '<a href="${I("/lab")}" data-nav="/lab" class="nav-link ${t==="game"?"active":""}">${R("navLab")}</a>'
    if s.count(old) != 1:
        raise SystemExit('FAIL fix1 desktop nav: %d' % s.count(old))
    s = re.sub(r'\n[ \t]*' + re.escape(old) + r'[ \t]*(?=\n)', '', s)
    # mobile bottom nav item
    old2 = ',{route:"/lab",active:t==="game",icon:"039_agents.svg",ar:"المختبر",en:"Lab"}'
    if s.count(old2) != 1:
        raise SystemExit('FAIL fix1 mobile nav: %d' % s.count(old2))
    s = s.replace(old2, '')
    # home page lab banner section
    start_marker = '      <!-- 07 \u00b7 Interactive Lab Banner -->'
    end_marker = '\n      ${dl()}'
    i = s.find(start_marker)
    if i == -1:
        raise SystemExit('FAIL fix1 banner start not found')
    if s.count(end_marker) != 1:
        raise SystemExit('FAIL fix1 banner end marker count %d' % s.count(end_marker))
    j = s.find(end_marker, i)
    if j == -1:
        raise SystemExit('FAIL fix1 banner end not found')
    s = s[:i] + s[j+1:]
    wr(JS, s)

    # static pages: drop the /lab nav links
    removed = 0
    for p in glob.glob('**/*.html', recursive=True):
        t = rd(p)
        o = t
        t = re.sub(r'\n[ \t]*<a class="nav-link" href="/lab/">\u0627\u0644\u0645\u062e\u062a\u0628\u0631</a>[ \t]*(?=\n)', '', t)
        t = re.sub(r'\n[ \t]*<a href="/en/lab/" class="nav-link">Lab</a>[ \t]*(?=\n)', '', t)
        t = re.sub(r'\n[ \t]*<a class="nav-link" href="/en/lab/">Lab</a>[ \t]*(?=\n)', '', t)
        t = re.sub(r'\n[ \t]*<a href="/lab" class="nav-link">\u0627\u0644\u0645\u062e\u062a\u0628\u0631</a>[ \t]*(?=\n)', '', t)
        t = re.sub(r'\n[ \t]*<a href="/en/lab" class="nav-link">Lab</a>[ \t]*(?=\n)', '', t)
        if t != o:
            wr(p, t)
            removed += 1
    print('fix1: nav link removed from %d static pages' % removed)

    # work / en-work case study card: it claimed the lab runs on the site
    ar_old = ('<p><b>\u0627\u0644\u062d\u0644:</b> \u0644\u0639\u0628\u0629 \u00ab\u0625\u0646\u0633\u0627\u0646 \u0623\u0645 '
              '\u0622\u0644\u0629\u061f\u00bb \u0641\u064a 10 \u062c\u0648\u0644\u0627\u062a\u060c \u0648\u0641\u062d\u0635 '
              '\u062c\u0627\u0647\u0632\u064a\u0629 \u0634\u0631\u0643\u062a\u0643 \u0644\u0644\u0623\u062a\u0645\u062a\u0629 '
              '\u0641\u064a \u062f\u0642\u064a\u0642\u062a\u064a\u0646. \u0627\u0644\u0627\u062a\u0646\u064a\u0646 '
              '\u0634\u063a\u0627\u0644\u064a\u0646 \u0639\u0644\u0649 \u0627\u0644\u0645\u0648\u0642\u0639.</p>')
    ar_new = ar_old.replace(' \u0627\u0644\u0627\u062a\u0646\u064a\u0646 \u0634\u063a\u0627\u0644\u064a\u0646 \u0639\u0644\u0649 \u0627\u0644\u0645\u0648\u0642\u0639.', '')
    for p in ['work/index.html', 'en/work/index.html']:
        t = rd(p)
        t2 = t
        t2 = re.sub(r'\n[ \t]*<a class="link-chip" href="https://ahmedissamramadan\.github\.io/lab/"[^>]*>[^<]*</a>', '', t2)
        if t2 == t:
            raise SystemExit('FAIL fix1 work chip not found in ' + p)
        if p == 'work/index.html':
            if t2.count(ar_old) != 1:
                raise SystemExit('FAIL fix1 work claim not found')
            t2 = t2.replace(ar_old, ar_new)
        else:
            en_old = ' Both run on the site.'
            if t2.count(en_old) != 1:
                raise SystemExit('FAIL fix1 en work claim not found')
            t2 = t2.replace(en_old, '')
        wr(p, t2)
    print('fix1: work case study link and claim removed')

    # sitemap
    sm = rd('sitemap.xml')
    sm2 = re.sub(r'\n?[ \t]*<loc>https://ahmedissamramadan\.github\.io/lab/</loc>', '', sm)
    if sm2 == sm:
        raise SystemExit('FAIL fix1 sitemap lab entry not found')
    wr('sitemap.xml', sm2)

    # the two lab entry pages become redirects instead of a permanent spinner
    stub_ar = '''<!DOCTYPE html>
<html lang="ar" dir="rtl" data-theme="obsidian">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>\u0627\u0644\u0645\u062e\u062a\u0628\u0631 \u0627\u0644\u062a\u0641\u0627\u0639\u0644\u064a \u062a\u0645 \u0625\u064a\u0642\u0627\u0641\u0647 \u00b7 Artelligence</title>
<meta name="robots" content="noindex" />
<meta http-equiv="refresh" content="0; url=/services/" />
<link rel="canonical" href="https://ahmedissamramadan.github.io/services/" />
<style>body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:#0B0B0B;color:#E8E2D8;margin:0;padding:64px 24px;text-align:center;line-height:1.7}a{color:#E8B24A}</style>
</head>
<body>
<p>\u0627\u0644\u0645\u062e\u062a\u0628\u0631 \u0627\u0644\u062a\u0641\u0627\u0639\u0644\u064a \u062a\u0645 \u0625\u064a\u0642\u0627\u0641\u0647. \u0628\u0646\u0646\u0642\u0644\u0643 \u0644\u0635\u0641\u062d\u0629 \u0627\u0644\u062e\u062f\u0645\u0627\u062a.</p>
<p><a href="/services/">\u0627\u0636\u063a\u0637 \u0647\u0646\u0627 \u0644\u0648 \u0645\u0627 \u0627\u062a\u0646\u0642\u0644\u062a\u0634 \u062a\u0644\u0642\u0627\u0626\u064a\u0627\u064b</a></p>
</body>
</html>
'''
    stub_en = '''<!DOCTYPE html>
<html lang="en" dir="ltr" data-theme="obsidian">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Interactive Lab retired \u00b7 Artelligence</title>
<meta name="robots" content="noindex" />
<meta http-equiv="refresh" content="0; url=/en/solutions/" />
<link rel="canonical" href="https://ahmedissamramadan.github.io/en/solutions/" />
<style>body{font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:#0B0B0B;color:#E8E2D8;margin:0;padding:64px 24px;text-align:center;line-height:1.7}a{color:#E8B24A}</style>
</head>
<body>
<p>The interactive lab has been retired. Taking you to the solutions page.</p>
<p><a href="/en/solutions/">Open it manually</a></p>
</body>
</html>
'''
    wr('lab/index.html', stub_ar)
    wr('en/lab/index.html', stub_en)

    # bottom nav loses one item, so the grid loses one column
    c = rd(CSS)
    c = sub_once(c, 'grid-template-columns:repeat(6,1fr)', 'grid-template-columns:repeat(5,1fr)', 'fix1 css cols a')
    c = sub_once(c, '.mobile-bottom-nav { grid-template-columns: repeat(6, minmax(0, 1fr)); }',
                 '.mobile-bottom-nav { grid-template-columns: repeat(5, minmax(0, 1fr)); }', 'fix1 css cols b')
    wr(CSS, c)
    commit('Retire the broken /lab page: remove it from nav, home banner, sitemap and the work case study, and redirect the URL')

# --------------------------------------------- fix 2: unsourced numbers on services
def fix2():
    s = rd(JS)
    old = ('${e?"73% \u0645\u0646 \u0645\u0634\u0627\u0631\u064a\u0639 \u0627\u0644\u0630\u0643\u0627\u0621 '
           '\u0627\u0644\u0627\u0635\u0637\u0646\u0627\u0639\u064a \u062a\u0641\u0634\u0644 \u0644\u0623\u0646\u0647\u0627 '
           '\u062a\u0628\u062f\u0623 \u0628\u0627\u0644\u0623\u062f\u0627\u0629 \u0644\u0627 '
           '\u0628\u0627\u0644\u0645\u0634\u0643\u0644\u0629 \u0627\u0644\u062a\u062c\u0627\u0631\u064a\u0629. '
           '\u0628\u0646\u064a\u0646\u0627 \u0633\u064f\u0644\u0651\u0645\u0627\u064b \u0648\u0627\u062d\u062f\u0627\u064b '
           '\u0648\u0627\u0636\u062d\u0627\u064b \u0644\u0644\u0634\u0631\u0643\u0627\u062a '
           '\u0627\u0644\u0645\u062a\u0648\u0633\u0637\u0629 \u0648\u0627\u0644\u0645\u0635\u0627\u0646\u0639 '
           '\u0648\u0634\u0631\u0643\u0627\u062a \u0627\u0644\u062a\u0634\u0637\u064a\u0628\u0627\u062a \u0641\u064a '
           '\u0645\u0635\u0631 \u0648\u0627\u0644\u062e\u0644\u064a\u062c.":"73% of AI initiatives fail because '
           'they start with tools instead of commercial bottlenecks. One clear 4-step ladder built for factories, '
           'finishing firms, and SMEs in Egypt & GCC."}')
    new = ('${e?"\u0628\u0646\u064a\u0646\u0627 \u0633\u064f\u0644\u0651\u0645\u0627\u064b \u0648\u0627\u062d\u062f\u0627\u064b '
           '\u0648\u0627\u0636\u062d\u0627\u064b \u0644\u0644\u0634\u0631\u0643\u0627\u062a '
           '\u0627\u0644\u0645\u062a\u0648\u0633\u0637\u0629 \u0648\u0627\u0644\u0645\u0635\u0627\u0646\u0639 '
           '\u0648\u0634\u0631\u0643\u0627\u062a \u0627\u0644\u062a\u0634\u0637\u064a\u0628\u0627\u062a \u0641\u064a '
           '\u0645\u0635\u0631 \u0648\u0627\u0644\u062e\u0644\u064a\u062c\u060c \u0648\u0628\u064a\u0628\u062f\u0623 '
           '\u0645\u0646 \u0627\u0644\u0645\u0634\u0643\u0644\u0629 \u0627\u0644\u062a\u062c\u0627\u0631\u064a\u0629 '
           '\u0645\u0634 \u0645\u0646 \u0627\u0644\u0623\u062f\u0627\u0629.":"One clear ladder built for factories, '
           'finishing firms and SMEs in Egypt and the Gulf, and it starts from the commercial bottleneck, not the '
           'tool."}')
    s = sub_once(s, old, new, 'fix2 73 percent claim')

    # drop the revenue calculator card; keep the teardown form
    start_marker = '<div class="about-card" style="display:flex;flex-direction:column;justify-content:space-between;">'
    end_marker = '<!-- 2-Minute Teardown Request Engine -->'
    if s.count(start_marker) != 1:
        raise SystemExit('FAIL fix2 calc start %d' % s.count(start_marker))
    if s.count(end_marker) != 1:
        raise SystemExit('FAIL fix2 calc end %d' % s.count(end_marker))
    i = s.find(start_marker)
    j = s.find(end_marker)
    if j < i:
        raise SystemExit('FAIL fix2 markers out of order')
    s = s[:i] + s[j:]
    s = sub_once(s, '<!-- Interactive Lost-Lead Calculator + Free 2-Min Teardown Form -->',
                 '<!-- Free 2-Min Teardown Form -->', 'fix2 comment')
    s = sub_once(s, 'id="teardown-box" class="contact-grid" style="margin-bottom:44px;align-items:stretch;"',
                 'id="teardown-box" class="contact-grid" style="margin-bottom:44px;align-items:stretch;grid-template-columns:1fr;"',
                 'fix2 grid')
    wr(JS, s)
    commit('Services page: remove the unsourced 73% failure statistic and the revenue-leak calculator')

# ------------------------------------- fix 3: mobile caption hidden behind bottom nav
def fix3():
    c = rd(CSS)
    add = '''
/* ==== Fix pass (Dec 2026): fixed bottom nav must not cover page content ==== */
@media (max-width: 960px) {
  body { padding-bottom: calc(72px + env(safe-area-inset-bottom, 8px)); }
}
@media (max-width: 640px) {
  .hero { padding-top: 40px; }
  .hero-sub { margin-bottom: 18px; }
  .hero-cta-row { margin-bottom: 16px; }
  .hero-portrait-frame { width: 168px; }
  .hero-portrait-card { gap: 6px; }
}
'''
    if 'fixed bottom nav must not cover page content' in c:
        raise SystemExit('FAIL fix3 already applied')
    wr(CSS, c.rstrip('\n') + '\n' + add)
    commit('Home hero on mobile: keep the portrait caption clear of the fixed bottom nav, and reserve space for the nav at the end of every page')

if __name__ == '__main__':
    which = sys.argv[1:] or ['1', '2', '3']
    for w in which:
        {'1': fix1, '2': fix2, '3': fix3}[w]()
    print('OK')
