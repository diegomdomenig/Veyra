# r2_fs42_bb_price_anchor__band10

Leg: 1 where the close of t-1 is within 10% of the anchor either way, 0 for other anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.97 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.68 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 8.9% |
| cost-model cost a year | 3.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.91% / -0.30% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.40 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.39 | 0.18 |
| residual Sharpe after momentum and reversal | 0.97 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.44 |
| rank IC x 100 | 0.04 | 0.16 |
| IC t-stat | 0.29 | 1.07 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.60 |
| Sharpe, gross, best-net half-life | 0.65 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.00 |
| best-net half-life | 5 | 5 |
| style R² | 0.14 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.65 | **0.97** | -0.13 | -0.15 | 0.11 |
| unsmoothed (h0) | 0.39 | 0.62 | -0.11 | -0.11 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.09 | -0.05 | 0.05 | -0.01 | -0.08 | -0.21 | 0.26 | -0.11 | -0.07 | 0.09 | 0.02 | 0.00 | 0.03 | -0.07 | 0.14 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.39 | -2.57% | 3.27% | 25.9% |
| 2 | -0.20 | 0.55 | -0.50% | 1.61% | 12.8% |
| 5 | 0.10 | 0.65 | 0.25% | 1.12% | 8.9% |
| 10 | -0.00 | 0.44 | -0.01% | 0.86% | 6.8% |
| 20 | -0.20 | 0.23 | -0.45% | 0.72% | 5.7% |
| 40 | -0.26 | 0.11 | -0.57% | 0.56% | 4.4% |
| 60 | -0.36 | 0.00 | -0.76% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.17 | 0.08 | 0.03 | -0.02 | 0.08 | 0.11 | 0.11 | 0.20 | 0.13 | 0.24 | 0.22 | 0.32 | 0.32 | 0.24 | 0.27 | 0.27 | 0.25 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 1.72 | 1.05 | 1.60 | -0.03 | 1.72 | 1.05 |
| 2013 | 0.25 | 0.49 | -0.18 | 1.04 | -0.52 | 0.49 | -0.18 |
| 2014 | 0.20 | 0.40 | -0.37 | 0.29 | -1.56 | 0.40 | -0.37 |
| 2015 | 0.05 | 0.76 | 0.12 | 0.34 | -1.40 | 0.76 | 0.12 |
| 2016 | -0.85 | 0.02 | -0.76 | -1.86 | -3.78 | 0.02 | -0.76 |
| 2017 | -0.74 | 0.50 | -0.14 | -0.77 | -2.34 | 0.50 | -0.14 |
| 2018 | -0.08 | 0.24 | -0.37 | -0.16 | -1.81 | 0.24 | -0.37 |
| 2019 | 0.01 | 0.79 | 0.14 | 0.86 | -0.80 | 0.79 | 0.14 |
| 2020 | 0.53 | 0.71 | 0.34 | 0.50 | -0.54 | 0.71 | 0.34 |
| 2021 | 0.37 | 0.97 | 0.53 | 1.39 | 0.12 | 0.97 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.65

- Top 1% of name-days: 73% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.66% against 1.62%).
- Against the market: long side 1.91% a year (Sharpe 0.66), short side -0.30% (Sharpe -0.12; positive = its names lagged the market); long share 119%. Raw: long 9.80%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.51% | 0.42 | 0.22 |
| mid | 29% | 0.47% | 0.30 | 0.31 |
| high | 39% | 0.64% | 0.35 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QDEL@2004-01-02 | QDEL | 0.128% | 7.9% | 720 |
| AAWW@2006-05-31 | AAWW | 0.114% | 7.0% | 1754 |
| MYGN@2004-01-02 | MYGN | 0.114% | 7.0% | 1055 |
| ASIXw@2016-09-15 | ASIX | -0.112% | -6.9% | 501 |
| AAON@2004-01-02 | AAON | 0.105% | 6.5% | 1410 |
| FII@2004-01-02 | FHI | 0.095% | 5.9% | 1088 |
| FCNCA@2004-01-02 | FCNCA | -0.091% | -5.6% | 401 |
| NTGR@2004-01-02 | NTGR | -0.089% | -5.5% | 1303 |
| NLNK@2011-11-11 | NLNK | 0.088% | 5.4% | 291 |
| SYMC@2004-01-02 | NLOK | -0.087% | -5.4% | 1318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-21 | GY@2004-01-02 | AJRD | 0.02734 | 25.5% | 0.6978% | 4.3% |  |
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.02216 | 29.2% | 0.6471% | 4.0% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | -0.01460 | -35.2% | 0.5147% | 3.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00653 | 76.6% | -0.5000% | -3.1% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00988 | 46.9% | -0.4633% | -2.9% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | 0.01351 | 32.3% | 0.4368% | 2.7% |  |
| 2021-01-06 | WFSL@2004-01-02 | WAFD | 0.04300 | 9.5% | 0.4068% | 2.5% |  |
| 2020-03-24 | CRMT@2004-01-02 | CRMT | -0.01549 | 25.6% | -0.3967% | -2.4% |  |
| 2020-03-26 | AAON@2004-01-02 | AAON | 0.02692 | 13.2% | 0.3564% | 2.2% |  |
| 2015-08-26 | CAM@2004-01-02 | CAM | 0.00819 | 41.1% | 0.3368% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 112% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.95% against 0.95%).
- Against the market: long side 1.43% a year (Sharpe 0.45), short side -0.48% (Sharpe -0.18; positive = its names lagged the market); long share 151%. Raw: long 9.31%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.12% | 0.09 | 0.22 |
| mid | 18% | 0.17% | 0.12 | 0.30 |
| high | 69% | 0.65% | 0.35 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LCC@2005-09-27 | AAL | 0.118% | 12.4% | 641 |
| FII@2004-01-02 | FHI | 0.113% | 11.9% | 1028 |
| LOGM@2009-07-01 | LOGM | -0.110% | -11.6% | 1635 |
| ANK@2004-01-02 | ATNI | -0.108% | -11.4% | 187 |
| ALXN@2004-01-02 | ALXN | 0.104% | 11.0% | 1210 |
| ADBE@2004-01-02 | ADBE | -0.103% | -10.9% | 1839 |
| PRGS@2004-01-02 | PRGS | 0.098% | 10.3% | 1391 |
| EBAY@2004-01-02 | EBAY | 0.095% | 10.1% | 1365 |
| GPN@2004-01-02 | GPN | -0.093% | -9.8% | 474 |
| IBOC@2004-01-02 | IBOC | 0.091% | 9.6% | 230 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.03157 | 29.2% | 0.9219% | 9.7% |  |
| 2020-12-21 | GY@2004-01-02 | AJRD | 0.03020 | 25.5% | 0.7708% | 8.1% |  |
| 2020-03-16 | SWKS@2004-01-02 | SWKS | 0.02894 | -18.2% | -0.5264% | -5.6% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | -0.00993 | 50.4% | -0.5007% | -5.3% |  |
| 2020-03-18 | MHP@2004-01-02 | SPGI | 0.02866 | -15.2% | -0.4353% | -4.6% |  |
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.00779 | 54.8% | 0.4269% | 4.5% |  |
| 2020-03-16 | GPN@2004-01-02 | GPN | 0.02185 | -19.2% | -0.4189% | -4.4% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.02425 | -17.1% | -0.4153% | -4.4% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.01085 | 37.8% | 0.4098% | 4.3% |  |
| 2020-03-16 | SLM@2004-01-02 | SLM | 0.02242 | -17.8% | -0.3991% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.50 | 0.06 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **56,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
