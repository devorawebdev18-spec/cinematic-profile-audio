G="#C8A24A"
svc=[("🏢","Beauty Salons & Spas","تصميم وتنفيذ صالونات التجميل والسبا"),
("","Clothing Stores & Showrooms","تشطيب وتجهيز محلات الملابس والمعارض التجارية"),
("","Restaurants & Cafés","تصميم وتنفيذ المطاعم والكافيهات"),
("","Retail Shops & Investment Spaces","تجهيز المحلات التجارية والمساحات الاستثمارية"),
("","Villa & Apartment Finishing and Décor","أعمال تشطيب وديكورات الفلل والشقق"),
("","Offices & Corporate Interiors","تصميم وتنفيذ المكاتب والشركات"),
("","Interior Joinery & Décor","أعمال النجارة الداخلية والديكورات"),
("","Gypsum Ceilings & Lighting","أعمال الأسقف الجبسية والإضاءة والإنارة"),
("","Painting & Interior Finishing","أعمال الدهانات والتشطيبات الداخلية"),
("","Electrical Works & Project Installations","أعمال الكهرباء والتمديدات والتجهيزات اللازمة للمشاريع")]
why=[("Modern designs","تصميمات عصرية تناسب طبيعة كل مشروع","Contemporary design suited to the nature of every project."),
("Quality materials","خامات عالية الجودة وتشطيبات متميزة","High-quality materials and outstanding finishes."),
("Precision","دقة في التنفيذ واهتمام بأدق التفاصيل","Accurate execution and attention to the smallest details."),
("On time","التزام بالمواعيد واحترافية في العمل","Commitment to deadlines and professional conduct."),
("Idea to handover","من الفكرة والتصميم إلى التنفيذ والتسليم","From idea and design to execution and handover.")]
def foot(n,t): return f'<div class="ft"><span>C I N E M A T I C · {t}</span><span>{n:02d}</span></div>'
def sector(n,num,img,en,ar,den,dar,bul,dark=True):
    b=''.join(f'<li><b>{e}</b><i>{a}</i></li>' for e,a in bul)
    return f'''<section class="pg dark split"><div class="ph" style="background-image:url({img})"></div>
<div class="tx"><div class="kick">{num}</div><h2>{en}</h2><h3 class="ar">{ar}</h3>
<p>{den}</p><p class="ar">{dar}</p><ul>{b}</ul></div>{foot(n,en.upper())}</section>'''
pages=[]
pages.append(f'''<section class="pg dark cover"><div class="ph" style="background-image:url(p2_0.jpg)"></div><div class="cv">
<img class="logo lk" src="lockup.png"><div class="kick">COMPANY PROFILE · 2027</div>
<h1>CINEMATIC<br><span>CONTRACTING</span></h1><div class="rule"></div>
<p>Design and turnkey execution of commercial and residential interiors, from the first idea to final handover.</p>
<p class="ar">تصميم وتنفيذ متكامل للمشاريع التجارية والسكنية، من الفكرة حتى التسليم.</p></div>
<div class="ft"><span>C I N E M A T I C · C O N T R A C T I N G · F I T - O U T</span><span></span></div></section>''')
pages.append(f'''<section class="pg dark who"><div class="l"><div class="kick">WHO WE ARE</div><ul class="big"><li>FIT-OUT</li><li>INTERIORS</li><li>JOINERY</li><li>CEILINGS &amp; LIGHTING</li><li>ELECTRICAL</li></ul></div>
<div class="r"><h2>Designed for the space.<br>Built to the detail.</h2>
<p>Cinematic Contracting provides design and execution services for commercial and residential projects at a high standard of quality and professionalism. We handle fit-out, finishing, joinery, ceilings, lighting, painting and electrical works within one coordinated approach.</p>
<h3 class="ar">من نحن</h3>
<p class="ar">شركة سينماتك للمقاولات والتشطيبات الداخلية تقدم خدمات التصميم والتنفيذ لجميع أنواع المشاريع التجارية والسكنية بأعلى معايير الجودة والاحترافية.</p>
<div class="q">Cinematic Contracting — turning your ideas into reality at the highest level of quality and craftsmanship.<br><span class="ar">نحوّل أفكاركم إلى واقع بأعلى مستويات الجودة والإتقان.</span></div></div>{foot(2,"COMPANY PROFILE")}</section>''')
cells=''.join(f'<div class="cell"><span class="n">{i+1:02d}</span><b>{e}</b><i class="ar">{a}</i></div>' for i,(_,e,a) in enumerate(svc))
pages.append(f'''<section class="pg light"><div class="kick">OUR SERVICES</div><h2>Contracting &amp; Fit-Out Services</h2><h3 class="ar">أعمال المقاولات والـ Fit-Out</h3><div class="grid">{cells}</div>{foot(3,"SERVICES")}</section>''')
pages.append(sector(4,"01 · BEAUTY &amp; WELLNESS","salon.jpg","Beauty Salons &amp; Spas","صالونات التجميل والسبا","Complete design and execution of beauty salons and spas: layout, mirror and station joinery, lighting, ceilings and finishes.","تصميم وتنفيذ متكامل لصالونات التجميل والسبا من التوزيع والنجارة والإضاءة حتى التشطيب النهائي.",[("Layout &amp; station planning","التوزيع وتجهيز المحطات"),("Mirror &amp; joinery works","المرايا والنجارة"),("Ceilings &amp; accent lighting","الأسقف والإضاءة"),("Painting &amp; finishes","الدهانات والتشطيبات")]))
pages.append(sector(5,"02 · HOSPITALITY","rest.jpg","Restaurants &amp; Cafés","المطاعم والكافيهات","Design and execution of restaurants and cafés, with interiors, seating areas, lighting and electrical works built around how the venue operates.","تصميم وتنفيذ المطاعم والكافيهات بما يناسب طبيعة التشغيل، مع الديكور والإضاءة والكهرباء.",[("Dining &amp; seating areas","مناطق الجلوس"),("Décor &amp; wall finishes","الديكور وتشطيب الجدران"),("Lighting &amp; electrical","الإضاءة والكهرباء"),("Turnkey handover","التسليم النهائي")]))
pages.append(sector(6,"03 · RETAIL","shop.jpg","Clothing Stores &amp; Showrooms","محلات الملابس والمعارض التجارية","Fit-out of clothing stores, showrooms and retail shops, with display joinery, track lighting and finishes that show the product at its best.","تشطيب وتجهيز محلات الملابس والمعارض والمحلات التجارية والمساحات الاستثمارية.",[("Display &amp; shelving joinery","رفوف وعرض المنتجات"),("Track &amp; spot lighting","إضاءة العرض"),("Flooring &amp; wall finishes","الأرضيات والجدران"),("Investment spaces","المساحات الاستثمارية")]))
pages.append(sector(7,"04 · OFFICES","office.jpg","Offices &amp; Corporate Spaces","المكاتب والشركات","Design and execution of offices and company headquarters: reception, workspaces, meeting rooms, ceilings and lighting.","تصميم وتنفيذ المكاتب والشركات: الاستقبال ومساحات العمل وغرف الاجتماعات والأسقف والإضاءة.",[("Reception &amp; branding walls","الاستقبال وجدران الهوية"),("Workspaces &amp; meeting rooms","مساحات العمل والاجتماعات"),("Gypsum ceilings","الأسقف الجبسية"),("Lighting &amp; power","الإنارة والكهرباء")]))
cards=[("Villas &amp; Apartments","أعمال تشطيب وديكورات الفلل والشقق","Finishing and décor for villas and apartments."),
("Interior Joinery","أعمال النجارة الداخلية والديكورات","Custom wood joinery, wall panels and décor."),
("Gypsum &amp; Lighting","أعمال الأسقف الجبسية والإضاءة والإنارة","Gypsum ceilings with planned lighting."),
("Painting &amp; Finishing","أعمال الدهانات والتشطيبات الداخلية","Painting and interior finishing."),
("Electrical &amp; Installations","أعمال الكهرباء والتمديدات والتجهيزات اللازمة للمشاريع","Electrical works and installations for the project.")]
cc=''.join(f'<div class="card"><b>{e}</b><i class="ar">{a}</i><p>{d}</p></div>' for e,a,d in cards)
pages.append(f'''<section class="pg dark inter"><div class="l"><div class="kick">05 · INTERIORS &amp; TRADES</div><h2>Every trade,<br>one team.</h2><p>Finishing, joinery, ceilings, painting and electrical works are planned and delivered together, so the project runs as one.</p><p class="ar">جميع أعمال التشطيب والنجارة والأسقف والدهانات والكهرباء تُنفّذ ضمن فريق ومنهج واحد.</p></div><div class="cards">{cc}</div>{foot(8,"INTERIORS")}</section>''')
steps=[("Consult","استشارة"),("Design","تصميم"),("Execute","تنفيذ"),("Finish","تشطيب"),("Handover","تسليم")]
st=''.join(f'<div class="stp"><span>{i+1:02d}</span><b>{e}</b><i class="ar">{a}</i></div>' for i,(e,a) in enumerate(steps))
wh=''.join(f'<div class="cell"><span class="n">{i+1:02d}</span><b>{e}</b><p>{d}</p><i class="ar">{a}</i></div>' for i,(e,a,d) in enumerate(why))
pages.append(f'''<section class="pg light"><div class="kick">WHY CINEMATIC</div><h2>Why choose Cinematic?</h2><h3 class="ar">لماذا تختار سينماتك؟</h3><div class="grid g5">{wh}</div><div class="steps">{st}</div>{foot(9,"WHY CINEMATIC")}</section>''')
pages.append(f'''<section class="pg dark end"><img class="logo" src="star.png"><h2>Let's turn your idea<br>into reality.</h2><h3 class="ar">نحوّل أفكاركم إلى واقع</h3>
<div class="ct"><div><small>CALL / WHATSAPP · اتصال أو واتساب</small><b><a href="tel:+96597925858">97925858</a></b><a class="wa" href="https://wa.me/96597925858">WhatsApp ↗</a></div><div><small>WEB · الموقع</small><b><a href="https://www.cinematic.kw">www.cinematic.kw</a></b></div><div><small>INSTAGRAM · SNAPCHAT</small><b><a href="https://www.instagram.com/cinematic.kw">cinematic.kw</a></b></div></div>
<div class="nm">Cinematic Contracting · سينماتك للمقاولات والتشطيبات الداخلية</div></section>''')

