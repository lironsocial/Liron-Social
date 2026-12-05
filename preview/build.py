import re, urllib.parse
src=open('/home/claude/liron-social/index.html',encoding='utf-8').read()
s=src
def rep(o,n,c=1):
    global s
    assert s.count(o)==c,(o[:80],s.count(o)); s=s.replace(o,n)
WA='https://wa.me/972524093322?text='
def wa(msg): return WA+urllib.parse.quote(msg)
# base + noindex, drop analytics
rep('<meta charset="utf-8">','<meta charset="utf-8">\n<base href="../">\n<meta name="robots" content="noindex">')
s=re.sub(r'<script data-goatcounter[^<]*</script>\n?','',s)
# all whatsapp links get prefilled text
s=s.replace('href="https://wa.me/972524093322"','href="'+wa('היי לירון, הגעתי מהאתר שלך ואשמח לשמוע עוד 🙂')+'"')

# --- sections split & reorder ---
def cut(start_marker,end_marker='    </section>\n'):
    global s
    a=s.index(start_marker); b=s.index(end_marker,a)+len(end_marker)
    block=s[a:b]; s=s[:a]+s[b:]; return block
about=cut('    <!-- 02 ABOUT -->')
services=cut('    <!-- 03 WHAT I DO -->')
projects=cut('    <!-- 04 PROJECTS -->')

btn_style="all:unset;cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;gap:10px;height:54px;padding:0 28px;border-radius:999px;background:#6f0f18;color:#fbd9e3;font-family:'Assistant',sans-serif;font-weight:800;font-size:17px;box-shadow:0 10px 24px -8px rgba(0,0,0,.35);transition:transform 120ms cubic-bezier(.22,.61,.36,1);"
def cta(label,msg,sub=None):
    h=f'''      <div style="margin-top:clamp(36px,5vw,56px);display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center;">
        <a href="{wa(msg)}" target="_blank" rel="noopener" style="{btn_style}" style-hover="transform:translateY(-2px);color:#fbd9e3;" style-active="transform:translateY(1px);">{label}</a>'''
    if sub: h+=f'\n        <span style="font-size:15px;font-weight:600;color:#6f545a;">{sub}</span>'
    return h+'\n      </div>\n'

# projects: replace bottom "CONTACT ME" button with conversion CTA
a=projects.index('      <div style="margin-top:32px;display:flex;justify-content:center;">'); b=projects.index('      </div>\n',a)+len('      </div>\n')
projects=projects[:a]+cta('אהבת? בואו נעשה את זה למותג שלך','היי לירון, ראיתי את העבודות שלך באתר ואשמח לדבר על תוכן למותג שלי','שיחת היכרות קצרה, בלי התחייבות')+projects[b:]
# add intro line under projects heading
projects=projects.replace('''        </h2>
        <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:clamp(36px,5vw,52px);">''','''        </h2>
        <p style="margin:clamp(18px,2.5vw,26px) 0 0;font-size:clamp(1.1rem,1.6vw,1.3rem);line-height:1.6;color:#4a2b30;max-width:52ch;">תוכן אמיתי שיצרתי למותגים ועסקים - בחרו תחום וראו איך זה נראה אצלכם.</p>
        <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:clamp(24px,3.5vw,36px);">''',1)
assert 'בחרו תחום' in projects

# services: per-card CTA + replace bottom button
def card_cta(msg,label):
    return f'''            <a href="{wa(msg)}" target="_blank" rel="noopener" style="margin-top:auto;padding-top:14px;display:inline-flex;align-items:center;gap:8px;font-weight:800;font-size:1.05rem;color:#d0302f;" style-hover="color:#6f0f18;">{label} <x-import component-from-global-scope="DesignSystem_d83544.Icon" name="arrow-left" size="{{{{ 18 }}}}" hint-size="18px,18px"></x-import></a>
'''
arts=[m.start() for m in re.finditer(r'          </div>\n        </article>',services)]
assert len(arts)==2
msgs=[('היי לירון, אשמח לשמוע על יצירת תוכן UGC למותג שלי','אני רוצה תוכן UGC'),('היי לירון, אשמח לשמוע על ניהול סושיאל לעסק שלי','אני רוצה ניהול סושיאל')]
for pos,(m,l) in reversed(list(zip(arts,msgs))):
    services=services[:pos]+card_cta(m,l)+services[pos:]
a=services.index('      <div style="margin-top:56px;display:flex;justify-content:center;">'); b=services.index('      </div>\n',a)+len('      </div>\n')
services=services[:a]+services[b:]

