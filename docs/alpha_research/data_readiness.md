# Round 2: data readiness of the thesis catalogues

*Checked 2026-12-17 against the 13 data cards, [decisions](decisions.md) 1-6 and the owner's readiness rules. Re-check it when the tick-trade download, the SEC extension (filing text, segments, share classes) and the decision-6 rebuilds finish.*

- **Ready:** every core input exists for the top 2,000 over 2012-2023.
- **Partial:** testable now, but on a shorter window, on a subset of names, or with a known flaw in one input (the reason is given).
- **Not ready:** a core input waits for a download or rebuild, or a decision forbids it.
- Counts are theses only. Conditioners are left out; each follows its catalogue's data.
- Each thesis was classed by its `Inputs` line, and by the catalogue's shared definitions where a block relies on them.

## Sources

| Key | Status | Note |
|---|---|---|
| `daily` | ready | Clean bars 2004 on: OHLC, `ret`, `logp`, `dv`, daily `trades`, splits, dividends, `r_on`/`r_id`. `close_clean` lacks the auction repair for the new names until their ticks are in. |
| `minute` | ready | Flat-file minute bars, top 2,000, 2004-2026. Exact bar VWAP only on REST bars (old top 1,000, 2012-2021). The daily-features table and the 5-minute panel are old top 1,000 only and must be rebuilt from the bars. |
| `snap1530` | ready | Decision-1 fields from minute bars: the open of *t*, `r_on[t]`, the 15:30 price, high, low and volume, and the return so far. For ranks 1,001-2,000, VWAP to 15:30 is only the hlc3 approximation. |
| `vwap` | partial | Panel `vwap`/`r_vwap` falls back to the daily bar (extended hours included) for ranks 1,001-2,000, except 2023-01 to 2023-04. |
| `ticks` | not ready | Tick-trade features (OFI, retail, trade sizes, auctions, true `vwap_1530`): complete for the old top 1,000 and the 33 ETFs only; the top 2,000 has 2023-01-03 to 2023-04-28 so far. No catalogue thesis needs them directly. |
| `intraday_events` | not ready | The old intraday-derived event tables stop 2019-12-31. No catalogue thesis uses them. |
| `fund_xbrl` | ready | Company facts, the extended items and the vintages, top 2,000; release-dated EPS, revenue and net income; point-in-time `mcap` (coverage of ranks 1,001-2,000 not yet measured). No retained earnings. |
| `segments` | not ready | FSDS segments: old top 1,000 only (comes with the SEC extension). |
| `share_classes` | not ready | `class_shares` and `class_map`: old top 1,000 only. |
| `filings_meta` | ready | Filing index (forms, acceptance times, 8-K items, NT filings, Form 25, EFFECT), event calendar, IPO and lock-up table; top 2,000. No exhibit list. CORRESP/UPLOAD public dates unknown. |
| `merger_terms` | partial | LLM-extracted deal terms: about 900 rows, old top 1,000, nothing after 2021. |
| `filing_text` | ready after the rebuild | Extension verified 2026-12-17: text features cover 89.2% / 91.4% of the securities never in the old top 1,000 (2015 / 2023), against 90.5% / 92.9% for the old names (10-Ks: 88.9% / 90.7% against 89.8% / 92.6%). Decision 3's bar is met. Pending: the CIK fixes of 2026-12-17 (owner CIK per accession, CIK rejects, dated CIKs) flow through the rebuild (refreshed text targets, sections re-keyed). |
| `index_sp500` | ready | S&P 500 changes (2007 on) and the point-in-time membership estimate. `trade_day` uses hindsight. |
| `russell` | not ready | The reconstitution calendar exists (2017-2021 dates unverified). The Russell 1000/2000 membership estimate (decision 6) is not built. |
| `dividends` | ready | Vendor dividend records and bar `dividend`. Declaration dates only from 2013 (25% in 2012). Splits have no announcement date. |
| `bz_earnings` | ready | Benzinga calendar and consensus, dense from 2013. Consensus is not point in time (decision 2 checks apply). The new names lack the 8-K release time until the rebuild: take it from `filings_meta`. |
| `bz_news` | ready | Articles, ticker links, channels and bodies, 2009 on; latest version only. |
| `massive_news` | partial | Only 2021-04 to 2023-12 in the window. Sentiment unusable. |
| `bz_analyst` | partial | Parsed analyst actions: the cache stops 2019-12-31, so testable on 2012-2019 only (no 2020-21 exploration, no 2022-23 check) until the rebuild. |
| `bz_analyst_level` | not ready | The rating level (buy, hold, sell) arrives with the rebuild. |
| `form4` | ready | Insider transactions, holdings and owners, top-2,000 issuers, 2006 on. Footnote text only through the raw zips (the 10b5-1 parser exists). |
| `form144` | partial | Usable in 2023 only. |
| `13f` | ready | Holdings 2004 on (text era to 2013-Q1). Confidential treatment from 2013-Q2. No acceptance times from 2013-Q2. |
| `adv` | ready | Manager types for 59-68% of 13F filings; fund-type detail from 2011-11. |
| `13dg` | ready | 13D/13G stakes 2004 on, with intent flags. |
| `nport` | partial | Starts 2019-10, so testable on 2020-2023 only. |
| `finra_shvol` | ready | Daily off-exchange short volume, 2009-08 on. |
| `short_interest` | partial | Starts 2017-12-29, so testable on 2018-2023 only. |
| `ats_weekly` | partial | 2022-2023 only. |
| `ftd` | ready | Fails to deliver, 2012-2023, 2-6 week lag. Two half-month files missing (2019-10-01 to 14, 2023-08-15 to 31). |
| `threshold` | partial | Reg SHO lists: Nasdaq complete, NYSE essentially missing; 9-22 universe stocks a year. |
| `macro_etf` | ready | FRED/ALFRED vintages, release and FOMC calendars, Cboe vol indexes, ETF daily bars, 15:30 prices for 33 ETFs. |
| `macro_thin` | partial | ICE BofA spreads unusable. Put/call stops 2019-10. GDPNow from 2014-07. SCE from 2014 (current vintage). Regional-survey vintages from 2014-16 (earlier values backfilled). Margin debt has one vintage. |
| `links_sic` | ready | Stored `sic` edges and the panel `sic2`. |
| `links_price` | ready | CORR, lead-lag, cointegration and PCA graphs, built on demand from `daily`. |
| `links_fund` | ready | Fundamental and macro-beta neighbours (card 2g, fu_changes `KNN`), built on demand from `fund_xbrl`/`macro_etf`. No top-2,000 build has been run yet. |
| `links_news` | not ready | News co-mention graphs (`news_bz` edges, `_news_build` `NEWS`, news N9 `G12`/`G2`). Not ready by the owner's rule, though built in memory from `bz_news`. Same-day article-level co-mentions are `bz_news` and ready. |
| `links_13f` | not ready | `own13f` and the `rx_own` cache (PRESS, FCAP, COS, NCOM, holder-level positions): the cache ends 2021-12 on the top 1,000. |
| `links_block` | not ready | Shared 5% blockholder graph (`stake_edges`). Per-holder statistics straight from `13dg` are ready. |
| `links_tnic` | not ready | TNIC-3 and FIC, by the owner's rule (FIC ends with year 2015). |
| `links_text` | not ready | Customers (`C10`), supply chain (`SC`, `CS`, `PART`, `TP`, `SIB`, `COCUST`), competitors (`COMP`), 10-K similarity (`TXT`/`SIM`): need `filing_text` and the rebuild. |
| `fda` | ready | Approvals, devices and recalls (from 2012-06), top 2,000. The sponsor is today's holder. CRLs (2-18 mapped a year, disclosure assumed) and FAERS (13-21 companies a year) are thin. |
| `trials` | partial | Decision 4: only registration date, phase and results posting are usable. Conditions, interventions, enrollment and start dates are today's values. Stop and completion dates are not usable. |
| `patents` | ready | Grants through 2024-12. KPSS value on only 26-36% of grant weeks. `cites_total` is not point in time. |
| `contracts` | partial | DoD and USAspending 2012-2021 only; the 2022-23 re-pull is pending. |
| `lobbying` | ready | LD-2 reports 2001 on; `amount` fixed (decision 8). |
| `congress` | partial | Trades filed from 2014-01; departed senators are missing in early years. Private research only. |
| `wiki` | partial | Page views for former top-1,000 names only. Definition break at 2015-05. |

