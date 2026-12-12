import json,sys,os,collections; sys.stdout.reconfigure(encoding='utf-8')
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
D=json.load(open('cal5.json',encoding='utf-8')); rows,left,posted,pool=D['rows'],D['left_out'],D['posted'],D['pool']
out=os.path.expanduser('~')+'/Downloads/8x-business-ig-calendar/'; base=out+'8x_business_IG_calendar_14Dec-12Jan'
COL={'Go viral: brands':'DCE0FC','Go viral: influencers':'E6DCFD','Earn money':'DDF3E4','Ghostwriting / Echo':'FCE8D6','Pitching / case studies':'F6DDEA'}
RULE='Every day has 3 slots: a talking-head reel, then a carousel (Tue and Thu only) or a motion-graphic reel, then a faceless reel. With a presenter: post the talking-head reel plus slot 2 on weekdays, or plus the faceless reel on weekends. Without a presenter: post slots 2 and 3. Either way it is 2 posts a day.'
H=['date','day','week','slot','type','with_presenter','without_presenter','pillar','funnel','format','title_hook','cta','reference','status']
wb=Workbook(); s=wb.active; s.title='Calendar'; s.append([h.replace('_',' ').capitalize() for h in H])
for c in s[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='818BF4')
for r in rows:
    s.append([r[h] for h in H]); s.cell(s.max_row,8).fill=PatternFill('solid',fgColor=COL.get(r['pillar'],'EEEEEE'))
for col,w in zip('ABCDEFGHIJKLMN',[11,5,5,5,17,10,10,22,7,24,66,24,40,26]): s.column_dimensions[col].width=w
for row in s.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
s.freeze_panes='A2'; s.auto_filter.ref=s.dimensions
b=wb.create_sheet('Left out'); b.append(['Script','Title','Why'])
for c in b[1]: c.font=Font(bold=True)
for x in left: b.append([x['src'],x['title'],x['why']])
for col,w in zip('ABC',[10,60,60]): b.column_dimensions[col].width=w
k=wb.create_sheet('Talking-head scripts'); k.append(['Script','Pillar','Funnel','Title','Note'])
for c in k[1]: c.font=Font(bold=True)
for x in pool: k.append([x['src'],x['pillar'],x['funnel'],x['title'],x['note']])
for col,w in zip('ABCDE',[10,24,8,70,50]): k.column_dimensions[col].width=w
q=wb.create_sheet('Already posted'); q.append(['Post on @8x.business'])
for x in posted: q.append([x])
q.column_dimensions['A'].width=80
m=wb.create_sheet('Mix'); m.append(['Pillar','Slots 2 and 3 (60)','Carousel','Motion-graphic reel','Faceless reel','With presenter (30, plus the talking head)','Without presenter (60)'])
for c in m[1]: c.font=Font(bold=True)
for p in [k for k in COL if k!='Depends on script']:
    xs=[r for r in rows if r['pillar']==p]
    m.append([p,len(xs)]+[sum(x['type']==t for x in xs) for t in('Carousel','Motion-graphic reel','Faceless reel')]+[sum(x['with_presenter']=='Post' for x in xs),sum(x['without_presenter']=='Post' for x in xs)])
