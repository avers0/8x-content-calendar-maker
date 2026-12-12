# Handoff: Instagram content calendar maker (any vertical)

How the 8x.business calendar (14 Dec 2026 to 12 Jan 2027) was built, written so the same method works for any brand or vertical. Swap in the new brand's inputs, follow the steps, and run the same checks.

Reference build: `Downloads/8x-business-ig-calendar/`
- `calendar.html`: the interactive page (also published as a Claude artifact)
- `8x_business_IG_calendar_14Dec-12Jan.xlsx / .docx / .md / .json`: the same calendar as files
- `tools/cal5.py`: builds the calendar data (`cal5.json`)
- `tools/out5.py`: writes the xlsx, docx, md and json from that data

---

## 1. Inputs to collect before building

| Input | What you need | 8x example |
|---|---|---|
| Brand and audience | What the brand sells, to whom, and the words it never uses | B2B creator marketplace + Echo (AI voice twin). Never say "agency". |
| Platform | One platform only, unless told otherwise | Instagram only (whiteboard said X/IG/FB, cut to IG) |
| Pillars and split | 4-5 pillars with percentages, and what each one means (ask, don't read it off the name) | Go viral for brands / for influencers, earn money, ghostwriting/Echo, pitching = 8x pitching itself + case studies |
| Date range | Start and end dates, posts per day | 30 days, 2 posts a day |
| Written scripts | Every script doc, with reviewer comments | v1/v2/v3 script docs; Ayesha's comments |
| Research library | Reference reels, formats, hooks, CTAs | LinkedIn reel research + creator hunt |
| The live account | Every post already published | @8x.business, 12 posts (4-12 Dec) |
| House rules | Banned words, number rules, caption format, CTA rules, design specs | No client names, no exact numbers, no em dashes; carousels 1440x1800 |
| Presenter | Is someone on camera for sure? | Unsure, so slots were built to work either way |

Ask for anything missing. Do not guess pillars or house rules.

---

## 2. Calendar structure (the part that carries over)

**Three slots a day, two go out.**

| Slot | What | Needs a presenter? |
|---|---|---|
| 1 | Talking-head reel | Yes |
| 2 | Informative carousel on 2 fixed weekdays (Tue/Thu), a motion-graphic reel on every other day | No |
| 3 | Informative faceless reel | No |

- **With a presenter:** slot 1 plus slot 2 on weekdays, or slot 1 plus slot 3 on weekends.
- **Without a presenter:** slots 2 and 3. The month still ships 2 posts a day.

**Slot 1 is open, not dated.** Each day reads "Depends on what gets shipped". The ready scripts sit in a pick list next to the calendar, with any deadlines noted (for example "post before 20 Dec"). The person filming picks what's ready. Do not lock script topics to dates.

**Carousels are a few a week, not daily.** On every other day slot 2 is a motion-graphic reel, so most days are reels only.

**Balance the pillars over slots 2 and 3** (60 posts, so 12 per pillar for 5 pillars). Never use the same pillar twice in one day. Slot 1's pillar depends on which script gets shipped, so leave it out of the balance.

---

## 3. Steps

1. **Read the brand inputs** (section 1). Save the pillar split and house rules somewhere the next session can find them.
2. **Audit the live account.**
   - Open the profile and list every post: date, type, topic, hook, CTA.
   - Logged out, Instagram shows about 12 posts. Read captions from each post page's `og:description`.
   - For carousels, step through `?img_index=N` and note how each slide is built.
   - Write down two things: (a) the topics already covered, (b) the informative style the account already uses.
3. **Collect the scripts.**
   - Read every script doc and its comments. Any script with a reviewer comment is out, not on hold, unless the user says otherwise.
   - Drop scripts that repeat a posted topic.
   - Drop scripts the brand doesn't want (for 8x: outreach, how-to-pitch, media kits, brand-deal skits).
   - The rest is the slot 1 pick list.
4. **Write the informative carousels** in the account's own house style (section 4). Use only topics the account already covers for its core buyer.
5. **Write the motion-graphic reels** (about 20). These are teach-lists, step-by-steps and explainers across the pillars, sourced from the research library. Note any dates (holiday, year-end).
6. **Write the faceless reels** (30). Keep them informative: screen recording + voiceover, text over b-roll, kinetic text, or a before/after split. No POV skits or meme reels unless the user asks for satire.
7. **Arrange.** Run a backtracking solver (`tools/cal5.py`):
   - Carousels go only on the fixed weekdays.
   - Slot 2 and slot 3 never share a pillar on the same day.
   - Respect each item's date window.
   - Check that each pillar lands on 12.
8. **Check repeats and bans** across all slots: posted topics, overlap between slots, banned words, em dashes, client names, exact numbers.
9. **Output.**
   - xlsx with tabs: Calendar, Talking-head scripts, Left out, Already posted, Mix.
   - docx, md and json.
   - The interactive page:
     - presenter switch, pillar and slot filters, a post detail panel, mix bars;
     - the pick list, the left-out list and the posted list;
     - notes.
   - Preview the page locally, then publish it as an artifact.
10. **Hand back.** List what changed, what was left out and why, and what still needs input (real stats, facts to check, campaign data).

---

## 4. How to copy an account's informative style

Don't invent a carousel format. Study the account's best informative posts slide by slide and write down the pattern. For 8x it was:

1. **Cover:** a source label ("From our LinkedIn network data") and one big stat.
2. **3 numbered steps,** each with a UI mockup (a LinkedIn comment, profile or post) and sometimes a small bar chart.
3. **A TEMPLATE box** the reader can copy, e.g. `Comment "[word]" and I'll send [the exact thing]`.
4. **Close:** the brand's pitch in 3 steps, "Link in bio", and a send line ("Send this to whoever writes your posts").
5. 5-6 slides, brand colours, the same typeface.

Each carousel brief should spell out the stat to pull, the 3 steps, and the template. The stat must come from real data. Mark it "needs stat" until it does.

---

## 5. Rules learned from feedback (apply to every vertical)

- A script with a reviewer comment is removed, not parked in a bank.
- Check the live account first. Nothing in the calendar should repeat a posted topic, even from another angle.
- Informative means the account's own topics for its core buyer, not side topics (8x: no media kits, no creator-pricing carousels).
- No outreach or how-to-pitch posts unless the brand asks for them.
- Faceless reels teach. Skits only if asked.
- Carousels only a few days a week. Motion-graphic reels fill the rest.
- The talking-head slot stays open: a ready list, not fixed topics per date.
- An "earn money" pillar for 8x means how to earn as a LinkedIn creator from B2B brands, the way 8x works (paid posts, series, ghostwriting, what brands check). Every post must tie back to what the brand sells: no generic creator tips like newsletters or the Services page, not the brand side of a deal. Platform payout rules change: mark those posts "check facts".
- A "pitching" or "sales" pillar means the brand pitching itself (what it does, who it's for, how it works, anonymised case studies), not teaching the audience to pitch. Space these out: never on back-to-back days.
- No data claims you can't back up. Leave a "needs stat" or "check facts" flag.

---

## 6. Adapting to a new vertical

1. Copy `tools/cal5.py`. Replace the lists:
   - `PN`: pillar names.
   - `TH`: ready scripts (source for the pick list).
   - `CA`: carousels.
   - `MG`: motion-graphic reels.
   - `FL`: faceless reels.
   - `LEFT`: left out, with the reason.
   - `POSTED`: already posted.

   Each item is `(pillar, funnel, format, title, reference)`.
2. Set `start` and the carousel weekdays (`d.weekday() in (1,3)`, where Mon=0).
3. Edit `win()` for dated items.
4. Make sure the counts allow an even split: slot 2 + slot 3 items per pillar = 60 / number of pillars.
5. Run `py -3 cal5.py`. It prints pillar counts with and without a presenter, then writes the JSON.
6. Update `RULE` and `NOTES` in `tools/out5.py`, set the output folder and file names, and run it.
7. Rebuild the page:
   - Reuse `calendar.html`: replace the `const D=` data line, plus the header text, notes and pillar colours (`--B --I --M --E --P`).
   - Preview it with `py -3 -m http.server 8765 --bind 127.0.0.1`.
   - Publish as a new artifact.

**Funnel and CTA defaults:**
- TOF satire: tag/send.
- MOF teach: save/comment.
- BOF: DM keyword or "Link in bio".
- Carousels: "Link in bio" + a send line.

**Caption format (8x):** 3 lines, then "Link in bio.", then the brand hashtags. Swap in the new brand's own format.

---

## 7. Open items on the 8x calendar (for reference)

- All 9 carousels need a real stat from network data.
- The 8x case studies (1 carousel, 3 motion-graphic reels, 1 faceless reel) need real 8x campaigns with names removed.
- Check facts in the creator payout reel and the ghostwriter brief carousel.
- Only the 12 newest posts were checked (logged out). If the account has older posts, check those too.