## By catalogue

### px_short (PS, 77): 69 ready, 8 partial
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Which part of a short move reverts | PS1-17 | daily, snap1530, vwap | ready; partial PS2, PS12 (VWAP) |
| B. Moves with and without volume | PS18-30 | daily | ready |
| C. Trade size and trade count | PS31-32 | daily (`trades`), minute | ready |
| D. Close location, VWAP, bar shape | PS33-41 | daily, vwap | partial PS33, PS34, PS35, PS40 (VWAP); rest ready |
| E. Gaps, extreme days, rule events | PS42-54 | daily, snap1530 | ready |
| F-G. Liquidity gates; weekly variation | PS55-61 | daily | ready |
| H. Calendar and scheduled flows | PS62-76 | daily, vwap | ready; partial PS68, PS74 (VWAP) |
| I. Basket flow | PS77 | daily (sector ETFs) | ready |

Priority A ready now: PS3, PS6, PS11, PS14, PS18, PS31, PS42, PS45, PS55, PS56, PS62 (11 of 14). PS2, PS33 and PS34 are partial (VWAP).

### px_momentum (PM, 75): 73 ready, 2 partial
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Which part of the past return continues | PM1-17 | daily, fund_xbrl (mcap) | ready; partial PM9 (VWAP) |
| B. Shape, quality and age of a trend | PM18-32 | daily | ready |
| C. Anchors: highs, lows, cost basis | PM33-41 | daily, vwap | ready; partial PM41 (VWAP) |
| D-F. Volume and tape; groups; states | PM42-58 | daily, fund_xbrl (mcap), ETF bars | ready |
| G-I. Calendar; corporate actions; long-term | PM59-75 | daily, dividends | ready |