m.append([]); m.append(['How to use',RULE]); m.column_dimensions['A'].width=26
wb.save(base+'.xlsx')
json.dump({'period':'2026-12-14 to 2027-01-12','rule':RULE,'posts':rows,'talking_head_scripts':pool,'left_out':left,'already_posted':posted},open(base+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
NOTES=['Talking-head slot is open: shoot whichever ready script gets shipped that day. 28 scripts are ready (v1, v2, v3, reel 3); outreach and how-to-pitch scripts (v1 #4, #12) are out; v1 #13-15 removed after Ayesha\'s comments. Year-end check goes out before 20 Dec, report card by 21 Dec.',
'Faceless reels are informative how-tos (screen recording + voiceover, text over b-roll, kinetic text, before/after split), no POV or meme skits.',
'Checked against the 12 posts on @8x.business (4-12 Dec). Scripts that repeat a posted topic are left out: comment-for-the-PDF (v3 #4, #5, #7, #9), write long (v3 #6), profile fixes (reel 1). Company-page and sales-call ideas also dropped from carousels and faceless reels.',
'Only the 12 newest posts load without logging in to Instagram. If the account has older posts, check them too.',
'Carousels: Tue and Thu only, 9 in total, only on topics the account already covers (LinkedIn tactics for B2B founders and brands, no creator-money topics), built like the posted ones: network-data pill and one stat on slide 1, 3 numbered steps with LinkedIn mockups and a TEMPLATE box, then the 8x close with Link in bio and "Send this to whoever writes your posts". Each needs a real stat from network data.',
'Other days, slot 2 is a motion-graphic reel. No presenter needed for slots 2 and 3.',
'Earn money pillar = how to earn as a LinkedIn creator from B2B brands, the way 8x works: paid posts, series, ghostwriting, what brands check, writing paid posts in your own voice. LinkedIn only. Platform rules change, so check facts before filming.',
'Pitching pillar = 8x pitching itself: how 8x works, who it is for, creator matching, and anonymised 8x campaign case studies. Never two pitch posts on back-to-back days.',
'Dated: holiday posts reel goes out before 24 Dec; year-end reels late Dec.',
'Need input: founder-post-to-sales-call reel (8 Jan) needs a real anonymised 8x campaign; creator payout reel (11 Jan) and the ghostwriter brief carousel need facts checked.']
L=['# 8x.business Instagram calendar, 14 Dec 2026 to 12 Jan 2027','',RULE,'','Slots 2 and 3: 12 posts per pillar, never the same pillar twice in a day. The talking-head pillar depends on which script gets shipped.','']
for w in range(1,6):
    L+=[f'## Week {w}','','| Date | Slot | Pillar | Funnel | Format | Title / hook | With presenter | Status |','|---|---|---|---|---|---|---|---|']
    for r in rows:
        if r['week']==w: L.append(f"| {r['day']} {r['date'][5:]} | {r['type']} | {r['pillar']} | {r['funnel']} | {r['format']} | {r['title_hook']} | {r['with_presenter']} | {r['status']} |")
    L.append('')
L+=['## Talking-head scripts ready (pick any)','']+[f"- {x['src']}: {x['title']} ({x['pillar']}, {x['funnel']}){'. '+x['note'] if x['note'] else ''}" for x in pool]+['','## Left out','']+[f"- {x['src']}: {x['title']}. {x['why']}" for x in left]+['','## Already posted on @8x.business','']+['- '+x for x in posted]+['','## Notes','']+['- '+n for n in NOTES]
open(base+'.md','w',encoding='utf-8').write('\n'.join(L))
from docx import Document
from docx.enum.section import WD_ORIENT
doc=Document(); sec=doc.sections[0]; sec.orientation=WD_ORIENT.LANDSCAPE; sec.page_width,sec.page_height=sec.page_height,sec.page_width
doc.add_heading('8x.business Instagram calendar, 14 Dec 2026 to 12 Jan 2027',0); doc.add_paragraph(RULE); doc.add_paragraph('Slots 2 and 3: 12 posts per pillar, never the same pillar twice in a day. The talking-head pillar depends on which script gets shipped.')
for w in range(1,6):
    doc.add_heading(f'Week {w}',1); t=doc.add_table(rows=1,cols=7); t.style='Light Grid Accent 1'
    for c,h in zip(t.rows[0].cells,['Date','Slot','Pillar','Funnel','Title / hook','With presenter','Status']): c.text=h
    for r in rows:
        if r['week']==w:
            for c,v in zip(t.add_row().cells,[f"{r['day']} {r['date'][5:]}",r['type'],r['pillar'],r['funnel'],r['title_hook'],r['with_presenter'],r['status']]): c.text=v
doc.add_heading('Talking-head scripts ready (pick any)',1)
for x in pool: doc.add_paragraph(f"{x['src']}: {x['title']} ({x['pillar']}, {x['funnel']})"+('. '+x['note'] if x['note'] else ''),style='List Bullet')
doc.add_heading('Left out',1)
for x in left: doc.add_paragraph(f"{x['src']}: {x['title']}. {x['why']}",style='List Bullet')
doc.add_heading('Already posted on @8x.business',1)
for x in posted: doc.add_paragraph(x,style='List Bullet')
doc.add_heading('Notes',1)
for n in NOTES: doc.add_paragraph(n,style='List Bullet')
doc.save(base+'.docx')
txt=open(base+'.md',encoding='utf-8').read(); assert '\u2014' not in txt
print(os.listdir(out))
