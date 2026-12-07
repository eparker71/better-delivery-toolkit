#!/usr/bin/env python3
"""Generate news.html: recent events in delivery management, what each could mean, and which roles it touches.

NEWS below is the content, curated by hand. Each item needs a source you have read; write it in our own words, say
what's a vendor's claim or a forecast, and offer ways to try that differ in kind. Role ids come from ROLES and tool
keys from TOOLS in build_roles.py. When you refresh the page, drop stale items, set CHECKED, and re-run build_all.py.

Run:  python3 _generator/build_news.py
"""
import re
import sys
from datetime import date
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402  (where each file lives; see paths.py)
from build_roles import TOOLS, ROLES, FONT_URL  # noqa: E402
from brand import ACCENT, NAVY, CREDIT  # noqa: E402

CHECKED = date(2026, 12, 4)  # the day the items were last checked against their sources
STALE_DAYS = 60              # after this, the page says it may be out of date

# (id, sort date, date shown, headline, what happened, why it matters, [ways to try], [role ids], [tool keys],
#  [(source name, url)])
NEWS = [
    ("pmi-summit", "2026-10-22", "22 October 2026", "PMI adds an agentic AI course and a new certification",
     "At its Global Summit in Detroit, PMI announced the Advanced Project Leader (APL)™ certification for experienced "
     "project professionals and a course on agentic AI with a hands-on build lab, among other offerings.",
     "A sign that project roles are expected to work alongside AI agents, and to lead more of the decisions around them.",
     ["List which of your reporting and tracking tasks an agent could draft, and who would check each one.",
      "Before choosing a course, name one decision you want to get better at, and see which option helps with it."],
     ["pm", "program", "portfolio"], ["ai-delivery", "raci"],
     [("PMI press release", "https://finance.yahoo.com/technology/ai/articles/ai-fluency-plus-human-judgment-140000418.html")]),
    ("nng-ux", "2026-10-23", "23 October 2026", "UX survey: AI is widely available, and feelings are mixed",
     "Nielsen Norman Group reported on 521 UX practitioners surveyed in August and September. Over 99% had generative AI "
     "tools at work; output quality (54%) and data security or privacy (50%) were leading barriers. It was a convenience "
     "sample, so treat the figures as indicative.",
     "Faster work isn't the same as better research or design, and some people are uneasy about their role.",
     ["Pick one research task and compare an AI-assisted version with your usual one, judging quality as well as time.",
      "Ask the team which parts of the work they want to keep doing by hand, and why."],
     ["ux", "product"], ["ai", "ost"],
     [("Nielsen Norman Group", "https://nngroup.com/articles/ai-in-ux-survey-26/")]),
    ("gartner-2027", "2026-10-20", "20 October 2026", "Gartner's 2027 trends include controls for coding agents",
     "Gartner's technology trends for 2027 include an “AI coding agent harness”, a control layer with checks and feedback "
     "around autonomous coding, and identity for AI agents. It forecasts that by 2028 a quarter of enterprise security "
     "breaches will trace back to abuse of agents. That is a prediction, reported here from trade coverage.",
     "As agents write more code, the checks around them and the access they hold become design decisions.",
     ["List every agent that can change code or data, with what it can reach and how to switch it off.",
      "Choose one check a change must pass whoever wrote it, and automate it."],
     ["arch", "eng", "leader", "qa"], ["ai-delivery", "quality-tradeoffs", "pipeline"],
     [("Network World", "https://www.networkworld.com/article/4238030/gartners-top-tech-trends-for-2027-expand-and-constrain-ai-capabilities.html")]),
    ("scrum-ai", "2026-09-10", "10 September 2026", "Scrum.org adds an AI course for product teams",
     "Scrum.org added a self-paced course and certification, AI Fluency for Product Team Members. Earlier in the year, a "
     "survey of 289 agile practitioners published on its blog found that 83% used AI tools, while 15% had received formal "
     "training on using AI in agile work.",
     "Many people are working it out for themselves, so habits can differ widely inside one team.",
     ["Have each person show one way they use AI, and one time it misled them.",
      "Agree which tasks are encouraged, which need care and which are off limits, then review it in a month."],
     ["sm", "coach", "po", "team", "ux"], ["ai", "pairing"],
     [("Course announcement", "https://trainingindustry.com/press-release/artificial-intelligence/scrum-org-launches-new-online-training-course-and-certification-ai-fluency-for-product-team-members/"),
      ("Practitioner survey", "https://www.scrum.org/resources/blog/ai4agile-practitioners-report-2026")]),
    ("cra-reporting", "2026-09-11", "11 September 2026", "EU Cyber Resilience Act reporting duties have started",
     "Manufacturers of products with digital elements must now report actively exploited vulnerabilities and severe "
     "incidents: an early warning within 24 hours of becoming aware and a fuller notification within 72 hours, through "
     "ENISA's reporting platform.",
     "Those clocks are short. Whether you're in scope, and who reports, need settling before an incident.",
     ["Ask your legal or security contact whether your products are in scope, and write the answer down.",
      "Rehearse a made-up exploited vulnerability: who notices, who decides, who files, and how long it takes."],
     ["ops", "eng", "arch", "qa", "product", "rte"], ["incident", "raci", "release"],
     [("European Commission", "https://digital-strategy.ec.europa.eu/en/policies/cra-reporting")]),
    ("dora-pause", "2026-09-03", "3 September 2026", "DORA paused its annual survey",
     "The DORA research team said it will not run its annual survey or publish a 2026 State of AI-assisted Software "
     "Development report, and is exploring other ways to respond to changes more quickly.",
     "There's no new yearly benchmark from DORA, so comparing a team with its own past matters more.",
     ["Chart your own delivery measures for the last six months and talk about the trend, not the ranking.",
      "Pair each speed measure with a stability one, so a gain in one can't hide a loss in the other."],
     ["eng", "sm", "coach", "rte", "leader", "team"], ["delivery-metrics", "cd-health", "metrics"],
     [("LeadDev", "https://leaddev.com/reporting/whats-next-for-dora")]),
    ("ai-act", "2026-07-27", "27 July 2026", "EU AI Act: high-risk dates moved later",
     "An amending regulation (EU) 2026/1744 came into force, moving obligations for stand-alone high-risk AI systems to "
     "2 December 2027, and for AI built into regulated products to 2 August 2028. Transparency duties still applied from "
     "2 August 2026, with a transition to 2 December 2026 for marking the output of some existing generative systems.",
     "Later isn't cancelled, and some duties already apply. Check your own position with someone qualified.",
     ["List the places your product or process uses AI, and mark any that affect people's jobs, credit, health or rights.",
      "Put the dates on your roadmap or risk log with an owner, working back from when changes would need to start."],
     ["leader", "product", "pm", "program", "portfolio", "arch", "po"], ["ai-delivery", "roadmap", "raid"],
     [("Cloud Security Alliance research note", "https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-high-risk-deadline-omnibus-20260/")]),
    ("ai-safe", "2026-06-23", "23 June 2026", "Scaled Agile released AI-Native SAFe",
     "Scaled Agile unveiled AI-Native SAFe, which includes a dedicated “AI value architect” role to guide teams while "
     "weighing cost, ethics, legal and risk concerns.",
     "Organisations using SAFe may start asking what changes for their release trains.",
     ["Before adopting any role, write down the problem it would solve here and who handles it today.",
      "Try one practice on one team for a planning interval, with a measure agreed first."],
     ["rte", "program", "coach", "portfolio", "arch"], ["ctp", "ai-delivery", "experiment"],
     [("Scaled Agile press release", "https://sg.finance.yahoo.com/news/scaled-agile-releases-ai-native-130300669.html")]),
    ("product-ai", "2026-06-01", "June 2026, updated October", "Product leaders: AI is everywhere, benefit is less clear",
     "Product Institute's State of AI in Product surveyed 309 product leaders in April and May. Almost every organisation "
     "used AI, but 36% said it was strengthening how their organisation works. Respondents chose to take part, so it is a "
     "snapshot rather than a representative sample.",
     "Using a tool and getting better results from it are different things, and only the second is worth reporting.",
     ["Name one product outcome AI use should improve, record where it is now, and check in eight weeks.",
      "Treat the next AI idea as a bet, with a stop rule agreed before building."],
     ["product", "po", "leader"], ["bet", "value", "okr"],
     [("Product Institute", "https://productinstitute.com/resources/reports/state-of-ai-in-product-2026")]),
    ("atlassian-agents", "2026-05-06", "6 May 2026", "Jira can assign work to AI agents",
     "Atlassian announced the general availability of agents in Jira: teams can assign work to its own and other "
     "companies' agents, and the company says each agent interaction can be audited.",
     "Boards, WIP limits and “who owns this?” now have to cover work that no person is doing directly.",
     ["Give every item assigned to an agent a named person who answers for it.",
      "Count agent items against WIP limits, and watch how long they wait for review."],
     ["sm", "po", "team", "eng", "rte", "pm"], ["kanban", "ai", "ageing"],
     [("Atlassian", "https://www.atlassian.com/blog/company-news/founder-update-team-26")]),
    ("dora-roi", "2026-05-11", "May 2026", "DORA: AI amplifies what's already there",
     "DORA's report on the return from AI-assisted development calls AI an amplifier, and expects a temporary dip in "
     "productivity while people learn, check more output and adapt their processes.",
     "Weak tests and slow reviews limit the gain, and an early dip is easier to ride out if people expect it.",
     ["Find where work queues today, and fix that before adding tools that produce more of it.",
      "Tell sponsors what you expect to get worse first, and the date you'll look again."],
     ["leader", "eng", "portfolio", "program", "coach", "qa", "ops"], ["constraint", "pipeline", "testing"],
     [("InfoQ", "https://www.infoq.com/news/2026/05/dora-roi-ai-assisted-dev-report/")]),
    ("gallup", "2026-04-01", "2026 report, on 2025", "Manager engagement has fallen sharply",
     "Gallup's State of the Global Workplace reports that global employee engagement fell to 20% in 2025, and manager "
     "engagement from 27% to 22% in a year.",
     "The people expected to carry change through may have less to give than they did.",
     ["Ask managers what they could stop doing, and remove one thing within a fortnight.",
      "Check team health on a few questions, and act on one answer before asking again."],
     ["leader", "eng", "ops", "sm", "coach", "program"], ["health", "motivation", "delegation"],
     [("Gallup", "https://www.gallup.com/workplace/349484/state-of-the-global-workplace.aspx")]),
]

