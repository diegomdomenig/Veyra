"""Tone of news articles by a fixed word list (no learning, no model), and what kind of article it is.

The list is our own, written for this study on 2027-01-01 from knowledge of finance language and from
counts of which words occur in the headlines, and frozen in git before any return was looked at. It is
not derived from a published dictionary.

``tone(text)`` -> ``(pos, neg, words)``. Rules, in this order:

- **phrases** (``PHRASES``) count once and their words are not read again;
- **single words** (``POS``, ``NEG``) count one each;
- **direction words** (``UP``, ``DOWN``) count only next to a noun that says what moves: up with a good
  noun (sales, guidance, dividend) or down with a bad one (loss, costs) is positive, the reverse negative.
  Alone they count nothing: most of those are prices;
- **negation** (``NOT``) up to three words before: a positive word turns negative, a negative one counts
  half a positive;
- in headlines, **result figures** next to their estimate (``r4_headlines.parse``) count one: above
  it positive, below it negative. Needed because many headlines give only the two numbers.

``head`` is (pos - neg) per ten words of a headline, ``text`` per hundred words of a body, both shrunk for
short texts. A body is cut at the publisher's closing lines and at the legal small print, and sentences on
the share price are left out: they describe a return that has already happened.

``kind(title, channels)`` sorts articles: ``rating`` (analyst), ``list`` (movers and market lists),
``move`` (headline about the share price, options or halts), ``template`` (automatic or calendar
pieces) and ``story`` (everything else, the main sample). No text is kept in any output.
"""

from __future__ import annotations

import re

from veyra.benzinga.news import html_to_text
from veyra.research.intraday import r3_events, r4_headlines

LEXICON = 1  # raise it with any change below: the stored scores carry it


def _w(s: str) -> frozenset[str]:
    return frozenset(s.split())


POS = _w("""
beat beats beating outperform outperforms outperformed outperforming exceed exceeds exceeded exceeding
surpass surpasses surpassed surpassing topped tops upbeat robust strong stronger strongest strength strengthen
strengthens strengthened solid healthy record records best-ever better better-than-expected improve improves improved improving
improvement improvements gain gains gained profitable profitability accretive accelerate accelerates accelerated accelerating
acceleration momentum rebound rebounds rebounded recover recovers recovered recovery turnaround upside optimistic optimism
confident confidence encouraging encouraged favorable favorably positive positively promising pleased excited exciting
success successes successful successfully succeed succeeds succeeded achieve achieves achieved achievement milestone
milestones breakthrough approve approves approved approval approvals clears cleared clearance win wins winning won
award awards awarded secures secured landmark innovative innovation leading leader leadership best top-line-beat
upgrade upgrades upgraded boost boosts boosted boosting expand expands expanded expanding expansion grow grows grew growing growth
thrive thrives thriving flourish benefit benefits benefited beneficial advantage advantages efficient efficiencies efficiency
synergy synergies outpace outpaces outpaced attractive compelling superior impressive exceptional excellent great
good popular rewarding resolved resolves settles reinstates reinstated resumes resumed regains regained compliant
completes completed breakthroughs well-tolerated tolerated durable exclusive partnership partnerships collaboration collaborate
collaborates repurchase repurchases buyback buybacks lucrative undervalued bullish easing eases eased alleviates
""")  # fmt: skip