import re
def proj(n,num,en,ar,desc,dar,pre,k=5):
    imgs=''.join(f'<div class="pi" style="background-image:url({pre}_{i}.jpg)"></div>' for i in range(k))
    return f'''<section class="pg dark proj"><div class="pt"><div class="kick">{num}</div><h2>{en}</h2><h3 class="ar">{ar}</h3><p>{desc}</p><p class="ar">{dar}</p></div><div class="pgrid g{k}">{imgs}</div>{foot(n,"PROJECTS")}</section>'''
P1=proj(5,"SELECTED PROJECT","Al-Rimal Al-Dhahabiya, Al-Rai","الرمال الذهبية - الري","Structural steel and mezzanine works in progress on site.","أعمال الهيكل المعدني والميزانين أثناء التنفيذ في الموقع.","p1")
P2=proj(6,"SELECTED PROJECT","Terrace Mall Café","كافيه التراس مول","Café interior fit-out: wall paneling, joinery, linear and pendant lighting, and herringbone flooring.","تجهيز وتشطيب داخلي للكافيه: تغطية الجدران والنجارة والإضاءة الخطية والمعلقة وأرضيات هيرنج بون.","p2")
pages=[pages[0],pages[1],pages[2],pages[7],P1,P2,pages[8],pages[9]]

