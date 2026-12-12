import json,sys,datetime,collections; sys.stdout.reconfigure(encoding='utf-8')
PN={'X':'Depends on script','B':'Go viral: brands','I':'Go viral: influencers','M':'Earn money','E':'Ghostwriting / Echo','P':'Pitching / case studies'}
TH=[('B','TOF','Satire','How to look VC-backed on LinkedIn','v1 #1'),
('B','MOF','Year-end audit','The year-end LinkedIn check: before you set 2027 targets, do this','Reel 3 (2-scripts). Post before 20 Dec'),
('I','MOF','Explainer','LinkedIn kept a report card on you. Now it\'s hiding it.','v1 #11. Trending topic, post by 21 Dec'),
('B','MOF','Teach-list','If your startup is too boring for LinkedIn','v2 #3'),
('B','TOF','Satire','The art of the funding announcement','v1 #8'),
('I','TOF','Says-about-you','What your comment keyword says about you','v3 #1. Near the 11 Dec comment-bait carousel, satire angle'),
('B','TOF','Says-about-you','What your LinkedIn banner says about you as a founder','v1 #2'),
('E','MOF','Contrarian','Your best hire won\'t come from a job board','v2 #9'),
('I','TOF','Aura-farm satire','How to aura farm in your LinkedIn comments','v3 #2'),
('P','MOF','Tier list','Tier list: getting investors\' attention on LinkedIn','v1 #4'),
('M','MOF','Teach-list','Getting clients on LinkedIn 101','v1 #6'),
('B','TOF','Tier list','Tier list: LinkedIn post formats','v3 #3'),
('B','TOF','Silent question','Silent question for investors','v1 #5'),
('E','MOF','Playbook','The playbook: one sales call, a week of posts','v2 #8. Follows up the 7 Dec "stories stuck in sales calls" reel'),
('I','MOF','101','Planning your LinkedIn for 2027: a 101','v1 #7'),
('B','TOF','Prediction','2027 prediction: buyers check the founder\'s LinkedIn before the website','v1 #3'),
('E','TOF','Prediction','2027 prediction: LinkedIn labels AI-written posts','v2 #5'),
('E','MOF','Tier list','Tier list: founder LinkedIn headlines','v2 #6'),
('I','TOF','Versus','LinkedIn vs X: where do founders farm more aura?','v2 #2'),
('I','TOF','Ten out of ten','Ten out of ten ways to LARP as a founder','v2 #4'),
('I','TOF','Ten out of ten','Ten out of ten ways to get more comments, progressively more niche','v1 #9'),
('B','MOF','Watch me fix','Watch me fix a founder\'s launch post','v2 #7'),
('B','TOF','Satire list','Five things founders can lie about on LinkedIn','v2 #1'),
('M','BOF','Playbook','Steal this playbook that we use to get founders on a call','v1 #12'),
('B','MOF','Playbook','Turn your best text post into a document','v3 #8'),
('B','MOF','Watch me cook','Watch me cook a LinkedIn plan for a startup I made up','v1 #10'),
('E','BOF','Comparison','Ghostwriter, agency or AI tool: which to pay for','v2 #11'),
('P','BOF','Playbook','Steal our launch-week playbook','v3 #10'),
('P','BOF','Product explainer','What\'s in our Monday leaderboard, and what we leave out','v2 #12'),
('P','BOF','Product explainer','What the first 30 days with 8x look like','v2 #10')]
CF='Data carousel: network-data pill + 1 stat, 3 steps with LinkedIn mockups and a TEMPLATE box, 8x close'
CA=[('P','MOF',CF,'How 8x gets your launch in front of buyers: 3 steps','8x self-pitch. Stat: creator posts vs the brand\'s own post, buyer comments. Steps: we pick creators / they post / you approve. Template brief line'),
('I','MOF',CF,'Hooks that held up: 3 first lines that beat the author\'s usual post','Stat: lift vs author average. Steps: a number / a named person / a before-after. Template per hook'),
('E','MOF',CF,'Why AI-drafted posts get scrolled past: 3 edits','Stat: dwell or comments, AI-sounding vs edited posts. Steps: cut the warm-up line / add one number from your week / end on one question'),
('B','MOF',CF,'"We\'re thrilled to announce" gets skipped: 3 openers that work','Stat: announcement posts that open with "thrilled". Steps: open on the customer / open on the number / open on the problem'),
('P','MOF',CF,'How 8x matches creators to a B2B brand: 3 checks','8x self-pitch. Stat: share of creator audiences with buyer titles (check). Steps: buyer titles in their audience / topic fit / comment quality. Template'),
('B','MOF',CF,'Turn a customer win into a post buyers trust: 3 parts','Stat: customer-story posts naming the problem vs not. Steps: the problem in their words / what changed / one number. Template'),
('B','MOF',CF,'Team spotlight posts buyers care about: 3 parts','Stat: spotlight posts naming the customer problem the person solves vs not. Steps: what they fix / one story / one number. Template'),
('E','MOF',CF,'Brief a ghostwriter in 3 lines','Stat: edits per draft with vs without a brief (check). Steps: how you talk / what you post about / what you never say. Template brief'),
('P','BOF',CF,'Case study: a product launch posted by 8x creators','8x case study, real 8x campaign, anonymised. Steps: the brief / who posted / what came back. No client name, no exact numbers')]
MG=[('P','BOF','Motion graphic','How a launch on 8x runs, day by day','8x self-pitch'),
('I','MOF','Motion graphic','How to write an art-of satire post in 5 steps','dibratto art-of series, pashagrozdov'),
('M','MOF','Motion graphic','Every way creators earn on LinkedIn and X, on one screen','Creator income on LinkedIn/X'),
('I','MOF','Motion graphic','The teach-list post, line by line: hook, number, steps, done','robin_linkerpro, dibratto 101 series'),
('B','TOF','Motion graphic','6 holiday posts B2B brands can ship without getting roasted','Seasonal. Post before 24 Dec'),
('M','MOF','Motion graphic','X creator revenue sharing: who qualifies and how you get paid','Creator income on LinkedIn/X; check platform facts'),
('E','MOF','Motion graphic','Your voice in 7 words: the do and don\'t list to write before anyone writes for you','Echo voice; mitismoments'),
('M','MOF','Motion graphic','From 1,000 followers to your first paid post: the order to do things in','laraacostar, itsmeganlieu'),
('E','MOF','Motion graphic','6 questions that capture how you actually talk','Echo voice interview; ai.sakshii'),
('B','TOF','Motion graphic','2026 on LinkedIn in 6 formats: what B2B brands should keep for 2027','Year-end recap. Post 27-31 Dec'),
('I','MOF','Motion graphic','Post your year-end milestone without it reading like a humblebrag','Year-end. Post 29 Dec-2 Jan'),
('M','MOF','Motion graphic','LinkedIn vs X for creator income: where each one pays','Creator income on LinkedIn/X; check platform facts'),
('I','MOF','Motion graphic','One LinkedIn post, turned into an Instagram reel in 4 steps','Library reels carry over to IG'),
('M','MOF','Motion graphic','Ghostwriting as a side income: what to learn first','starter_story, im_roy_lee'),
('B','MOF','Motion graphic','Nothing to launch this month? 5 posts B2B brands can still ship','dmitrihasideas, andyhillocks'),
('I','MOF','Motion graphic','Your first 30 days of LinkedIn video, week by week','mischacolllins, personalbrandlaunch'),
('P','BOF','Motion graphic','Brief to live post on 8x: what you do, what we do','8x self-pitch'),
('P','BOF','Motion graphic','How one founder\'s post turned into a sales call, step by step','Real 8x campaign, anonymised'),
('P','BOF','Motion graphic','Case study: a feature launch posted by creators in one week','8x case study, real 8x campaign, anonymised'),
('M','BOF','Motion graphic','How creators get paid for B2B posts on 8x','8x marketplace; check payout facts'),
('E','BOF','Motion graphic','Echo in 60 seconds: one voice note in, a week of drafts out','Echo product')]
FL=[('P','BOF','Screen recording + voiceover','Watch a brief go from form to approved post on 8x','8x self-pitch'),
('P','TOF','Kinetic text','What 8x does, in 30 seconds','8x self-pitch'),
('P','MOF','Text over b-roll','4 questions brands ask before their first 8x campaign','8x self-pitch'),
('P','MOF','Text over b-roll','Who 8x is for, and who it isn\'t for','8x self-pitch'),
('P','BOF','Screen recording + voiceover','Case study walkthrough: a launch week on 8x','8x case study, real 8x campaign, anonymised'),
('I','MOF','Screen recording + voiceover','Write a hook with a number in it: 3 examples','Hook research'),
('I','MOF','Text over b-roll','5 LinkedIn post formats you can make without a design tool','Format research'),
('I','MOF','Split screen: before / after','One idea as a text post and as a carousel','Format research'),
('I','MOF','Kinetic text','Why a weekly series beats posting at random','robin_linkerpro, dibratto series'),
('I','MOF','Screen recording + voiceover','Your post analytics: the 3 numbers worth checking','LinkedIn analytics'),
('I','MOF','Text over b-roll','Where to find post ideas when you think you have none','Teach-list format'),
('M','MOF','Kinetic text','5 things you can sell to a LinkedIn audience','Creator income on LinkedIn/X'),
('M','MOF','Screen recording + voiceover','Set up X Subscriptions in 4 steps','Creator income on LinkedIn/X; check platform facts'),
('M','MOF','Screen recording + voiceover','Start a LinkedIn newsletter that can earn: 3 steps','Creator income on LinkedIn/X; check platform facts'),
('M','MOF','Split screen: before / after','One X thread, turned into a paid newsletter issue','Creator income on LinkedIn/X'),
('M','MOF','Screen recording + voiceover','Your X revenue dashboard: the 3 numbers worth checking','Creator income on LinkedIn/X; check platform facts'),
('M','MOF','Text over b-roll','Where your profile should send people who want to pay you','Creator income on LinkedIn/X'),
('E','MOF','Split screen: before / after','A founder\'s voice note vs the post it became','Echo voice angle'),
('E','MOF','Screen recording + voiceover','Spot AI-sounding lines in your own drafts: 5 words to cut','AI slop angle'),
('E','MOF','Kinetic text','How many edit rounds with a ghostwriter is normal','Ghostwriting'),
('E','MOF','Text over b-roll','4 things a founder should never hand to a ghostwriter','Ghostwriting'),
('E','BOF','Screen recording + voiceover','Same brief, Echo vs a plain AI tool, side by side','Echo product'),
('E','BOF','Kinetic text','How Echo learns your voice, in 4 steps','Echo product'),
('E','MOF','Text over b-roll','Post every week without writing every week: a 20-minute routine','Echo, founder time'),
('B','MOF','Screen recording + voiceover','One webinar, turned into 5 LinkedIn posts','Repurpose format'),
('B','MOF','Text over b-roll','4 things B2B brands should stop posting in 2027','Teach-list format'),
('B','MOF','Split screen: before / after','A feature announcement vs a customer-problem post','Brand posts'),
('B','MOF','Kinetic text','A hiring post that buyers read too','Brand posts'),
('B','MOF','Screen recording + voiceover','Turn a support ticket into a LinkedIn post','Repurpose format'),
('B','MOF','Text over b-roll','Event recap posts that don\'t read like a photo dump','Brand posts')]
assert len(TH)==30 and len(CA)==9 and len(MG)==21 and len(FL)==30
start=datetime.date(2026,12,14); days=[start+datetime.timedelta(i) for i in range(30)]
car=[d.weekday() in(1,3) for d in days]; assert sum(car)==9
def win(x,d):
    r=x[4]
    if 'before 24 Dec' in r: return d<=9
    if '27-31 Dec' in r: return 13<=d<=17
    if '29 Dec-2 Jan' in r: return 15<=d<=19
    if 'anonymised' in r: return d>=17
    if 'payout' in r: return d>=22
    return True