Priority A ready now: all 9 (PM1, PM2, PM6, PM7, PM10, PM33, PM42, PM59, PM64).

### px_risk (PR, 67): 65 ready, 2 partial
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Volatility | PR1-19 | daily, vwap | ready; partial PR1, PR9 (`r_vwap`) |
| B. Betas, tails, market risk | PR20-36 | daily, SPY bars | ready |
| C. Lottery demand and skewness | PR37-52 | daily, fund_xbrl (mcap) | ready |
| D-F. Drawdowns; liquidity; dividends | PR53-67 | daily, mcap | ready |

Priority A ready now: all 7 (PR2, PR3, PR17, PR20, PR37, PR46, PR58).

### px_stat_arb (PA, 82): 81 ready, 1 partial
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Residual reversion | PA1-22 | daily, ETF bars, snap1530 | ready |
| B. Pairs, baskets, clusters | PA23-49 | daily, links_price | ready |
| C. Share classes, near-identical lines | PA50-56 | daily (`cik`) | ready; partial PA54 (VWAP) |
| D. Lead-lag | PA57-74 | daily, ETF opens, snap1530 | ready |
| E. Structure, flows, calendar | PA75-82 | daily, ETF bars | ready |

Priority A ready now: all 16 theses (PA1, PA3, PA5, PA7, PA15, PA20, PA25, PA26, PA27, PA32, PA36, PA37, PA50, PA57, PA59, PA60).

### fu_levels (FQ, 94): 94 ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A-H. Profitability, quality, safety, value, tax, balance sheet, peers, composites | FQ1-94 | fund_xbrl, filings_meta, daily | ready |

Priority A ready now: all 13 (FQ2, FQ4, FQ16, FQ29, FQ46, FQ49, FQ53, FQ66, FQ83, FQ86, FQ88, FQ89, FQ90).

### fu_changes (FC, 88): 88 ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A-F. Momentum and surprises, 10-Q arrivals, accruals, investment, costs, seasonality | FC1-81 | fund_xbrl, daily | ready |
| G. Changes against peers, nowcasts | FC82-88 | fund_xbrl, links_fund (`KNN`) | ready |

Priority A ready now: all 14 (FC1, FC3, FC6, FC8, FC10, FC12, FC22, FC31-35, FC63, FC82).

### fu_structure (FS, 93): 61 ready, 1 partial, 31 not ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Business segments | FS1-16 | segments | not ready |
| B. Geography | FS17-22 | segments | not ready |
| C. Products and services | FS23-26 | segments | not ready |
| D. Major customers | FS27-28 | segments | not ready |
| E. Share counts, issuance, dilution | FS29-41 | fund_xbrl, share_classes | ready; not ready FS33, FS35, FS36 (class tables) |
| F-I. Buybacks, payout, debt, M&A | FS42-76 | fund_xbrl, daily | ready |
| J. Reporting behaviour | FS77-93 | fund_xbrl vintages, filings_meta | ready; partial FS91 (class-level diluted shares, falls back to `shares_wavg`) |