P3=proj(7,"SELECTED PROJECT","Law Office, Crown Plaza, Hawalli","مكتب محاماة - كراون بلازا حولي","Office interior fit-out: wall paneling, hidden doors, flooring, ceiling lighting and reception.","تجهيز وتشطيب داخلي للمكتب: تكسية الجدران والأبواب المخفية والأرضيات وإضاءة الأسقف والاستقبال.","p3",2)
P4=proj(8,"SELECTED PROJECT","Diwaniya, Rawda","ديوانية - منطقة الروضة","Gypsum ceiling and lighting works, finishing and exterior ceiling works.","أعمال الأسقف الجبسية والإضاءة والتشطيبات.","p4",3)
pages=pages[:6]+[P3,P4]+pages[6:]

P5=proj(0,"SELECTED PROJECT","Floward Kiosks: Dar Al-Shifa &amp; Taiba Hospital","فلاورد - دار الشفاء ومستشفى طيبة (صباح السالم)","Retail kiosk fit-out: lit shelving, counters, glass fronts, sink units and signage.","تجهيز وتشطيب أكشاك البيع: الرفوف المضاءة والكاونترات والواجهات الزجاجية والوحدات واللوحات.","p5",4)
P6=proj(0,"SELECTED PROJECT","Sleep Hub, Safat Home","سليب هب - صفاة هوم","Showroom fit-out with timber slat feature walls and illuminated signage.","تجهيز وتشطيب معرض بجدران من الشرائح الخشبية ولوحة مضيئة.","p6",2)
P7=proj(0,"SELECTED PROJECT","Al-Fuhoud Irrigation Company","شركة الفهود للري","Retail store fit-out: display units, track lighting, reception counter and flooring.","تجهيز وتشطيب محل البيع: وحدات العرض وإضاءة الكشافات والاستقبال والأرضيات.","p7",3)
P8=proj(0,"ON SITE","From demolition to finishing","من الهدم إلى التشطيب","We carry the work through every stage: demolition, drywall, cabling and final finishes.","نتابع العمل في كل المراحل: الهدم والجبس والتمديدات والتشطيبات النهائية.","p8",3)
pages=[pages[0],pages[1],pages[2],pages[3],P2,P5,P6,P7,P3,P4,P1,P8,pages[8],pages[9]]
css=f'''@page{{size:297mm 210mm;margin:0}}*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Noto Sans','Noto Sans Arabic',sans-serif;-webkit-print-color-adjust:exact}}
.pg{{width:297mm;height:210mm;position:relative;overflow:hidden;page-break-after:always;padding:16mm 18mm}}
.dark{{background:#000;color:#fff}}.light{{background:#F6F2EA;color:#111}}
.ar{{font-family:'Noto Kufi Arabic','Noto Sans Arabic';direction:rtl;font-style:normal}}
.kick{{color:{G};font-size:9pt;letter-spacing:.3em;font-weight:600;margin-bottom:6mm}}
h1{{font-size:46pt;line-height:1.05;letter-spacing:.02em;font-weight:800}}h1 span{{color:{G}}}
h2{{font-size:26pt;line-height:1.15;font-weight:700;margin-bottom:3mm}}h3{{font-size:15pt;font-weight:600;color:{G};margin-bottom:4mm;text-align:right}}
p{{font-size:10.5pt;line-height:1.6;margin-bottom:3mm;opacity:.88}}p.ar{{line-height:1.9;text-align:right}}
.rule{{width:60mm;height:1.5px;background:{G};margin:7mm 0}}
.ft{{position:absolute;left:18mm;right:18mm;bottom:8mm;display:flex;justify-content:space-between;font-size:7pt;letter-spacing:.2em;opacity:.6}}
.ph{{background-size:cover;background-position:center}}
.cover{{background:#0a0a0a url(blueprint-bg.jpg) center/cover no-repeat}}
.cover .ph{{position:absolute;right:0;top:0;bottom:0;width:48%;opacity:.9}}
.cover .ph:after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#000,transparent 50%)}}
.cover .cv{{position:relative;width:55%;padding-top:6mm}}.logo{{width:34mm;margin-bottom:10mm;display:block}}.cover .lk{{width:82mm}}
.cover p{{width:85%}}
.who{{display:flex;gap:16mm}}.who .l{{width:34%;border-right:1px solid #333}}.who .r{{width:66%}}
.big{{list-style:none;font-size:20pt;font-weight:800;line-height:1.5;letter-spacing:.04em;margin-top:10mm}}.big li:nth-child(odd){{color:#fff}}.big li:nth-child(even){{color:#666}}
.q{{margin-top:8mm;border-left:3px solid {G};padding-left:5mm;font-size:11pt;line-height:1.8;color:{G}}}.q .ar{{color:#fff;font-size:10pt}}
.grid{{display:grid;grid-template-columns:repeat(5,1fr);gap:4mm;margin-top:6mm}}
.cell{{background:#fff;border-top:3px solid {G};padding:5mm;min-height:36mm;box-shadow:0 1px 4px #0002}}
.cell .n{{color:{G};font-size:9pt;font-weight:700;display:block;margin-bottom:2mm}}.cell b{{display:block;font-size:10.5pt;margin-bottom:2mm}}.cell i{{display:block;font-size:9pt;text-align:right;line-height:1.8;color:#333}}.cell p{{font-size:8.5pt;margin-bottom:2mm}}
.who p{{font-size:12.5pt}}.who h2{{font-size:32pt}}.who .big{{font-size:30pt}}.g5 .cell{{min-height:80mm;padding:7mm}}.g5 .cell b{{font-size:13pt}}.g5 .cell p{{font-size:10pt}}.g5 .cell i{{font-size:10.5pt}}.card{{padding:9mm;min-height:48mm}}.card b{{font-size:13pt}}.card p{{font-size:10pt}}.card i{{font-size:10pt}}.inter h2{{font-size:32pt}}.cell{{min-height:48mm}}.cell b{{font-size:12pt}}.cell i{{font-size:10pt}}.light h3{{color:#8a6d22}}.g5 .cell{{min-height:50mm}}
.split{{padding:0;display:flex}}.split .ph{{width:50%;height:100%}}.split .tx{{width:50%;padding:18mm 16mm}}
ul{{list-style:none;margin-top:5mm;display:grid;grid-template-columns:1fr 1fr;gap:3mm}}ul li{{border-top:1px solid {G};padding-top:2mm;font-size:9pt}}ul li b{{display:block;font-weight:500}}ul li i{{display:block;font-style:normal;color:#aaa;text-align:right;direction:rtl;font-family:'Noto Kufi Arabic';font-size:8.5pt}}
.inter{{display:flex;gap:12mm}}.inter .l{{width:36%}}.cards{{width:64%;display:grid;grid-template-columns:1fr 1fr;gap:4mm;align-content:start}}
.card{{border:1px solid #333;border-left:3px solid {G};padding:5mm}}.card b{{display:block;font-size:11pt;margin-bottom:1mm}}.card i{{display:block;color:{G};font-size:8.5pt;text-align:right;line-height:1.8}}.card p{{font-size:8.5pt;margin:2mm 0 0}}
.card:last-child{{grid-column:span 2}}
.steps{{position:absolute;left:18mm;right:18mm;bottom:18mm;display:flex;gap:3mm}}.stp{{flex:1;background:#000;color:#fff;padding:4mm;text-align:center}}.stp span{{color:{G};font-size:9pt;display:block}}.stp b{{font-size:11pt}}.stp i{{display:block;font-size:9pt;color:#ccc;font-style:normal}}
.proj{{display:flex;gap:10mm;padding:0}}.proj .pt{{width:30%;padding:18mm 0 0 18mm}}.proj .pgrid{{width:70%;height:100%;display:grid;grid-template-columns:1.3fr 1fr 1fr;grid-template-rows:1fr 1fr;gap:2mm}}
.pgrid.g2{{grid-template-columns:1fr 1fr;grid-template-rows:1fr}}.pgrid.g2 .pi:first-child{{grid-row:auto}}.pgrid.g4{{grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr}}.pgrid.g4 .pi:first-child{{grid-row:auto}}.pgrid.g3{{grid-template-columns:1.1fr 1fr}}.proj .ft{{right:auto;width:25%}}.pi{{background-size:cover;background-position:center}}.pgrid .pi:first-child{{grid-row:span 2}}.end{{text-align:center;padding-top:20mm}}.end .logo{{margin:0 auto 8mm;width:36mm}}.end h3{{text-align:center}}
.ct{{display:flex;justify-content:center;gap:14mm;margin-top:12mm}}.ct small{{display:block;font-size:7pt;letter-spacing:.15em;color:{G};margin-bottom:2mm}}.ct b{{font-size:15pt}}
.ct a{{color:#fff;text-decoration:none}}.ct a.wa{{display:block;font-size:9pt;color:{G};margin-top:2mm}}.nm{{position:absolute;bottom:10mm;left:0;right:0;font-size:8pt;opacity:.6;letter-spacing:.1em}}'''
open('profile.html','w').write(f'<!doctype html><html><meta charset="utf-8"><style>{css}</style><body>{"".join(pages)}</body></html>')