NEG = _w("""
miss misses missed missing disappoint disappoints disappointed disappointing disappointment shortfall shortfalls
weak weaker weakest weakness weaken weakens weakened weakening soft softer softness sluggish slowdown slowing slows slowed slower
poor worse worst worsen worsens worsened worsening deteriorate deteriorates deteriorated deteriorating deterioration
decline declines declined declining struggle struggles struggled struggling trouble troubled troubles difficult difficulty difficulties
challenging challenges headwind headwinds pressure pressured pressures loss losses unprofitable deficit deficits
impairment impairments impaired writedown write-down write-downs writedowns write-off write-offs restructuring restructure layoff layoffs
bankrupt bankruptcy insolvent insolvency liquidation liquidate liquidated default defaults defaulted delinquent distress distressed
warn warns warned warning warnings caution cautions cautious concern concerns concerned worry worries worried fear fears
risk risks risky uncertain uncertainty uncertainties volatile volatility doubt doubts skeptical skepticism pessimistic downbeat bleak grim
lawsuit lawsuits sue sues sued suit suits litigation plaintiff plaintiffs allege alleges alleged alleging allegation allegations
fraud fraudulent misleading misled misconduct bribery corruption illegal unlawful violation violations violate violates violated
investigation investigations investigate investigates investigated investigating probe probes probed subpoena subpoenas subpoenaed
indicted indictment guilty convicted penalty penalties fine fined fines sanction sanctioned sanctions antitrust
recall recalls recalled defect defects defective faulty unsafe hazard contamination contaminated breach breaches breached hack hacked
outage outages shutdown shutdowns halt halts halted suspend suspends suspended suspension suspending discontinue discontinues
discontinued discontinuing terminate terminates terminated termination terminating cancel cancels canceled cancelled cancellation
delay delays delayed delaying postpone postpones postponed postponement setback setbacks fail fails failed failing failure failures
reject rejects rejected rejection denied denies deny refuses refused blocks blocked oppose opposes opposed objection
resign resigns resigned resignation ousted oust ousts fired abrupt abruptly departs departure
restate restates restated restatement deficiency deficiencies noncompliance non-compliance delist delisted delisting
downgrade downgrades downgraded dilution dilutive overvalued bearish crisis crash collapse collapses collapsed recession
downturn slump slumps slumped turmoil disruption disruptions disrupted shortage shortages damage damages damaged harm harmful injury injuries
death deaths fatal fatalities explosion fire accident crashes strike hurt hurts hurting adverse adversely unfavorable unfavorably negative negatively
underperform underperforms underperformed underperforming unable worst-case withdraw withdraws withdrawn withdrawal abandons abandoned
scandal dispute disputes disputed threat threatens threatened attack attacks toxic burdens burden criticized criticizes criticism
""")  # fmt: skip

UP = _w("""
raise raises raised raising increase increases increased increasing rise rises rose rising up higher climb climbs climbed jump jumps
jumped surge surges surged soar soars soared hikes hike hiked lifts lifted widen widens widened doubles doubled doubling triples tripled
highest double-digit
""")  # fmt: skip
DOWN = _w("""
lower lowers lowered lowering cut cuts cutting decrease decreases decreased decreasing fall falls fell falling drop drops dropped down
reduce reduces reduced reducing plunge plunges plunged tumble tumbles tumbled sink sinks sank slash slashes slashed narrow narrows narrowed
trim trims trimmed shrink shrinks shrank lowest slide slides slid dip dips dipped
""")  # fmt: skip
GOOD = _w("""
sales revenue revenues rev profit profits earnings eps income ebitda ebit ffo affo margin margins guidance outlook forecast forecasts view
estimate estimates dividend dividends distribution demand orders deliveries shipments production output bookings backlog comps comp traffic
subscribers users customers volumes volume market-share cash cashflow growth buyback capacity rpms occupancy bid offer price-target pt target sss
""")  # fmt: skip
BAD = _w("""
loss losses cost costs expense expenses debt leverage impairment charge charges claims delays tax taxes churn inventory inventories
unemployment deficit liabilities outflows provisions delinquencies defaults jobs workforce staff headcount
""")  # fmt: skip
# fewer jobs are bad news for the business, more are good: read like good nouns
GOOD_JOBS = _w("jobs workforce staff headcount")

NOT = _w("""
not no never without neither nor cannot can't won't don't doesn't didn't isn't aren't wasn't weren't hasn't haven't
wouldn't couldn't shouldn't unlikely lack lacks lacking fails fail failed hardly barely
""")  # fmt: skip
# a word of NEG that is also a negation: "fails to meet" counts once as negative, not twice
_BOTH = NOT & NEG

