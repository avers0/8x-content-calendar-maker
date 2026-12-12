# 8x.business Instagram content calendar maker

Website: https://avers0.github.io/8x-content-calendar-maker/

A month-long Instagram calendar for 8x.business (14 Dec 2026 to 12 Jan 2027), plus the scripts and the handoff for building the same kind of calendar for any other brand.

## What's here

| File | What it is |
|---|---|
| `HANDOFF_content-calendar-maker.md` | How to build this calendar for any brand: inputs, structure, steps, rules, QA |
| `calendar.html` | The interactive calendar page. Open it in a browser. |
| `8x_business_IG_calendar_14Dec-12Jan.xlsx / .docx / .md / .json` | The same calendar as files |
| `tools/cal5.py` | Builds the calendar data (`tools/cal5.json`): pillar balance, slot rules, date windows |
| `index.html`, `handoff.html` | The website home page and the rendered handoff. Rebuild with `py -3 tools/site.py` |
| `tools/out5.py` | Writes the xlsx, docx, md and json from `cal5.json` |

## How the calendar works

- 3 slots a day, 2 go out:
  - slot 1: talking-head reel, picked from the ready scripts
  - slot 2: a carousel on Tue/Thu, a motion-graphic reel on other days
  - slot 3: an informative faceless reel
- With a presenter: slot 1 + slot 2 (weekdays) or slot 1 + slot 3 (weekends). Without one: slots 2 and 3.
- Slots 2 and 3 have 12 posts per pillar, and never share a pillar on the same day.

## Rebuild

```bash
cd tools
py -3 cal5.py   # writes cal5.json and prints the pillar counts
py -3 out5.py   # writes the xlsx, docx, md and json
```

`out5.py` needs `openpyxl` and `python-docx`. To adapt the calendar to another brand, see section 6 of the handoff.