ROLE_IDS = [r[0] for r in ROLES]
for _id, _d, _shown, title, _what, _why, tries, roles, keys, sources in NEWS:
    assert len(tries) >= 2 and sources, f"{title}: needs two ways to try and a source"
    for r in roles:
        assert r in ROLE_IDS, f"{title}: unknown role {r}"
    for k in keys:
        assert k in TOOLS, f"{title}: unknown tool {k}"
    assert date.fromisoformat(_d) <= CHECKED, f"{title}: dated after CHECKED"
assert len({n[0] for n in NEWS}) == len(NEWS), "duplicate news id"
for r in ROLE_IDS:
    assert sum(r in n[7] for n in NEWS) >= 2, f"fewer than two news items for role {r}"


def home_line():
    """Put the newest headline on the home page, under "Try this today". It shows only while the news is fresh."""
    newest = max(NEWS, key=lambda n: n[1])
    nid, shown, title = newest[0], newest[2], newest[3]
    block = (
        '<!-- news:line --><style>.newsline{margin:10px 0 0;font-size:13px;line-height:1.5;color:var(--muted);}'
        '.newsline[hidden]{display:none;}.newsline b{font:600 9.5px \'Geist Mono\',monospace;letter-spacing:.14em;'
        'text-transform:uppercase;color:#9A3412;margin-right:8px;}.newsline a{color:var(--ink);}.newsline a:hover{color:#9A3412;}'
        '@media print{.newsline{display:none;}}</style>'
        f'<p class="newsline daily" hidden><b>In the news</b><a href="news.html#{nid}">{escape(title)}</a> · {escape(shown)} · '
        '<a href="news.html">All delivery news →</a></p>'
        f'<script>if(Date.now()-Date.UTC({CHECKED.year},{CHECKED.month - 1},{CHECKED.day})<={STALE_DAYS}*864e5)'
        'document.querySelector("p.newsline").hidden=false;</script><!-- /news:line -->\n')
    s = re.sub(r"<!-- news:line -->.*?<!-- /news:line -->\n?", "", paths.read_index(), flags=re.S)
    s, n = re.subn(r"<!-- /nudge:banner -->\n?", lambda m: "<!-- /nudge:banner -->\n" + block, s, count=1)
    assert n == 1, "index.html has no “Try this today” banner to put the news line under"
    paths.write_page("index.html", s)


