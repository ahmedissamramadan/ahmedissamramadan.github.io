#!/usr/bin/env python3
# Remove the currency toggle from /services/: it no longer changes anything
# because the page now carries a single EGP price.
import subprocess, sys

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

TOGGLE = '''        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button class="pill-btn ${be==="egp"?"active":""}" data-currency="egp" type="button">${e?"\u0645\u0635\u0631 (\u062c.\u0645)":"Egypt (EGP)"}</button>
          <button class="pill-btn ${be==="usd"?"active":""}" data-currency="usd" type="button">${e?"\u0627\u0644\u062e\u0644\u064a\u062c \u0648\u0627\u0644\u062a\u0635\u062f\u064a\u0631 (USD)":"GCC & Export (USD)"}</button>
        </div>
'''

def fix():
    s = rd(JS)
    n = s.count(TOGGLE)
    if n != 1:
        raise SystemExit('FAIL toggle block count %d' % n)
    s = s.replace(TOGGLE, '')
    wr(JS, s)
    commit('Services page: remove the currency toggle, which no longer changes anything now that the page carries one EGP price')

if __name__ == '__main__':
    fix()
    print('OK')