Priority A ready now: FS29, FS42, FS77, FS78, FS88, FS90. Not ready: FS18, FS20 (segments).

### earnings (EA, 80): 80 ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A-C. Surprise and scaling; expectations; reaction | EA1-44 | bz_earnings, fund_xbrl, filings_meta, daily | ready (decision-2 checks on consensus) |
| D. What the beat is made of | EA45-52 | bz_earnings, fund_xbrl, filings_meta | ready |
| E. Timing of the release | EA53-65 | bz_earnings, filings_meta | ready (EA43, EA56 use release times from 2015) |
| F-G. Before the release; calendar time | EA66-80 | bz_earnings, daily | ready |

Priority A ready now: all 7 (EA1, EA2, EA4, EA5, EA19, EA24, EA71). Before 2015, take the smaller half's release date from `filings_meta` until the earnings rebuild.

### filings_events (FL, 96): 91 ready, 3 partial, 2 not ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A-B. 8-K items; combinations and timing | FL1-30 | filings_meta, daily | ready |
| C. Disclosure habits, periodic timing | FL31-47 | filings_meta, mcap | ready; partial FL44 (CORRESP/UPLOAD public date unknown) |
| D. Raising and returning capital | FL48-60 | filings_meta (events, IPOs) | ready |
| E. Mergers and contests | FL61-72 | filings_meta, merger_terms | ready; partial FL65, FL66 (merger terms: old top 1,000, to 2021) |
| F-G. Distress and exit; new listings | FL73-84 | filings_meta, splits | ready (FL83 uses a heuristic spin-off parent) |
| H. Index events | FL85-88 | index_sp500, russell | ready FL85, FL86; not ready FL87, FL88 (Russell estimate) |
| I. Dividends and splits | FL89-96 | dividends | ready (declaration dates from 2013) |

Priority A ready now: all 8 (FL18, FL28, FL31, FL34, FL49, FL73, FL78, FL91).

### filings_text (FT, 96): 96 not ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A-F. Change, tone, topics, earnings release, readability, event-timed | FT1-96 | filing_text (sections, features, EX-99), filings_meta | not ready (decision 3) |

Priority A ready now: none (16 A theses wait for the SEC extension).

### insider_trades (IN, 92): 91 ready, 1 partial
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Purchases | IN1-18 | form4, daily, mcap | ready; partial IN9 (same-day VWAP) |
| B-I. Who trades, sales and plans, grants, rare codes, reporting, track records, roster, peers | IN19-92 | form4, daily | ready (`aff10b5one` 2023 only) |

Priority A ready now: all 12 (IN1, IN2, IN5, IN10, IN25, IN27, IN32, IN35, IN50, IN61, IN76, IN80).

### institutional_holdings (OW, 94): 85 ready, 9 partial
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Following managers | OW1-22 | 13f, adv | ready (ADV types from 2011-Q4) |
| B. Crowd, flows, holder base | OW23-45 | 13f, adv, 13dg | ready |
| C. Holder pressure, common ownership | OW46-56 | 13f, adv, 13dg, daily | ready (computed from 13F directly) |
| D. When a 13F becomes public | OW57-66 | 13f | ready (confidential fields from 2013-Q2) |
| E-F. 13D/13G; options in 13F | OW67-85 | 13dg, 13f | ready |
| G. N-PORT | OW86-94 | nport | partial (2020-2023) |

Priority A ready now: all 7 (OW1, OW23, OW38, OW46, OW67, OW73, OW80).

### links_comovement (LC, 77): 4 ready, 73 not ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. News co-mention links | LC1-25 | links_news, bz_news | not ready; ready LC11, LC22 (same-day article co-mentions) |
| B. Holder-portfolio pressure | LC26-42 | links_13f | not ready |
| C. Common-ownership structure | LC43-50 | links_13f, links_tnic, links_text | not ready |
| D. Shared 5% blockholders | LC51-57 | links_block, 13dg | not ready; ready LC55, LC56 (per holder, from 13dg) |
| E. Price-learned graphs as benchmark | LC58-65 | links_price plus TNIC, text, news or 13F graphs | not ready |
| F. Combining graphs | LC66-77 | all graph kinds | not ready |