S2=CA+MG
def solve(slot,items,ok):
    out=[None]*30; used=[False]*len(items)
    def go(d):
        if d==30: return True
        for k,x in enumerate(items):
            if used[k] or not ok(d,x,k,out): continue
            used[k]=True; out[d]=x
            if go(d+1): return True
            used[k]=False
        return False
    assert go(0); return out
S2o=solve(2,S2,lambda d,x,k,o:((k<9)==car[d]) and win(x,d) and not(x[0]=='P' and d>0 and o[d-1][0]=='P'))
FLo=solve(3,FL,lambda d,x,k,o:x[0]!=S2o[d][0] and win(x,d) and not(x[0]=='P' and (S2o[d][0]=='P' or (d>0 and 'P' in (o[d-1][0],S2o[d-1][0])) or (d<29 and S2o[d+1][0]=='P'))))
def cta(kind,fm,f):
    if kind=='Talking-head reel': return 'Depends on the script'
    if kind=='Carousel': return 'Link in bio + "Send this to whoever writes your posts"'
    if any(x in fm for x in('Satire','Says-about','POV','Meme','Split')): return 'Tag or send to a founder'
    return {'TOF':'Tag or send to a founder','MOF':'Save / comment','BOF':'DM keyword / Link in bio'}[f]
rows=[]
for i,d in enumerate(days):
    we=d.weekday()>=5
    for s,(kind,x) in enumerate([('Talking-head reel',TH[i]),('Carousel' if car[i] else 'Motion-graphic reel',S2o[i]),('Faceless reel',FLo[i])],1):
        p,f,fm,t,ref=x
        if kind=='Talking-head reel': p,f,fm,t,ref='X','-','Talking-head reel','Depends on what gets shipped','Pick any script from the ready list'
        if kind=='Talking-head reel': st='Script ready: pick one'
        elif 'anonymised' in ref: st='To write (needs campaign data)'
        elif 'payout' in ref or '(check)' in ref or 'check platform facts' in ref: st='To write (check facts)'
        elif kind=='Carousel': st='To write (needs network-data stat)'
        else: st='To write'
        pw=(s==1) or (s==2 and not we) or (s==3 and we)
        rows.append(dict(date=d.isoformat(),day=d.strftime('%a'),week=i//7+1,slot=s,type=kind,pillar=PN[p],funnel=f,format=fm,title_hook=t,cta=cta(kind,fm,f),reference=ref,status=st,
            with_presenter='Post' if pw else 'Spare',without_presenter='-' if s==1 else 'Post'))