# (pattern, tone). Checked first; the matched words are taken out. Tone 0 = neutral wording to ignore.
PHRASES: tuple[tuple[str, int], ...] = (
    (r"(?:did|does|do|has|have|will) not (?:meet|achieve|reach)", -1),
    (r"fail(?:s|ed)? to (?:meet|achieve|reach|show|demonstrate)", -1),
    (r"(?:met|meets|achieve[sd]?|hits|reache[sd]|meeting) (?:its |the |all |both )?(?:co-)?(?:primary|secondary|key)[\w\s-]{0,24}(?:endpoint|goal)s?", 1),
    (r"(?:reduc|lower|cut)\w* (?:the )?risk of(?: \w+){1,5}", 1),
    (r"(?:settle|resolv|dismiss)\w*(?: \w+){0,5} (?:lawsuit|litigation|suit|dispute|probe|investigation|claim)s?", 1),
    (r"(?:den(?:y|ies|ied)|refutes?|rebuts?) (?:\w+ ){0,3}(?:allegations?|claims?|rumou?rs?|reports?|accusations?)", 0),
    (r"declin\w+ to \w+|better world|general growth", 0),
    (r"complete response letter", -1),
    (r"clinical hold", -1),
    (r"(?:lifts|removes?|lifted|removed) (?:partial |full )?clinical hold", 1),
    (r"(?:fast track|breakthrough|orphan drug|orphan|priority review)(?: therapy)?(?: designation| status)?", 1),
    (r"statistically significant", 1),
    (r"going[- ]concern", -1),
    (r"material weakness(?:es)?", -1),
    (r"chapter (?:11|7)", -1),
    (r"wells notice", -1),
    (r"class action", -1),
    (r"non-timely|notification of late|late filing|unable to file|nt 10-[kq]", -1),
    (r"minimum bid price|notice of (?:delisting|non-?compliance)", -1),
    (r"reverse (?:stock )?split", -1),
    (r"(?:public |secondary |follow-on |registered direct |direct |stock |common stock |share |shares? )+offering|offering of (?:\S+ ){0,4}(?:common stock|shares)|at-the-market", -1),
    (r"(?:stock|share|shares|common stock) (?:buyback|repurchase)s?(?: program| plan| authorization)?|(?:repurchase|buyback) (?:program|plan|authorization)", 1),
    (r"special dividend", 1),
    (r"(?:suspends?|eliminates?|omits?|cuts?|slashes) (?:its |quarterly |the |common |monthly )*(?:dividend|distribution)", -1),
    (r"(?:reaffirms?|reaffirmed|affirms?|affirmed|reiterates?|maintains?)", 0),
    (r"(?:steps?|stepping|stepped) down", -1),
    (r"(?:to|will|agrees? to|agreed to) be acquired", 1),
    (r"(?:below|under|short of|shy of|lower than|less than) (?:the )?(?:\w+ )?(?:est|estimates?|consensus|expectations?|views?|street)", -1),
    (r"(?:above|over|ahead of|higher than|better than|more than) (?:the )?(?:\w+ )?(?:est|estimates?|consensus|expectations?|views?|street)", 1),
    (r"(?:worse|lower|weaker|less)[- ]than[- ]expected", -1),
    (r"(?:better|higher|stronger|more)[- ]than[- ]expected", 1),
    (r"stable to positive|negative to stable|to positive from", 1),
    (r"stable to negative|positive to stable|to negative from", -1),
    (r"net loss(?:es)?|operating loss(?:es)?|loss(?:es)? per share", -1),
    (r"loss(?:es)? (?:narrows?|narrowed|shrinks?)|narrow(?:s|ed|er)? (?:\w+ )?loss(?:es)?", 1),
    (r"loss(?:es)? (?:widens?|widened)|wid(?:er|ens|ened) (?:\w+ )?loss(?:es)?", -1),
    (r"risk factors|market risk|risk management|credit risk|at risk of|risk-free", 0),
    (r"stop[- ]loss|profit and loss|loss ratio|weight loss|hearing loss", 0),
    (r"best buy|good(?:year|will)|great lakes|great plains|fair isaac|advance auto|strong buy|best of breed", 0),
    (r"great britain|golden|fire ?eye|fire ?wall|hot topic|first solid|solid state|strikes? price|strong sell", 0),
    (r"blood pressure|low pressure|high pressure|fine[- ]tun\w+|fine arts?|fire (?:tablets?|tv|phone)|kindle fire", 0),
    (r"cancer|breast cancer|disease|death benefit|injury prevention|pain", 0),
    (r"gain of|capital gains?|benefit plan|employee benefits?|pharmacy benefits?|tax benefits?", 0),
    (r"growth (?:stock|fund|etf|capital|partners|equity)s?", 0),
    (r"leading (?:provider|supplier|manufacturer|developer|global|independent|designer|operator|producer|retailer|online|distributor)", 0),
    (r"may not compare|not comparable|does not compare|not compare", 0),
    (r"(?:financial |no )?(?:terms|details|size)(?: were| was)? (?:were )?not disclosed|not disclosed|no (?:financial )?(?:terms|size|details) disclosed", 0),
    (r"no estimates?", 0),
    (r"not immediately|do(?:es)? not comment|no comment", 0),
    (r"completes? (?:enrollment|patient)", 1),
    (r"exclusive:", 0),
    (r"record date|for the record|track record|shareholders? of record|stockholders? of record|holders of record", 0),
)  # fmt: skip
_PHR = [(re.compile(rf"(?<![\w-])(?:{p})(?![\w-])"), s) for p, s in PHRASES]
_TOK = re.compile(r"[a-z][a-z'’\-]*|\d[\d.,]*")
_ABBR = re.compile(r"\b(qtr|qtrs|adj|est|inc|corp|co|cos|ltd|dec|nov|oct|sept?|aug|jul|jun|apr|mar|feb|jan|vs|approx|u\.s|mr|ms|dr|no)\.")
_SEP = re.compile(r"[;:|]|\.\s")