# process section (new)
steps=[('01','היכרות','מכירים את המותג, הקהל והמטרות שלך - כדי שהתוכן ידבר בדיוק אליהם.'),
       ('02','רעיון ותסריט','אני מפתחת קונספט ותסריט מותאמים. לא צריך להגיע עם רעיון מוכן.'),
       ('03','צילום ועריכה','צילום, עריכה, סאונד וכתוביות - הכל עליי.'),
       ('04','תוכן מוכן לעלות','מקבלים סרטון באיכות גבוהה, מוכן לאורגני ולממומן.')]
cards=''.join(f'''        <div class="glass" style="border-radius:20px;padding:clamp(18px,2vw,26px);display:flex;flex-direction:column;gap:10px;">
          <span style="font-family:'Instrument Serif',serif;font-style:italic;font-size:2.4rem;line-height:1;color:#e64243;">{n}</span>
          <h3 style="margin:0;font-family:'Assistant',sans-serif;font-weight:800;font-size:1.35rem;color:#6f0f18;">{t}</h3>
          <p style="margin:0;font-size:1.02rem;line-height:1.6;color:#4a2b30;">{d}</p>
        </div>
''' for n,t,d in steps)
process=f'''    <!-- PROCESS -->
    <section id="process" style="max-width:1180px;margin:0 auto;padding:clamp(48px,8vw,96px) clamp(20px,4vw,64px);">
      <h2 dir="ltr" data-reveal="1" style="margin:0 0 clamp(16px,2vw,22px);display:flex;justify-content:flex-end;align-items:center;gap:.25em;flex-wrap:wrap;line-height:1;">
        <span style="font-family:'DM Sans',sans-serif;font-weight:700;font-size:clamp(2.8rem,6vw,5rem);letter-spacing:-.045em;color:#6f0f18;">HOW IT</span>
        <span style="display:inline-block;background:#e64243;color:#6f0f18;border-radius:.2em;padding:.02em .32em .1em;box-shadow:0 .08em .22em -.04em rgba(0,0,0,.22);transform:rotate(-3deg);font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;font-size:clamp(3rem,6.5vw,5.4rem);letter-spacing:-.02em;">WORKS</span>
      </h2>
      <p data-reveal="1" style="margin:0 0 clamp(32px,4vw,48px);font-size:clamp(1.1rem,1.6vw,1.3rem);line-height:1.6;color:#4a2b30;">ארבעה שלבים פשוטים, ואת כל העבודה אני לוקחת עליי.</p>
      <div class="proc-grid" data-reveal="1" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(12px,1.6vw,20px);">
{cards}      </div>
{cta('בואו נתחיל בשיחת היכרות','היי לירון, אשמח לקבוע שיחת היכרות קצרה','בלי התחייבות · נדבר על המותג שלך ונראה אם זה מתאים')}    </section>
'''
# about: replace WHAT I DO button with CTA
a=about.index('          <div style="margin-top:40px;">'); b=about.index('          </div>\n',a)+len('          </div>\n')
about=about[:a]+'''          <div style="margin-top:40px;">
            <a href="'''+wa('היי לירון, הגעתי מהאתר ואשמח להכיר 🙂')+f'''" target="_blank" rel="noopener" style="{btn_style}" style-hover="transform:translateY(-2px);color:#fbd9e3;">בואו נכיר</a>
          </div>
'''+about[b:]

def sec_head(a,b,red=True):
    bg='#e64243;color:#6f0f18' if red else '#6f0f18;color:#fbd9e3'
    return f'''      <h2 dir="ltr" data-reveal="1" style="margin:0 0 clamp(16px,2vw,22px);display:flex;justify-content:flex-end;align-items:center;gap:.25em;flex-wrap:wrap;line-height:1;">
        <span style="font-family:'DM Sans',sans-serif;font-weight:700;font-size:clamp(2.6rem,6vw,5rem);letter-spacing:-.045em;color:#6f0f18;">{a}</span>
        <span style="display:inline-block;background:{bg};border-radius:.2em;padding:.02em .32em .1em;box-shadow:0 .08em .22em -.04em rgba(0,0,0,.22);transform:rotate(-3deg);font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;font-size:clamp(2.8rem,6.5vw,5.4rem);letter-spacing:-.02em;">{b}</span>
      </h2>
'''
def card_grid(cls,items,icon=True):
    out=f'      <div class="{cls}" data-reveal="1" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(12px,1.6vw,20px);">\n'
    for ic,t,d in items:
        top=f'<span style="width:44px;height:44px;border-radius:12px;background:#e64243;color:#6f0f18;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 13px -2px rgba(0,0,0,.2);"><x-import component-from-global-scope="DesignSystem_d83544.Icon" name="{ic}" size="{{{{ 22 }}}}" hint-size="22px,22px"></x-import></span>'
        out+=f'''        <div class="glass" style="border-radius:20px;padding:clamp(18px,2vw,26px);display:flex;flex-direction:column;gap:10px;">
          {top}
          <h3 style="margin:4px 0 0;font-family:'Assistant',sans-serif;font-weight:800;font-size:1.3rem;line-height:1.25;color:#6f0f18;">{t}</h3>
          <p style="margin:0;font-size:1.02rem;line-height:1.6;color:#4a2b30;">{d}</p>
        </div>
'''
    return out+'      </div>\n'
