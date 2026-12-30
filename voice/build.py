# Builds voice/voice.html from voice/docs/voice.md, microcopy.md and critique.md.
# Run it after any change to those files: python3 voice/build.py
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import re,html
C=open('voice/docs/critique.md',encoding='utf8').read(); V=open('voice/docs/voice.md',encoding='utf8').read(); M=open('voice/docs/microcopy.md',encoding='utf8').read()
def il(t):
    t=html.escape(t,quote=False).replace('\\|','|')
    t=re.sub(r'`([^`]+)`',r'<code>\1</code>',t); t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t)
    return t
def cap(t): return t[:1].upper()+t[1:]
def table(ls,cls=''):
    R=[re.split(r'(?<!\\)\|',l.strip()[1:-1]) for l in ls]; H=[c.strip() for c in R[0]]
    o=['<div class="tw" role="region" aria-label="Table" tabindex="0"><table'+(f' class="{cls}"' if cls else '')+'><thead><tr>'+''.join(f'<th>{il(h)}</th>' for h in H)+'</tr></thead><tbody>']
    neg={i for i,h in enumerate(H) if h in('We do not write','Not this','As it was','Not allowed','Was')}
    pos={i for i,h in enumerate(H) if h in('We write','Example','This','As it should be','How it sounds','Became')}
    for r in R[2:]:
        assert len(r)==len(H),r
        k=' class="strongest"' if 'The strongest evidence' in r[0] else ''
        o.append(f'<tr{k}>'+''.join(f'<td{" class=neg" if i in neg else " class=pos" if i in pos else ""}>{il(c.strip())}</td>' for i,c in enumerate(r))+'</tr>')
    return '\n'.join(o+['</tbody></table></div>'])
def md(t,cls=''):
    o=[];ls=t.strip().split('\n');i=0
    while i<len(ls):
        l=ls[i]
        if not l.strip() or l.strip()=='---': i+=1;continue
        if l.startswith('|'):
            j=i
            while j<len(ls) and ls[j].startswith('|'): j+=1
            o.append(table(ls[i:j],cls)); i=j; continue
        m=re.match(r'(#{3,4}) (.*)',l)
        if m: o.append(f'<h3>{il(m[2])}</h3>'); i+=1; continue
        m=re.match(r'(\d+\.|-) ',l)
        if m:
            tag='ul' if m[1]=='-' else 'ol';o.append(f'<{tag}>')
            while i<len(ls) and re.match(r'(\d+\.|-) ',ls[i]): o.append('<li>'+il(re.sub(r'^(\d+\.|-) ','',ls[i]))+'</li>'); i+=1
            o.append(f'</{tag}>'); continue
        o.append(f'<p>{il(l)}</p>'); i+=1
    return '\n'.join(o)
def sec(src,t):
    m=re.search(r'^## '+re.escape(t)+r'\n(.*?)(?=^## |\Z)',src,re.S|re.M); assert m,t; return m[1]
# principles as cards
cards=[]
for m in re.finditer(r'^### Principle (\d)\. (.+?)\n(.*?)(?=^### |\Z)',sec(V,'Principles'),re.S|re.M):
    b=re.sub(r'\n---\s*$','',m[3].strip()); f=dict(re.findall(r'\*\*(Rule|Example|Counter-example|Why):\*\* (.+)',b)); assert len(f)==4,m[2]
    rest=re.split(r'\*\*Why:\*\* .+',b)[1].strip()
    cards.append(f'''<article class="principle">
<p class="p-id">Principle {m[1]}</p>
<h3>{il(m[2])}</h3>
<p class="p-rule">{cap(il(f["Rule"]))}</p>
<div class="pair"><div class="yes"><span>We write</span><p>{il(f["Example"])}</p></div><div class="no"><span>We do not write</span><p>{il(f["Counter-example"])}</p></div></div>
<p class="p-why"><strong>Why.</strong> {cap(il(f["Why"]))}</p>
{md(rest) if rest else ""}
</article>''')
assert len(cards)==4
def grp(title,body,op=False): 
    n=len([l for l in body.split('\n') if l.startswith('| ')])-2*len(re.findall(r'(?m)^[|] ---',body))
    return f'<details class="inv"{" open" if op else ""}><summary>{title}<span>{n}</span></summary>\n{md(body,"strings") if len(re.findall(r"(?m)^[|] ---",body))>1 else table([l for l in body.strip().split(chr(10)) if l.startswith("|")],"strings")}\n</details>'