BEFORE, AFTER = 3, 5  # how far before and after a direction word its noun may stand


def tone(text: str) -> tuple[float, float, int]:
    """(positive, negative, words) of a text; see the module's rules."""
    s = _ABBR.sub(r"\1", text.lower().replace("’", "'"))
    n = len(_TOK.findall(s))
    pos = neg = 0.0
    for rx, sign in _PHR:
        s, k = rx.subn(" ; " if sign == 0 else " . ", s)
        if sign > 0:
            pos += k
        elif sign < 0:
            neg += k
    for part in _SEP.split(s):
        w = _TOK.findall(part)
        for i, x in enumerate(w):
            v = 0.0
            if x in POS:
                v = 1.0
            elif x in NEG:
                v = -1.0
            elif x in UP or x in DOWN:
                near = w[max(0, i - BEFORE) : i + AFTER + 1]
                up = 1.0 if x in UP else -1.0
                if any(q in BAD and q not in GOOD_JOBS for q in near):
                    v = -up
                elif any(q in GOOD or q in GOOD_JOBS for q in near):
                    v = up
            if not v:
                continue
            if x not in _BOTH and any(q in NOT for q in w[max(0, i - 3) : i]):
                v = -1.0 if v > 0 else 0.5
            if v > 0:
                pos += v
            else:
                neg -= v
    return pos, neg, n


_FROM = re.compile(r"\bfrom\s+\$?\(?\$?\d", re.I)


def figures(title: str) -> tuple[int, int]:
    """Result and outlook figures above / below the estimate in the same headline (1% apart or more)."""
    up = dn = 0
    if _FROM.search(title):  # "from a to b vs c": the parser may take the old figure
        return 0, 0
    for r in r4_headlines.parse(title):
        a, b = r["a"], r["b"]
        if r["cmp"] != "est" or a is None or b is None:
            continue
        d = (a - b) / max(abs(b), 0.05)
        up, dn = up + (d > 0.01), dn + (d < -0.01)
    return up, dn


def headline_score(title: str) -> tuple[float, float, int]:
    """(pos, neg, words) of a headline, the figures included: said twice ("beats" and the two numbers)
    they count once."""
    p, n, w = tone(title)
    up, dn = figures(title)
    if up or dn:
        p, n = max(p, float(up)), max(n, float(dn))
    return p, n, w


_CUT = re.compile(
    r"©|\(c\) 20\d\d|benzinga does not provide|all rights reserved|forward[- ]looking statement|safe harbor|"
    r"did you like this article|see (?:also|more from)|read (?:more|next)|related link|image credit|photo (?:credit|by|courtesy)|"
    r"click here|latest ratings for|view more analyst|posted[- ]in:|about (?:the company|benzinga)|to track all|"
    r"want to (?:see|learn|know)|sign up|free trial|for more information", re.I)  # fmt: skip