h=open('profile.html').read()
c=[0]
h=h.replace('<span></span></div></section>','<span>&nbsp;</span></div></section>',1)
def r(m):
    c[0]+=1;return f'<span>{c[0]:02d}</span></div></section>'
h=re.sub(r'<span>\d\d</span></div></section>',r,h)
open('profile.html','w').write(h)

# --- per-page listen buttons + QR codes (hosted Arabic audio) ---
import qrcode as _qr
AUDIO_BASE='https://devorawebdev18-spec.github.io/cinematic-profile-audio/'
for _i in range(1,15):
    _qr.make(AUDIO_BASE+'p%02d.html'%_i, box_size=8, border=1).save('qr%02d.png'%_i)
h=open('profile.html').read()
listen_css=('.listenbox{position:absolute;bottom:11mm;right:14mm;z-index:9;display:flex;flex-direction:column;align-items:center;gap:2mm}'
'.pg.qrhigh .listenbox{bottom:41mm}'
'.listen{font:600 9.5pt "Noto Sans";letter-spacing:.05em;color:'+G+';background:rgba(0,0,0,.6);border:1px solid rgba(200,162,74,.7);border-radius:20px;padding:4px 13px;text-decoration:none}'
'.qr{background:#fff;border:1.2px solid rgba(200,162,74,.85);border-radius:2.5mm;padding:1.5mm;line-height:0}'
'.qr img{width:15mm;height:15mm}'
'.qrcap{font:600 6pt "Noto Kufi Arabic";color:'+G+';text-align:center}')
h=h.replace('</style>', listen_css+'</style>')
parts=h.split('<section class="pg')
out=[parts[0]]
for i,seg in enumerate(parts[1:],1):
    if i==13:
        seg=seg.replace(' light"',' light qrhigh"',1)
    box=('<div class="listenbox"><a class="listen" href="'+AUDIO_BASE+'p%02d.html" target="_blank" rel="noopener">&#9654; اسمع الشرح &middot; Listen</a>'
         '<div class="qr"><img src="qr%02d.png"></div><div class="qrcap">امسح للاستماع</div></div>') % (i,i)
    seg=seg.replace('</section>', box+'</section>',1)
    out.append('<section class="pg'+seg)
h=''.join(out)
# contact page: index link as visible text
idx_block=('<div style="margin-top:9mm"><small style="display:block;font-size:7pt;letter-spacing:.15em;color:'+G+';margin-bottom:2mm">اسمع شرح كل صفحة &middot; HEAR EVERY PAGE</small>'
'<a href="'+AUDIO_BASE+'" style="color:#C8A24A;font-size:9pt;text-decoration:none;letter-spacing:.02em">devorawebdev18-spec.github.io/cinematic-profile-audio</a></div>')
assert h.count('<div class="nm">')==1
h=h.replace('<div class="nm">', idx_block+'<div class="nm">')
open('profile.html','w').write(h)