why_items=[('clapperboard','מהרעיון ועד הסרטון המוכן','קונספט, תסריט, צילום, עריכה, סאונד וכתוביות - הכל אצלי. בלי לתאם בין כמה ספקים.'),
           ('heart','תוכן שמרגיש אמיתי','UGC אותנטי שמספר את הסיפור של המותג בגובה העיניים - כזה שאנשים מתחברים אליו.'),
           ('target','חשיבה שיווקית, לא רק יצירה','כל סרטון נבנה עם מטרה ברורה: לעצור את הגלילה ולהוביל לפעולה.'),
           ('layers','ניסיון במגוון תחומים','ביוטי, מוצרים דיגיטליים, אוכל, מקומות ולייף סטייל - וגם ניהול סושיאל שוטף.')]
why=f'''    <!-- WHY -->
    <section id="why" style="max-width:1180px;margin:0 auto;padding:clamp(56px,8vw,104px) clamp(20px,4vw,64px) clamp(24px,4vw,48px);">
{sec_head('WHY','ME?')}      <p data-reveal="1" style="margin:0 0 clamp(28px,4vw,44px);font-size:clamp(1.1rem,1.6vw,1.3rem);line-height:1.6;color:#4a2b30;">מה מקבלים כשעובדים איתי.</p>
{card_grid('why-grid',why_items)}    </section>
'''
who_items=[('store','עסקים קטנים ועצמאים','שרוצים נוכחות דיגיטלית מקצועית בלי להתעסק בזה לבד.'),
           ('sparkles','מותגים ומוצרים','שצריכים תוכן UGC אמין לקמפיינים ולרשתות.'),
           ('building-2','חברות','שמחפשות ניהול סושיאל שוטף, עקבי ומקצועי.'),
           ('users','סוכנויות שיווק ודיגיטל','שצריכות יוצרת תוכן שיודעת לעבוד לפי בריף.')]
who=f'''    <!-- WHO -->
    <section id="who" style="max-width:1180px;margin:0 auto;padding:clamp(48px,8vw,96px) clamp(20px,4vw,64px) 0;">
{sec_head('FOR','WHO?',False)}      <p data-reveal="1" style="margin:0 0 clamp(28px,4vw,44px);font-size:clamp(1.1rem,1.6vw,1.3rem);line-height:1.6;color:#4a2b30;">למי השירותים שלי מתאימים.</p>
{card_grid('why-grid',who_items)}{cta('יש לכם מותג שצריך תוכן?','היי לירון, יש לי מותג שצריך תוכן ואשמח לשמוע איך את יכולה לעזור','נשמח לשמוע עליכם - שיחה קצרה, בלי התחייבות')}    </section>
'''
services=services.replace('''        </article>
      </div>
''','''        </article>
      </div>
'''+cta('בואו ניצור משהו ביחד','היי לירון, ראיתי את השירותים שלך באתר ואשמח לשמוע עוד'),1)
# order: cover, why, services, projects, process, who, about, contact
i=s.index('    <!-- 05 CONTACT -->')
s=s[:i]+why+'\n'+services+'\n'+projects+'\n'+process+'\n'+who+'\n'+about+'\n'+s[i:]

# hero value prop + CTAs
hero_cta=f'''
          <p dir="rtl" style="margin:clamp(18px,2.4vw,28px) 0 0;font-family:'Assistant',sans-serif;font-weight:800;font-size:clamp(1.3rem,2.4vw,1.9rem);line-height:1.3;color:#6f0f18;max-width:32ch;">תוכן UGC וניהול סושיאל לעסקים ומותגים - מהרעיון ועד הסרטון המוכן</p>
          <p dir="rtl" style="margin:10px 0 0;font-size:clamp(1rem,1.5vw,1.15rem);line-height:1.6;color:#4a2b30;max-width:44ch;">תוכן אותנטי, מותאם לקהל שלכם, שבנוי כדי לעבוד - באורגני ובממומן.</p>
          <div dir="rtl" class="hero-ctas" style="margin-top:clamp(20px,2.6vw,30px);display:flex;gap:12px;flex-wrap:wrap;justify-content:center;">
            <a href="{wa('היי לירון, הגעתי מהאתר שלך ואשמח לדבר על התוכן הבא של המותג שלי')}" target="_blank" rel="noopener" style="{btn_style}" style-hover="transform:translateY(-2px);color:#fbd9e3;">בואו נדבר על התוכן הבא שלכם</a>
            <button onClick="{{{{ goProjects }}}}" class="glass" style="all:unset;cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;height:54px;padding:0 26px;border-radius:999px;color:#6f0f18;font-family:'Assistant',sans-serif;font-weight:800;font-size:17px;" style-hover="transform:translateY(-2px);">לצפייה בעבודות</button>
          </div>'''