_PRICE = re.compile(
    r"\b(?:shares?|stock)\b.{0,90}\b(?:up|down|higher|lower|rose|fell|gain(?:ed|s|ing)?|los(?:t|ing)|trad(?:ed|es|ing)|clos(?:ed|es|ing)|"
    r"jump\w*|surg\w*|soar\w*|plung\w*|tumbl\w*|slid\w*|sank|spik\w*|climb\w*|drop\w*|dipp?\w*|ris(?:en|ing)|fall(?:en|ing)|open(?:ed|ing))\b"
    r"|\bclosed (?:at|on|yesterday|up|down|mon|tue|wed|thu|fri)\w*\b|\b52[- ]week\b|\bmarket cap\b|\bprice target\b", re.I)  # fmt: skip
_SENT = re.compile(r"(?<=[.!?”\"])\s+(?=[A-Z“\"])")
MAX_BODY = 6000  # characters read: the news is at the top


def clean_body(body: str | None) -> str:
    """Text of a body without closing lines, small print and sentences on the share price."""
    t = html_to_text(body[:40_000] if body else body)
    m = _CUT.search(t, 40)
    t = t[: m.start()] if m else t
    return " ".join(s for s in _SENT.split(t[:MAX_BODY]) if not _PRICE.search(s))


def scores(title: str, body: str | None) -> dict[str, float]:
    hp, hn, hw = headline_score(title or "")
    bp, bn, bw = tone(clean_body(body))
    return {"hp": hp, "hn": hn, "hw": hw, "bp": bp, "bn": bn, "bw": bw}


# ------------------------------------------------------------------------------- kinds

_MOVE = re.compile(
    r"\b(?:shares?|stock|stocks|adrs?)\b.{0,60}\b(?:up|down|higher|lower|ris(?:e|es|ing)|rose|fall(?:s|ing)?|fell|gain(?:s|ing|ed)?|los(?:e|es|ing)|"
    r"trad(?:e|es|ing)|mov(?:e|es|ing)|jump\w*|surg\w*|soar\w*|plung\w*|tumbl\w*|slid\w*|sink\w*|sank|spik\w*|climb\w*|drop\w*|dip\w*|rall\w*|"
    r"pop\w*|crash\w*|rebound\w*|halt\w*|resum\w*|volatil\w*|hit\w*|under pressure|pull\w*|slump\w*|bounc\w*|volume|weak\w*|strong|strength|"
    r"react\w*|skyrocket\w*|explod\w*|cratere?\w*|flat|active|tick\w*|pare\w*|extend\w*|reverse\w*|session|premarket|pre-market|after[- ]hours)\b"
    r"|\bwhy\b.{0,80}\b(?:higher|lower|up|down|mov\w+|trading|falling|rising|shares|stock)\b"
    r"|\b(?:is |are |now )?trading (?:higher|lower|up|down|at|near|halt\w*)\b|\bhalted\b|\bcircuit breaker\b|\bresume trad\w+"
    r"|\b52[- ]week\b|\ball[- ]time (?:high|low)\b|\bnew (?:high|low)s?\b|\bsession (?:high|low)s?\b|\b(?:intraday|multi-year) (?:high|low)s?\b"
    r"|\b(?:calls?|puts?|options?|straddles?|strangles?|call spread|put spread|protection|upside|downside) (?:purchased|sold|bought|activity|alert|brief|trad\w+|buyers?|sellers?|sweep\w*)"
    r"|\bnotable (?:call|put|option|block)|\bunusual (?:option|volume|call|put)|\bblock trade|\boption(?:s)? (?:alert|brief|traders?|market|activity)|\bimplied vol"
    r"|\bmacd\b|\brsi\b|\bmoving average\b|\boversold\b|\boverbought\b|\btechnical\b|\bsupport (?:level|at)\b|\bresistance\b|\bbreakout\b|\bgolden cross\b|\bdeath cross\b|\bshort (?:interest|squeeze)\b"
    r"|\btraders? (?:circulat\w+|cit\w+|attribut\w+|note\w*)|\bspikes? (?:higher|lower)\b|\b(?:ticks?|moves?|moving|heads?) (?:higher|lower)\b", re.I)  # fmt: skip