Priority A ready now: LC11 only. The other 14 A theses need the graph rebuilds.

### links_economic (LE, 80): 7 ready, 73 not ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Customers, suppliers, partners | LE1-32 | links_text | not ready |
| B. Competitors named in filings | LE33-44 | links_text | not ready |
| C. Text similarity and industry | LE45-70 | links_text, links_tnic, links_news | not ready; ready LE53 (SIC edges) |
| D. Fundamental-similarity peers | LE71-76 | links_fund, macro_etf | ready |
| E. Across economic graphs | LE77-80 | links_text | not ready |

Priority A ready now: none (all 17 A theses need text graphs).

### macro_etf (MA, 70): 67 ready, 3 partial
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Exposure × shock | MA1-20 | macro_etf, snap1530 (33 ETFs), daily | ready |
| B. Release days, FOMC, data news | MA21-41 | macro_etf (vintages, releases), macro_thin | ready; partial MA34 (GDPNow from 2014-07), MA35 (survey vintages backfilled before 2014-16), MA40 (SCE from 2014) |
| C. Exposures as characteristics | MA42-61 | macro_etf, Cboe | ready (MA50: `TEDRATE` ends 2022-01, other inputs fine) |
| D. ETFs as information | MA62-70 | macro_etf (ETF bars and opens) | ready |

Priority A ready now: all 9 (MA4, MA15, MA16, MA21, MA25, MA26, MA31, MA56, MA63).

### news (NW, 96): 86 ready, 6 partial, 4 not ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Moves with and without news | NW1-24 | bz_news, bz_earnings, daily, snap1530 | ready |
| B. Attention and coverage | NW25-38 | bz_news, daily, mcap | ready (author-based NW36 from 2018) |
| C. Event types from channels | NW39-69 | bz_news, daily | ready; not ready NW47 (`G12` graph) |
| D. Timing and the news cycle | NW70-76 | bz_news | ready |
| E. Co-mentions and spillovers | NW77-83 | bz_news, links_news | ready NW78-81; not ready NW77, NW82, NW83 (`G12`/`G2`) |
| F. Text rules without a model | NW84-90 | bz_news (title, teaser) | ready (NW89, NW90 from 2018-19) |
| G. Massive news | NW91-96 | massive_news | partial (2021-04 to 2023) |

Priority A ready now: NW1, NW2, NW3, NW4, NW7, NW8, NW19, NW39, NW41, NW71, NW73, NW78 (12 of 13). NW77 waits for the co-mention graph.

### short_selling (SH, 93): 64 ready, 29 partial
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Daily short flow | SH1-8 | finra_shvol, daily, ftd | ready |
| B. Short flow and price | SH9-25 | finra_shvol, daily | ready; partial SH23 (VWAP) |
| C. Retail and venue proxies | SH26-34 | finra_shvol, daily | ready |
| D. Market, peers, ETFs | SH35-41 | finra_shvol, daily, short_interest | ready; partial SH36 (VWAP), SH40 (ETF short interest) |
| E. Short interest | SH42-53 | short_interest | partial (2018-2023) |
| F. Flow against positions | SH54-59 | short_interest, finra_shvol | partial (2018-2023) |
| G. Fails and threshold lists | SH60-71 | ftd, threshold | ready; partial SH70 (threshold lists thin), SH71 (short interest) |
| H. Constraints, crowding, squeezes | SH72-81 | finra_shvol, ftd, short_interest | ready (`SHT`/`CI` fall back to flow-based measures before 2018) |
| I. Rule 201 and the calendar | SH82-87 | daily, snap1530, finra_shvol | ready |
| J. ATS and wholesalers | SH88-93 | ats_weekly | partial (2022-2023) |

Priority A ready now: SH1, SH3, SH12, SH13, SH14, SH26, SH60, SH76, SH77, SH79 (10 of 16). Partial: SH23 (VWAP); SH45, SH48, SH54, SH56, SH58 (short interest).

### analyst_actions (AN, 91): 1 ready, 82 partial, 8 not ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Rating changes | AN1-23 | bz_analyst, daily | partial (2012-2019) |
| B. Rating levels | AN24-31 | bz_analyst_level | not ready |
| C. Price targets | AN32-56 | bz_analyst, daily | partial (2012-2019) |
| D-F. Brokers; coverage; response to shocks | AN57-82 | bz_analyst, bz_news, daily | partial (2012-2019) |
| G. Spillovers | AN83-88 | bz_analyst, links_price, bz_news | partial; ready AN88 (analyst-channel article counts, no parsing) |
| H-I. Timing within the day; combined flow | AN89-91 | bz_analyst | partial (2012-2019) |