scr=[(a,b) for a,b in re.findall(r'^### (.+?)\n(.*?)(?=^### |\Z)',sec(M,'By screen'),re.S|re.M)]
S=lambda n,i,t,b:f'''
  <section id="{i}">
    <div class="sec-head"><span class="sec-num">{n:02d}</span><h2>{t}</h2></div>
{b}
  </section>
'''
ST=[('ordinary','Ordinary'),('loading','Loading'),('source-down','Source is down'),('empty','The query returned nothing'),('definition-changed','Definition changed'),('down-and-changed','Source is down and definition changed'),('empty-and-changed','Returned nothing and definition changed'),('owner-only','Only the owner is shown'),('analyst','Signed in as the analyst')]
fig=lambda k,w,x:f'<figure><figcaption>{"Was" if x=="before" else "Became"}</figcaption><a href="screens/card-{k}-{w}-{x}.png"><img loading="lazy" src="screens/card-{k}-{w}-{x}.png" alt="{dict(ST)[k]}, {w} pixels wide, {x} the rewrite"></a></figure>'
sample='<p>The reference screen and its eight states, before and after stage 05. The shots predate the repair round of 2026-12-24, so the current screens carry a few newer lines. Everywhere else only the text changed. One line was added on the screen that shows only the owner: the reason there is no number.</p>\n'+'\n'.join(f'<h3>{t}</h3>\n<p class="src">{"This screen left the MVP on 2026-12-24" if k=="owner-only" else f'<a href="../wireframes/number-card{"" if k=="ordinary" else "-"+k}.html">Open the screen</a>'}</p>\n<div class="shots">{fig(k,360,"before")}{fig(k,360,"after")}</div>\n<details class="inv"><summary>On a wide screen</summary><div class="shots wide">{fig(k,1280,"before")}{fig(k,1280,"after")}</div></details>' for k,t in ST)+'\n<h3>String by string</h3>\n'+md(re.search(r'^### The number card\n(.*?)(?=^### )',M,re.S|re.M)[1])
body=''.join([
S(1,'principles','Principles','\n'.join(cards)),
S(2,'tone','Tone by phase',md(sec(V,'Tone by phase'),'phases')+'\n<h3>Conflicts, named and settled</h3>\n'+md(sec(V,'Conflicts, named and settled'))),
S(3,'vocabulary','Vocabulary',md(sec(V,'Vocabulary'))),
S(4,'banned','Banned',md(sec(V,'Banned'))),
S(5,'microcopy','Microcopy',md(sec(V,'Microcopy'))),
S(6,'sample','The sample: number card',sample),
S(7,'strings','Every string',md(M.split('## Numbers')[0].split('# Microcopy\n')[1])+'\n<h3>Numbers</h3>\n'+md(sec(M,'Numbers'))+'\n<h3>Where the screens disagree with themselves</h3>\n'+md(sec(M,'Where the screens disagree with themselves'))+'\n<h3>Strings that are wrong on their own</h3>\n'+md(sec(M,'Strings that are wrong on their own'))+'\n<h3>Coverage</h3>\n'+md(sec(M,'Coverage'))+'\n<h3>Global</h3>\n'+grp('Shared by many screens',sec(M,'Global'))+'\n<h3>By screen</h3>\n'+'\n'.join(grp(a,b) for a,b in scr)),
S(8,'changes','Was to became','<p>The critique of the rewritten text, by class. The full log is <code>voice/docs/critique.md</code>.</p>\n'+md(sec(C,'Summary by class'))+'''
<h3>A string that breaks the layout</h3>
<p>In a table of strings it looks fine. On a wide screen the two words wrapped inside the button. The first shorter version, "Cancel invite", wrapped as well.</p>
<div class="shots wide"><figure><figcaption>Was</figcaption><img loading="lazy" src="screens/invite-1280-before.png" alt="The list of people: the button Cancel invitation wraps to two lines"></figure><figure><figcaption>Became</figcaption><img loading="lazy" src="screens/invite-1280-after.png" alt="The same list: the button Cancel fits on one line"></figure></div>
'''+'<h3>Every finding</h3>\n'+md(sec(C,'The findings'))+(('\n<h3>The second pass</h3>\n'+md(sec(C,'The second pass'))) if '## The second pass' in C else '')+'\n<h3>The stage contract, line by line</h3>\n'+md(sec(C,'The stage contract, line by line')))])
J=open('research/jtbd.html',encoding='utf8').read(); icon=re.search(r'<link rel="icon".*?>',J)[0]
page=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Voice - Plumb</title>
<meta name="description" content="How Plumb speaks: four principles, tone by phase, one word per thing, what is never written, and the rules for every button and state.">
{icon}
<link rel="stylesheet" href="../_nav.css">
<link rel="stylesheet" href="../research/_page.css">
<style>
  /* page-local only: the principle card, the yes and no colours of a pair, and the string inventory */
  .principle{{ border:1px solid var(--rule); background:#fff; padding:20px; margin:0 0 18px; }}
  .principle h3{{ font-size:1.35rem; margin:0 0 8px; }}
  .p-id, .pair span{{ font-family:var(--sans); font-size:12px; color:var(--muted); margin:0 0 6px; display:block; }}
  .p-rule{{ font-size:1.06rem; }}
  .pair{{ display:grid; gap:12px; margin:0 0 16px; max-width:var(--measure); }}
  @media (min-width:700px){{ .pair{{ grid-template-columns:1fr 1fr; }} }}
  .pair > div{{ padding:14px 16px; border:1px solid var(--rule); }}
  .pair p{{ margin:0; }}
  .pair .yes{{ border-color:var(--accent); }}
  .pair .yes span{{ color:var(--accent); }}
  .pair .no{{ background:var(--panel); }}
  .pair .no span{{ color:var(--down); }}
  .pair .no p{{ text-decoration:line-through; text-decoration-color:var(--down); text-decoration-thickness:1px; }}
  .p-why, .principle > p:last-child{{ font-size:.95rem; }}
  .principle > p:last-child{{ margin-bottom:0; }}
  td.pos{{ color:var(--accent); }}
  td.neg{{ color:var(--down); }}
  table{{ min-width:640px; }}
  table.phases{{ min-width:860px; }}
  tr.strongest td{{ background:#fbf9f4; }}
  tr.strongest td:first-child{{ color:var(--stale); }}
  .shots{{ display:grid; grid-template-columns:1fr 1fr; gap:12px; max-width:720px; margin:0 0 12px; align-items:start; }}
  .shots.wide{{ grid-template-columns:1fr; max-width:none; padding-bottom:16px; }}
  .shots figure{{ margin:0; }}
  .shots img{{ display:block; width:100%; height:auto; border:1px solid var(--rule); }}
  .shots figcaption{{ font-family:var(--sans); font-size:13px; color:var(--muted); margin-bottom:6px; }}
  .inv{{ border-bottom:1px solid var(--rule); }}
  .inv > summary{{ font-family:var(--sans); font-size:15px; min-height:44px; display:flex; align-items:center; gap:10px; cursor:pointer; }}
  .inv > summary::before{{ content:'+'; width:1em; color:var(--muted); }}
  .inv[open] > summary::before{{ content:'\\2212'; }}
  .inv > summary span{{ margin-left:auto; color:var(--muted); font-variant-numeric:tabular-nums; }}
  .strings td:nth-child(2){{ min-width:240px; overflow-wrap:anywhere; }}
</style>
</head>
<body>
<div class="shell">
  <details class="nav-shell" id="navshell" open>
    <summary>Contents</summary>
    <aside id="sidebar"></aside>
  </details>
  <main class="main">

  <header class="masthead">
    <p class="kicker">Plumb &middot; Stage 05 &middot; Voice</p>
    <h1>A colleague who hands over a number together with its papers</h1>
    <p class="standfirst lede">They say what it counts, where it came from, when, and who stands behind it. Then they stop. They do not sell the number, do not vouch for it and do not apologise for it.</p>
    <div class="dateline">
      <span>Assembled 2026-12-24</span>
      <span>53 pages rewritten at stage 05, 69 after the repair round</span>
      <span>Source: <code>voice/docs/voice.md</code> and <code>voice/docs/microcopy.md</code></span>
    </div>
  </header>

  <div class="pull"><span class="label">What this voice does not rest on</span><p>No reader has ever been interviewed. The rules come from the reader's situation, from the market and from the product, not from how readers talk. There was no brand voice before this one, so there is nothing to reconcile it with.</p></div>
{body}
  <footer class="page">
    <p>Plumb, stage 05 of 13. The market language behind these rules is on the <a href="../research/research.html#language">research page</a>, and the screens they apply to are in the <a href="../wireframes/overview.html">wireframes</a>.</p>
  </footer>

  </main>
</div>

<script>
  (function(){{
    var mq = window.matchMedia('(min-width:900px)'), el = document.getElementById('navshell');
    var sync = function(){{ el.open = mq.matches; }};
    sync();
    mq.addEventListener ? mq.addEventListener('change', sync) : mq.addListener(sync);
  }})();
  window.NAV_BASE = '../';
  window.NAV_SECTIONS = [
    {{ id:'principles', label:'Principles' }},
    {{ id:'tone',       label:'Tone by phase' }},
    {{ id:'vocabulary', label:'Vocabulary' }},
    {{ id:'banned',     label:'Banned' }},
    {{ id:'microcopy',  label:'Microcopy' }},
    {{ id:'sample',     label:'The sample' }},
    {{ id:'strings',    label:'Every string' }},
    {{ id:'changes',    label:'Was to became' }}
  ];
</script>
<script src="../_nav.js"></script>
</body>
</html>
'''
assert '—' not in page, 'voice: a long dash. A comma, a full stop or a short dash with spaces'
assert '**' not in re.sub(r'<script.*?</script>','',page,flags=re.S) and '](' not in page
open('voice/voice.html','w',encoding='utf8').write(page); print(len(page),len(scr))