# "up 5% after ...": the price, unless the headline names a figure of the business
_PCT = re.compile(
    r"\b(?:higher|lower|up|down|rises?|falls?|jumps?|surges?|soars?|plunges?|tumbles?|drops?|spikes?|gains?|sinks?|slides?|slips?|pops?)\b[^;]{0,12}\d[\d.]*\s?%\s*(?:$|;|as\b|on\b|after\b|following\b|in (?:pre|after|early))", re.I)  # fmt: skip
_TEMPLATE = re.compile(
    r"^(?:a )?preview of|^earnings (?:outlook|preview|scheduled)|\bearnings preview\b|return on (?:capital|invested|equity)|\broce\b|ex-dividend|"
    r"tale of the tape|(?:bull|bear) of the day|would be worth|analyst blog|you need to know|stocks? to (?:watch|buy|sell)|how much|"
    r"price[- ]over[- ]earnings|p/e ratio|\bp/e\b|premarket prep|from bz|financial advisor|full transcript|conference call: |webcast|"
    r"earnings (?:date|calendar)|what to expect|insights? (?:for|into)|\d+ (?:stocks|things|reasons|companies|etfs)|etf news|growth & income|"
    r"\bcnbc'?s?\b|\bcramer|fast money|halftime|trading nation|insider trad|earnings insights|: a preview|earnings outlook|you ask, we|"
    r"cathie wood|followfriday|^trader idea|^exclusive: .{0,80}interview|"
    r"^recap\b|debt (?:overview|insights)|a look (?:at|into)|understanding|interview\w* on benzinga|click to|top \d+|^(?:form|amended|13[dg])\b|"
    r"\bform [48]\b|13[dg] filing|\bto present at\b|presentation at\b|to (?:host|webcast|report|participate|announce)\b.{0,60}(?:call|conference|results|webcast)", re.I)  # fmt: skip
_RATING = re.compile(
    r"\b(?:initiat\w+ coverage|(?:raises|lowers|cuts|ups|boosts|maintains|announces|removes) (?:pt|price target|target price)|price target|"
    r"(?:maintains|reiterates|upgrades|downgrades|initiates|resumes|assumes)\b.{0,60}\b(?:buy|sell|hold|neutral|overweight|underweight|outperform|underperform|perform|weight)|"
    r"(?:upgraded|downgraded|initiated|reiterated) (?:to|at|as|from|by))\b", re.I)  # fmt: skip
KINDS = ("story", "rating", "list", "move", "template")


def kind(title: str, channels: list[str] | None) -> str:
    ch = set(channels or ())
    if ch & set(r3_events.ANALYST) or _RATING.search(title or ""):
        return "rating"
    if ch & set(r3_events.LISTS):
        return "list"
    if _MOVE.search(title or "") or (
        _PCT.search(title or "") and not (GOOD | BAD) & set(_TOK.findall((title or "").lower()))
    ):
        return "move"
    if _TEMPLATE.search(title or ""):
        return "template"
    return "story"


def topic(channels: list[str] | None) -> str:
    """What a story is about, by the publisher's sections (first match)."""
    ch = set(channels or ())
    for name, keys in TOPICS:
        if ch & keys:
            return name
    return "other"


TOPICS = (
    ("guidance", {"guidance"}), ("earnings", {"earnings", "earnings beats", "earnings misses"}),
    ("offerings", {"offerings", "financing"}), ("m&a", {"m&a", "m\\u0026a", "asset sales", "rumors"}),
    ("fda", {"fda", "biotech"}), ("legal", {"legal", "sec", "regulations", "short sellers"}),
    ("payout", {"buybacks", "dividends", "stock split"}), ("business", {"contracts", "management"}),
)  # fmt: skip

_KEY = re.compile(r"[a-z]+|\d[\d.]*")
_SKIP = _w("update updated a an the of on in to for and its as at inc corp co ltd says announces reports")


def title_words(title: str) -> frozenset[str]:
    """A headline's words without fillers, to tell a repeat from a new story."""
    return frozenset(w for w in _KEY.findall((title or "").lower()) if w not in _SKIP)


def head(p: float, n: float, w: float) -> float:
    return 10.0 * (p - n) / (w + 5.0)


def text(p: float, n: float, w: float) -> float:
    return 100.0 * (p - n) / (w + 30.0)