c=lambda k:dict(collections.Counter(r['pillar'][:14] for r in rows if k(r)))
print('all',c(lambda r:1));print('with',c(lambda r:r['with_presenter']=='Post'));print('without',c(lambda r:r['without_presenter']=='Post'))
LEFT=[('v1 #13','Five uncomfortable facts about hiring a LinkedIn ghostwriter','Removed: Ayesha\'s note ("sells what?")'),
('v1 #14','Before you pay a LinkedIn creator to post about your startup','Removed: Ayesha\'s note (trial post is not how 8x works)'),
('v1 #15','I dare you to post on X every day for a month','Removed: Ayesha\'s note (day nineteen line)'),
('v3 #4','2027 prediction: the comment-for-the-PDF post dies','Repeat: 11 Dec carousel "Why comment-bait posts get zero takers"'),
('v3 #5','Watch me fix a comment-for-the-PDF post','Repeat: 11 Dec carousel'),
('v3 #7','If you ask for a comment, answer it','Repeat: 11 Dec carousel'),
('v3 #9','Give away your product, not a PDF','Repeat: 11 Dec carousel'),
('v3 #6','Playbook: write longer LinkedIn posts','Repeat: 12 Dec mythbusting carousel ends on "write long"'),
('Reel 1','Why your LinkedIn gets likes, not clients','Repeat: 8 Dec carousel "Fix 3 spots on your LinkedIn profile"'),
('Reel 2','LinkedIn is grading you','Duplicate of v1 #11'),
('v1 #12','Steal this playbook that we use to get founders on a call','Removed: outreach / how-to-pitch topic'),
('v1 #4','Tier list: getting investors\' attention on LinkedIn','Removed: how-to-pitch topic')]
POSTED=['12 Dec carousel: Mythbusting LinkedIn advices (tip that held up: write long)','11 Dec carousel: Why comment-bait posts get zero takers','10 Dec reel: 3 things (team posting, Echo)','10 Dec reel: Before you boost (company page reach, Echo)','9 Dec carousel: Find buyers in other people\'s comments','8 Dec reel: Your team is not lazy (Echo)','8 Dec carousel: Fix 3 spots on your LinkedIn profile','7 Dec reel: Stop paying for reach','7 Dec reel: On your payroll (stories stuck in sales calls)','6 Dec reel: Company page is not enough','4 Dec reel: Pipeline from stranger to client','4 Dec reel: Comment POSTS for the full guide']
POOL=[x for x in [dict(src=x[4].split('.')[0],pillar=PN[x[0]],funnel=x[1],title=x[3],note=(x[4].split('. ',1)[1] if '. ' in x[4] else '')) for x in TH] if x['src'] not in ('v1 #12','v1 #4')]
json.dump({'pool':POOL,'rows':rows,'left_out':[dict(src=a,title=b,why=c_) for a,b,c_ in LEFT],'posted':POSTED},open('cal5.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for r in rows:
    if r['slot']==2: print(r['date'][5:],r['day'],r['type'][:5],r['pillar'][:10],r['title_hook'][:55])