rep('UGC | Creative | Social Media Management</div>','UGC | Creative | Social Media Management</div>'+hero_cta)

# header CTA (desktop)
rep('''      </nav>
    </div>
  </header>''','''      </nav>
      <a class="hdr-cta" href="'''+wa('היי לירון, הגעתי מהאתר שלך ואשמח לשמוע עוד 🙂')+'''" target="_blank" rel="noopener" style="flex:none;display:inline-flex;align-items:center;height:42px;padding:0 20px;border-radius:999px;background:#e64243;color:#6f0f18;font-weight:800;font-size:16px;box-shadow:0 6px 16px -6px rgba(0,0,0,.3);white-space:nowrap;" style-hover="color:#6f0f18;transform:translateY(-1px);">בואו נדבר</a>
    </div>
  </header>''')

# floating whatsapp button
rep('  <footer style=','''  <sc-if value="{{ showFab }}" hint-placeholder-val="{{ false }}">
    <a class="fab glass-red" href="'''+wa('היי לירון, הגעתי מהאתר שלך ואשמח לשמוע עוד 🙂')+'''" target="_blank" rel="noopener" aria-label="שליחת הודעה בוואטסאפ" style="position:fixed;left:18px;bottom:18px;z-index:30;width:60px;height:60px;border-radius:999px;display:flex;align-items:center;justify-content:center;color:#6f0f18;">
      <x-import component-from-global-scope="DesignSystem_d83544.Icon" name="message-circle" size="{{ 26 }}" hint-size="26px,26px"></x-import>
    </a>
  </sc-if>
  <footer style=''')

# CSS
css='''    @media (max-width:900px){.proc-grid,.why-grid{grid-template-columns:repeat(2,minmax(0,1fr)) !important;}}
    @media (max-width:700px){.hdr-cta{display:none !important;}.why-grid,.proc-grid{gap:10px !important;}.why-grid h3,.proc-grid h3{font-size:1.08rem !important;}.why-grid p,.proc-grid p{font-size:.88rem !important;}.why-grid > div,.proc-grid > div{padding:14px !important;}.svc-grid article a{font-size:.85rem !important;}.hero-ctas a,.hero-ctas button{height:48px !important;font-size:15px !important;padding:0 18px !important;}}
    .fab{animation:fabIn 420ms cubic-bezier(.22,.61,.36,1) both;}
    @keyframes fabIn{from{opacity:0;transform:translateY(16px) scale(.9)}to{opacity:1;transform:none}}
'''
o='    html,body{margin:0;background:#f7f5f0;}\n'; rep(o,o+css)

# JS: page order, names, url hash, fab state
rep("const PAGES = ['cover', 'about', 'services', 'projects', 'contact'];","const PAGES = ['cover', 'services', 'projects', 'about', 'contact'];")
rep("const NAV_LABELS = ['ראשי', 'היכרות', 'שירותים', 'פרויקטים', 'יצירת קשר'];","const NAV_LABELS = ['ראשי', 'שירותים', 'עבודות', 'היכרות', 'יצירת קשר'];")
rep("history.replaceState(null, '', '#' + PAGES[i]);","history.replaceState(null, '', location.pathname + '#' + PAGES[i]);")
rep("goCover: () => this.go(0), goAbout: () => this.go(1), goServices: () => this.go(2), goProjects: () => this.go(3), goContact: () => this.go(4)",
    "goCover: () => this.go(0), goServices: () => this.go(1), goProjects: () => this.go(2), goAbout: () => this.go(3), goContact: () => this.go(4), showFab: this.state.fab")
rep("  onScroll = () => {\n","  onScroll = () => {\n    const fab = window.scrollY > window.innerHeight * 0.7;\n    if (fab !== !!this.state.fab) this.setState({ fab });\n")
open('/home/claude/liron-social/preview/index.html','w',encoding='utf-8').write(s)
print('ok', len(s))
