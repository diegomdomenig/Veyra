# Data card: insider trades

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/sec/insider.py`, `src/veyra/sec/filings.py`) and the clean tables on 2026-12-16.*

> **Coverage note.** The SEC data is being extended from the top 1,000 to the top 2,000 stocks (December 2026). The insider tables already cover the issuers of the top 2,000 (about 4,800 issuer CIKs with trades, against about 2,600 before). Structure, fields and timing rules below are final. Row counts are approximate and will grow.

## General rules

- **Source.** The SEC's Insider Transactions Data Sets: every Form 3, 4 and 5 (and amendment) filed on EDGAR, flattened from the filings' XML. **They start in January 2006**, so 2004-2005 are not covered.
- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. A filing counts for *t* if it was public by 15:30 of *t* (`known` on or before *t*). Day *t*'s own prices come only from the 15:30 snapshot (see the [intraday card](intraday.md)); earlier sessions use full daily bars.
- **When a filing becomes usable** (`known`):
  - **With an EDGAR acceptance time:** the acceptance day if accepted before 15:30 New York time, otherwise the next day; never before the filing date. Weekends and holidays roll forward when joined to sessions.
  - **Without one:** the filing date plus one day (conservative; EDGAR dates Section 16 filings accepted up to 22:00 with the same day).
  - Acceptance times exist for 87% of 2006 lines, 95% of 2007 and essentially all from 2008.
  - **Always** use `known`, never the transaction date or the filing date.
- **How fast insiders report.** A Form 4 is due within two business days of the trade. For open-market purchases and sales in 2012-2023 (as filing date minus transaction date): median 2 calendar days, 90th percentile 4, 99th percentile 43; about 5% are more than 4 calendar days late. So the market learns of a trade a few days after it happened.
- **Form 4 time of day.** In 2012-2023, 73% of Form 4s were accepted after 16:00, 3% from 15:30 to 16:00, 21% during the session and 3% before the open.
- **Nothing is overwritten.** Amendments (`3/A`, `4/A`, `5/A`) are separate filings with their own dates. Most re-report the whole form, so counting both double-counts: filter on `amendment`.
- **Securities.** The tables are keyed by `issuer_cik`, not `security_id`. Map them with `veyra.sec.insider.with_security`: a row maps to a security when its issuer CIK is one of the security's CIKs and `known` falls within that CIK's window. Both share classes of one company get the same rows. The CIK-to-security map is fitted on the whole history: the identity uses hindsight, but trades and dates do not. `in_universe` marks issuers among the CIKs of securities ever in the universe; it is a filter, not point-in-time membership.
- **Live trading caveat.** The data sets are posted after each quarter ends. A live strategy would read the same filings from EDGAR's real-time feed; for research, `known` is correct.
- **Research window.** 2012-2023. Data from 2006 may be used for lookbacks and track records. Nothing from 2024 on may be used.

## 1. Transactions: what insiders bought, sold and received

**Table** `clean/sec/insider_trades.parquet`: one row per transaction line (Table I, non-derivative, and Table II, derivative), about 10.1M rows in all. For in-universe issuers: about 300,000-400,000 lines and 130,000-147,000 filings a year in 2012-2023, from about 2,700-2,900 issuers a year.

**Fields:**
- **Filing:** `accn`, `form` (4, 4/A, 5, 5/A), `amendment`, `filed`, `accepted`, `known`, `period` (period of report), `orig_filed` (for amendments, the original filing date), `not_subject_sec16`, `aff10b5one`.
- **Issuer:** `issuer_cik`, `issuer_name`, `issuer_ticker` (as typed by the filer), `in_universe`.
- **Owner** (first listed; see joint filings below): `owner_cik`, `owner_name`, `n_owners`, role flags `is_director`, `is_officer`, `is_ten_pct` (10% owner), `is_other`, `officer_title` (free text), `other_text`.
- **Line:** `line_sk`, `derivative`, `security_title`, `trans_date`, `deemed_date` (rarely filled), `trans_form_type`, `code` (below), `acq_disp` (A acquired / D disposed), `shares`, `price`, `shares_after` (see below), `value_after` (almost always empty), `ownership` (D direct / I indirect), `nature` (text, e.g. a trust or a spouse, on about 12% of lines), `equity_swap`, `timeliness`, `plan_fn`.
- **Derivative lines only:** `exercise_price`, `exercisable_date`, `expiration_date`, `underlying_title`, `underlying_shares`.

**What `shares` and `shares_after` count** (the Form 4 columns, copied as filed):
- `shares_after` is the holding **of that line's security title, in that one account**, after the transaction: the direct holding for `ownership = D`, or the one indirect holder named in `nature` (a trust, a spouse, a fund) for `ownership = I`. It is not the insider's total. A total is the sum, over the insider's accounts, of each account's latest `shares_after`; summing lines double-counts.
- When one filing has several lines for the same account, each line's `shares_after` is the running balance after that line. Take the last line of the account (highest `line_sk`, or latest `trans_date`).
- **On derivative lines**, `shares` and `shares_after` count the derivative securities (options, units), not shares of stock. Use `underlying_shares` for the stock equivalent of the transaction; there is no stock-equivalent holding after it.
- **Not split-adjusted.** Shares and prices are as of the transaction date. To compare across a split, use the bars' `split_factor` (new shares per old share, on the split's first session; 2.0 for a 2-for-1): multiply earlier share counts, and divide earlier prices, by the product of the factors between the two dates.

**Transaction codes** (SEC Form 4 code definitions), with in-universe lines 2006-2023:

| Code | Meaning | Non-derivative lines | Derivative lines |
|---|---|---|---|
| `S` | open-market or private sale | ~2.0M | ~7,000 |
| `P` | open-market or private purchase | ~330,000 | ~11,000 |
| `A` | grant or award from the company | ~800,000 | ~830,000 |
| `M` | exercise or conversion of a derivative (exempt) | ~720,000 | ~750,000 |
| `F` | shares withheld to pay exercise price or tax | ~580,000 | ~5,000 |
| `G` | gift | ~130,000 | ~6,500 |
| `J` | other acquisition or disposition (explained in a footnote) | ~145,000 | ~48,000 |
| `D` | disposition to the company | ~86,000 | ~96,000 |
| `C` | conversion of a derivative | ~55,000 | ~58,000 |
| `X` | exercise of an in- or at-the-money derivative | ~10,000 | ~17,000 |
| `L`, `I`, `U`, `W`, `Z`, `H`, `E`, `O` | small acquisition, discretionary plan trade, tender in a change of control, will or inheritance, voting trust, derivative expirations, out-of-the-money exercise | small | small |

Among in-universe issuers in 2012-2023, about 6,700 Form 4 filings a year contain an open-market purchase (`P`) and about 33,000 a sale (`S`). **Purchases are about five times rarer than sales.**

**Roles** (share of in-universe lines; an owner can have several): officer 66%, director 46%, 10% owner 11%, other 3%. `officer_title` is free text ("President and CEO", "Chief Financial Officer", "EVP", "See Remarks"...). Classify it yourself, and say how.

## 2. Plans, timeliness and other flags

- **Rule 10b5-1 plans:**
  - `plan_fn`: a footnote on the line, or the filing's remarks, mentions 10b5-1. This is how plans were disclosed before 2023. It is a text match, so it **also fires on "not pursuant to a 10b5-1 plan"**. True on 11-29% of lines a year. Denials are rare: in three sampled quarters (2015-Q2, 2019-Q2, 2022-Q2), 0.1-0.7% of the footnotes that mention 10b5-1 say the trade was not under a plan.
  - **Footnote text is not in the clean tables.** It is in the raw quarterly zips (`data/raw/sec/insider/*_form345.zip`, file FOOTNOTES), and `research/alphas/dx/_ev2_insider.py` (`_footnotes`, `plan_dates`) already reads the 10b5-1 footnotes from them to parse plan adoption dates. Ideas that need other footnote content (cooling-off periods, sell-to-cover for taxes, gift recipients, weighted-price ranges) need a parser first; say so.
  - `aff10b5one`: the filing-level checkbox, added to Forms 4 and 5 **from April 2023 only**. Null before. In 2023, 64% of lines had it answered and 16% were true.
  - A trade without a plan flag is not proof of a discretionary trade.
- **`timeliness`:** `E` (reported early) appears only on Form 4 lines (about 78,000); `L` (reported late) appears only on Form 5 lines (about 9,000). **Late Form 4s are not flagged**: measure lateness as `filed` minus `trans_date` against the two-business-day rule.
- **Form 5** is the annual catch-up form for exempt or small transactions (about 1% of lines).
- **`ownership`:** direct (86% of lines) or indirect (14%), with `nature` describing the indirect holder.
- **`equity_swap`:** rare (0.1% of lines).

## 3. Holdings and owners

**Holdings** `clean/sec/insider_holdings.parquet`, about 4.2M rows: holdings reported without a transaction. Most are holding lines on Forms 4 and 5 (other accounts the insider did not trade); about 300,000 in-universe rows are Form 3 or 3/A, the initial statement filed when someone becomes an insider. Same keys and owner fields as trades; `shares_after` is the holding; derivative holdings carry exercise price, dates and underlying.

**Owners** `clean/sec/insider_owners.parquet`, about 4.9M rows: **every** reporting owner of every filing, with role flags, `officer_title` and `other_text`. About 127,000 distinct owners in in-universe filings, 2006-2023.

**Joint filings.** About 4% of lines come from filings with several owners (a fund and its general partner, a trust and its trustee). Trade lines are not repeated per owner: `owner_cik` is the first owner listed, and the role flags are true if *any* owner has the role. To find every filing an owner is on, use the owners table, not `owner_cik`.

**Track records.** `owner_cik` is stable across companies and years, so an insider's past trades, at this and other companies, can be followed from 2006. Use only trades `known` before each date.

## 4. Caveats

- **Values are as typed by filers.**
  - A few prices are off by orders of magnitude; 6% of lines have no price (grants, gifts, exercises often carry none).
  - About 150 lines have transaction dates before 1990 and a few thousand after the filing date.
  - Winsorise values and check that `trans_date` falls on or before `filed`.
- **Lines are not trades.** One execution can be one line (common before 2009), or many executions can be one line at a weighted price. Count filings, or sum shares and value; don't count lines.
- **Foreign private issuers are exempt** from Section 16 and file nothing. Our universe has no ADRs, but a firm without filings is not a firm without insider trading.
- **`not_subject_sec16`** (4% of lines): the filer says it is no longer subject to Section 16 (former insiders reporting a final trade).

## 5. Related data in other clusters

- **Form 144** (notice of a proposed sale by an affiliate) is in the filings card's event calendar (`event_type = 'form_144'`). It became mandatory to file electronically in 2023, so it is usable only in 2023.
- **Form 4 and Form 3 filing times** are also in the filing index (`clean/sec/filings.parquet`).
- **13D/13G** (5% holders) are in the institutional-holdings card. A 10% owner files both a 13D/G and Forms 4.
- **8-K item 5.02** (officer or director changes) is in the filings card. It can mark when someone becomes or stops being an insider.

## 6. Also available to this cluster

From the price card:
- daily returns, prices and dollar volume;
- 2-digit SIC industry;
- point-in-time market cap, used for scaling (trade value as a share of market cap or of the insider's holding).

These may be used to scale or condition insider signals. An idea whose signal comes mainly from prices belongs in the price cluster.

## Open questions

- **Plan denials in remarks.** The denial rate above is measured on footnotes in three quarters only; the filing-level remarks, which also set `plan_fn`, were not checked.
- **Running balances.** That `shares_after` follows line order within a filing is the form's rule; how often filers break it (e.g. reporting only the end balance on every line) is not measured.