def build():
    short = {r[0]: r[1].split(" / ")[0] for r in ROLES}
    chips = '<button type="button" data-role="" aria-pressed="true">Everyone</button>' + "".join(
        f'<button type="button" data-role="{r}" aria-pressed="false">{escape(short[r])}</button>' for r in ROLE_IDS)
    items = []
    for nid, _d, shown, title, what, why, tries, roles, keys, sources in sorted(NEWS, key=lambda n: n[1], reverse=True):
        who = " · ".join(escape(short[r]) for r in ROLE_IDS if r in roles)
        tools = " · ".join(f'<a href="{TOOLS[k][1]}">{escape(TOOLS[k][0])}</a>' for k in keys)
        srcs = " · ".join(f'<a href="{escape(u)}" rel="noopener">{escape(n)}</a>' for n, u in sources)
        ways = "".join(f"<li>{escape(t)}</li>" for t in tries)
        items.append(
            f'<section class="news" id="{nid}" data-roles="{" ".join(roles)}"><p class="when">{escape(shown)}</p>'
            f'<h2>{escape(title)}</h2><p>{escape(what)}</p><p><b>Why it matters:</b> {escape(why)}</p>'
            f'<p class="lbl">Ways to try</p><ul>{ways}</ul><p class="tools"><b>In the toolkit:</b> {tools}</p>'
            f'<p class="meta"><b>Source:</b> {srcs}</p><p class="meta"><b>Most relevant to:</b> {who}</p></section>')
    checked = f"{CHECKED.day} {CHECKED:%B %Y}"
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Delivery News</title>
<link rel="stylesheet" href="{FONT_URL}">
<style>
:root{{--accent:{ACCENT};--navy:{NAVY};--ink:#1E293B;--muted:#5B6B82;--rule:#E2E8F0;}}
*{{box-sizing:border-box;}}
html,body{{margin:0;background:#F1F5F9;}}
body{{font-family:'Geist',Inter,system-ui,sans-serif;color:var(--ink);font-size:14px;line-height:1.55;}}
header{{background:var(--navy);border-top:4px solid var(--accent);color:#fff;padding:36px 16px 24px;}}
.wrap{{max-width:900px;margin:0 auto;padding:0 16px;}}
h1{{font:600 37px/1.05 'Geist',Inter,system-ui,sans-serif;letter-spacing:-.015em;margin:0 0 8px;}}
header p{{color:#94A3B8;margin:0 0 10px;max-width:720px;}}
header a.back{{color:#94A3B8;font:500 12.5px 'Geist',system-ui,sans-serif;}}
header .checked{{color:#FDBA74;font:500 11px 'Geist',system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;margin:0;}}
main{{padding:18px 0 48px;}}
.roles{{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 6px;}}
.roles button{{font:500 12.5px 'Geist',system-ui,sans-serif;color:var(--ink);background:#fff;border:1px solid #CBD5E1;border-radius:999px;padding:6px 12px;cursor:pointer;white-space:nowrap;}}
.roles button[aria-pressed="true"]{{background:#C2410C;border-color:#C2410C;color:#fff;}}
#count{{color:var(--muted);font-size:13px;margin:6px 0 12px;}}
#stale{{background:#FEF3C7;border:1px solid #FCD34D;color:#78350F;border-radius:8px;padding:10px 14px;margin:0 0 12px;}}
.news{{background:#fff;border:1px solid var(--rule);border-left:4px solid #1E3A8A;border-radius:10px;padding:16px 20px;margin:0 0 12px;scroll-margin-top:12px;}}
.news h2{{font:600 21px/1.15 'Geist',Inter,system-ui,sans-serif;letter-spacing:-.015em;margin:0 0 6px;}}
.news p{{margin:0 0 7px;}}
.news ul{{margin:0 0 8px;padding-left:18px;}}
.when,.lbl{{font:600 11px 'Geist',system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:#9A3412;margin:0 0 3px !important;}}
.news .tools,.news .meta{{font-size:13px;}}
.news .meta{{color:var(--muted);margin:0 0 2px;}}
.news a,.note a{{color:#9A3412;}}
.note{{background:#fff;border:1px solid var(--rule);border-radius:8px;padding:14px 18px;margin-top:22px;font-size:13px;}}
footer{{font:11.5px 'Geist',system-ui,sans-serif;color:#5B6B82;text-align:center;padding:0 16px 32px;}}
[hidden]{{display:none !important;}}
@media (max-width:700px){{.roles{{flex-wrap:nowrap;overflow-x:auto;padding-bottom:6px;}}}}
@media print{{header{{padding:16px;}} .roles{{display:none;}} .news{{break-inside:avoid;}}}}
</style>
</head>
<body>
<header><div class="wrap">
  <a class="back" href="index.html">← All tools</a>
  <h1>Delivery News</h1>
  <p>Recent events that touch how teams deliver: what happened, why it might matter, and different ways to respond. Pick your role to narrow the list. It's a hand-picked selection, not a news feed, and the ways to try are there to adapt.</p>
  <p class="checked">Last checked {checked}</p>
</div></header>
<main><div class="wrap">
<p id="stale" hidden>These items were last checked on {checked}. Newer events won't be here, and some may have changed.</p>
<div class="roles" role="group" aria-label="Filter by role">{chips}</div>
<p id="count" aria-live="polite">{len(NEWS)} items, newest first.</p>
{chr(10).join(items)}
<div class="note"><p>Summaries are in our own words; follow the source before relying on a figure or date. Several sources are announcements by the organisation concerned, and forecasts are not facts. Nothing here is legal advice. PMI® is a registered trademark, and Advanced Project Leader (APL)™ a trademark, of Project Management Institute, Inc.; SAFe® is a registered trademark of Scaled Agile, Inc. Other names belong to their owners. This toolkit isn't affiliated with or endorsed by any of them. Know of something that should be here? <a href="https://github.com/eparker71/better-delivery-toolkit/issues">Open an issue</a>.</p></div>
</div></main>
<footer>{escape(CREDIT)}</footer>
<script>
(function(){{
  var buttons=[].slice.call(document.querySelectorAll('.roles button')),items=[].slice.call(document.querySelectorAll('.news'));
  function show(){{
    var m=location.hash.match(/^#role=(\\w+)$/),role=m?m[1]:'';
    if(!buttons.some(function(b){{return b.dataset.role===role;}}))role='';
    var n=0;
    items.forEach(function(i){{var on=!role||i.dataset.roles.split(' ').indexOf(role)>-1;i.hidden=!on;if(on)n++;}});
    buttons.forEach(function(b){{b.setAttribute('aria-pressed',String(b.dataset.role===role));}});
    document.getElementById('count').textContent=n+' items, newest first.';
  }}
  buttons.forEach(function(b){{b.addEventListener('click',function(){{
    history.replaceState(null,'',b.dataset.role?'#role='+b.dataset.role:location.pathname+location.search);show();}});}});
  addEventListener('hashchange',show);show();
  if(Date.now()-Date.UTC({CHECKED.year},{CHECKED.month - 1},{CHECKED.day})>{STALE_DAYS}*864e5)document.getElementById('stale').hidden=false;
}})();
</script>
</body>
</html>
"""
    paths.write_page("news.html", page)
    home_line()
    print(f"wrote news.html ({len(NEWS)} items) and the home page news line")


if __name__ == "__main__":
    build()