Priority A ready now: none. AN1, AN14, AN32-35, AN52, AN57, AN78 and AN79 are partial; AN28 is not ready (rating level).

### alternative (AL, 116): 62 ready, 48 partial, 6 not ready
| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. FDA drug approvals and generics | AL1-13 | fda, daily | ready; partial AL13 (trial conditions and interventions) |
| B. FDA devices | AL14-21 | fda | ready |
| C. FDA recalls | AL22-28 | fda | ready (from 2012-06); not ready AL28 (termination date not point in time) |
| D. FDA adverse events | AL29-31 | fda (FAERS) | partial (13-21 companies a year) |
| E. Clinical trials | AL32-46 | trials | ready AL32, AL34, AL35; partial AL33, AL39, AL41, AL42, AL43, AL45, AL46 (today's conditions or interventions); not ready AL36, AL37, AL38, AL40, AL44 (stop, completion or start dates; decision 4) |
| F. Patents: flow, value, quality | AL47-61 | patents | ready; partial AL47 (KPSS value on about 30% of grant weeks) |
| G. Patents: technology links | AL62-69 | patents | ready |
| H. Federal contracts | AL70-83 | contracts | partial (2012-2021) |
| I. Lobbying | AL84-94 | lobbying | ready; partial AL93 (contract-based government set) |
| J. Congress | AL95-103 | congress | partial (2014 on) |
| K. Wikipedia page views | AL104-114 | wiki | partial (former top 1,000) |
| L. Combinations | AL115-116 | patents, wiki, fda | partial AL115 (wiki); ready AL116 |

Priority A ready now: AL1, AL23, AL32, AL48, AL62. Partial: AL41 (conditions), AL47 (KPSS), AL104 (wiki).

### cross_source (XS, 154): 68 ready, 50 partial, 36 not ready
Rules applied:
- `INFO_H`, `QUIET`, `NSRC` and `MAT` include analyst rating changes, so theses built on them are partial (2012-2019) until the analyst rebuild.
- A thesis is partial when a text component is "omitted if absent", and not ready when text is core.

| Section | IDs | Sources | Readiness |
|---|---|---|---|
| A. Informed vs uninformed moves | XS1-16 | bz_news, filings_meta, bz_earnings, bz_analyst, form4, 13f, finra_shvol, wiki, links_text | ready XS10, XS11; not ready XS16 (text graphs); partial the other 13 (`INFO_H`/`QUIET`/`MAT` analyst flags; XS9 wiki; XS15 target dispersion) |
| B. Drift after real information | XS17-49 | bz_earnings, fund_xbrl, bz_analyst, form4, 13f, filing_text, contracts, wiki | ready XS18, 19, 21, 22, 23, 25, 26, 29, 33, 43, 46, 47; not ready XS24, 30, 37, 38 (text), XS31 (news graph), XS34 (segments); partial XS17, 27, 28, 32, 39, 40, 41, 42, 44, 48, 49 (analyst), XS20 (short interest), XS35, 45 (contracts), XS36 (wiki) |
| C. Agreement between informed groups | XS50-78 | form4, bz_analyst, finra_shvol, short_interest, 13f, fund_xbrl, filings_meta, congress | ready XS51, 52, 56-60, 63, 67-74, 76, 77; not ready XS61 (text); partial XS50, 53, 55, 64, 65, 66, 78 (analyst), XS54, 75 (short interest), XS62 (congress) |
| D. Information along company links | XS79-101 | links_text, links_tnic, links_news, links_13f, segments, 13f | ready XS81, XS91; partial XS98 (short interest), XS100 (analyst); not ready the other 19 (text, TNIC, news or 13F graphs, segments) |
| E. Forced flows vs information | XS102-116 | index_sp500, russell, 13f, finra_shvol, filings_meta, form4, dividends, macro_etf | ready except XS103 (Russell estimate, not ready) and XS109, XS112 (`QUIET`/`INFO_H`, partial) |
| F. Capital, distress, macro, text | XS117-154 | fund_xbrl, filings_meta, macro_etf, fda, trials, patents, lobbying, filing_text, 13f, massive_news | not ready XS119, 128, 133, 141, 142, 143, 144, 154 (text or segments); partial XS117, 122, 145 (text component), XS131 (contracts), XS137 (wiki), XS147 (Massive), XS148 (put/call to 2019, margin vintage), XS151 (analyst); ready the other 22 |

Priority A ready now: XS11, XS18, XS19, XS21, XS23, XS51, XS110 (7 of 24). Partial: XS1, 2, 4, 5, 7, 12, 17, 32, 39, 50, 55, 117. Not ready: XS16, XS30, XS79, XS92, XS93.

## Summary

| Catalogue | Theses | Ready | Partial | Not ready | Verdict |
|---|---|---|---|---|---|
| px_short | 77 | 69 | 8 | 0 | Almost all ready; the 8 VWAP theses wait for the ticks. |
| px_momentum | 75 | 73 | 2 | 0 | Ready; PM9 and PM41 use VWAP. |
| px_risk | 67 | 65 | 2 | 0 | Ready; PR1 and PR9 use `r_vwap`. |
| px_stat_arb | 82 | 81 | 1 | 0 | Ready; PA54 uses VWAP. |
| fu_levels | 94 | 94 | 0 | 0 | Fully ready. |
| fu_changes | 88 | 88 | 0 | 0 | Fully ready. |
| fu_structure | 93 | 61 | 1 | 31 | Segments (FS1-28) and class tables (FS33, FS35, FS36) wait for the SEC extension. |
| earnings | 80 | 80 | 0 | 0 | Ready; decision-2 checks apply; use the 8-K date for new names. |
| filings_events | 96 | 91 | 3 | 2 | Ready apart from merger terms, CORRESP timing and the Russell estimate. |
| filings_text | 96 | 0 | 0 | 96 | Blocked by decision 3 until the text extension is verified. |
| insider_trades | 92 | 91 | 1 | 0 | Ready; IN9 uses VWAP. |
| institutional_holdings | 94 | 85 | 9 | 0 | Ready; the N-PORT section is 2020-2023 only. |
| links_comovement | 77 | 4 | 0 | 73 | Blocked by the news, 13F and blockholder graph rebuilds. |
| links_economic | 80 | 7 | 0 | 73 | Blocked by the text graphs; only fundamental peers and LE53 are ready. |
| macro_etf | 70 | 67 | 3 | 0 | Ready; GDPNow, SCE and survey vintages are short. |
| news | 96 | 86 | 6 | 4 | Ready; Massive is short history; the co-mention graph blocks NW47 and NW77, NW82, NW83. |
| short_selling | 93 | 64 | 29 | 0 | Flow and fails ready; short interest 2018+, ATS 2022+. |
| analyst_actions | 91 | 1 | 82 | 8 | 2012-2019 only until the rebuild; rating levels (AN24-31) not ready. |
| alternative | 116 | 62 | 48 | 6 | FDA, patents and lobbying ready. Contracts to 2021, wiki on old names, congress from 2014. Trials limited by decision 4. |
| cross_source | 154 | 68 | 50 | 36 | Analyst flags in `INFO_H` make many partial; the link section is mostly blocked. |
| **Total** | **1,811** | **1,237** | **245** | **329** | |

**Unblocking levers, by theses moved:**
- Analyst rebuild with rating level: 82 partial and 8 not ready in analyst_actions, plus 34 cross_source theses.
- Filing text and text graphs: 96 FT, 73 LE and about 30 XS.
- News and 13F graph rebuilds: 73 LC, plus NW47, NW77, NW82 and NW83.
- Segments and share classes: 31 FS.
- Tick download: 16 VWAP theses.
- Contracts re-pull: 15 AL and 3 XS.

**Notes for the owner:**
- The company-links card says the stored edge files (`sic`, `news_bz`, `own13f`, `tnic3`, `customer`) were rebuilt for the top 2,000 on 2026-12-16. They are classed not ready here because of your rule on link graphs. If you accept them, some LC theses move (LC5, LC7, LC8, LC17, LC25 use the stored `news_bz` table), and so does LE47 (TNIC).
- `links_news` and `links_13f` are built from `bz_news` and `13f`, which are both ready, so these rebuilds need no new download.
- `links_fund` and `links_price` are counted ready because they are computed on demand from ready data. Neither has been run on the top 2,000 yet.
