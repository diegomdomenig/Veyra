# r2_fs88_line_item_withdrawal__newneg_h63

As __newneg, new lines of the last 63 sessions.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.82 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.99 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 23% / -22% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 1.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.82 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.30 |
| residual Sharpe after momentum and reversal | 0.82 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 1.02 |
| rank IC x 100 | -0.11 | -0.05 |
| IC t-stat | -0.66 | -0.30 |
| P&L t-stat, gross, unsmoothed | 1.11 | 0.94 |
| Sharpe, gross, best-net half-life | 0.80 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.57 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.82** | 0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.35 | 0.38 | 0.03 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.00 | -0.01 | -0.01 | -0.09 | 0.06 | 0.03 | 0.04 | 0.03 | -0.03 | -0.03 | 0.02 | -0.03 | -0.08 | 0.03 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.00 | 0.35 | -0.01% | 0.68% | 5.4% |
| 2 | 0.10 | 0.39 | 0.24% | 0.50% | 4.0% |
| 5 | 0.17 | 0.44 | 0.39% | 0.43% | 3.4% |
| 10 | 0.22 | 0.48 | 0.48% | 0.38% | 3.0% |
| 20 | 0.30 | 0.56 | 0.61% | 0.33% | 2.6% |
| 40 | 0.43 | 0.70 | 0.76% | 0.28% | 2.3% |
| 60 | 0.52 | 0.80 | 0.85% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.13 | -0.13 | -0.12 | -0.13 | -0.12 | -0.14 | -0.17 | -0.17 | -0.16 | -0.14 | -0.15 | -0.13 | -0.16 | -0.15 | -0.11 | -0.13 | -0.18 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.13 | 1.05 | 0.65 | 0.81 | 0.25 | 1.05 | 0.65 |
| 2015 | 0.25 | 2.45 | 2.09 | 0.97 | 0.57 | 2.45 | 2.09 |
| 2016 | -0.31 | -0.30 | -0.60 | -1.00 | -1.33 | -0.30 | -0.60 |
| 2017 | 0.22 | 1.40 | 1.08 | 0.17 | -0.28 | 1.40 | 1.08 |
| 2018 | -0.06 | 1.83 | 1.52 | 1.55 | 1.15 | 1.83 | 1.52 |
| 2019 | -0.56 | -1.15 | -1.44 | -0.77 | -1.17 | -1.15 | -1.44 |
| 2020 | 0.23 | 1.33 | 1.04 | 0.98 | 0.62 | 1.33 | 1.04 |
| 2021 | -0.56 | 0.95 | 0.66 | 0.73 | 0.31 | 0.95 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: -68% of the gross P&L (23% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.51% against 1.31%).
- Against the market: long side -0.16% a year (Sharpe -0.17), short side 1.47% (Sharpe 0.83; positive = its names lagged the market); long share -12%. Raw: long 5.43%, short -4.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.24% | 1.03 | 0.25 |
| mid | -10% | -0.13% | -0.10 | 0.27 |
| high | 16% | 0.20% | 0.25 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.153% | -11.7% | 1826 |
| TSRO@2012-06-28 |  | -0.147% | -11.2% | 1255 |
| FRX@2004-01-02 |  | -0.099% | -7.6% | 122 |
| KERX@2004-01-02 | KERX | 0.095% | 7.2% | 755 |
| ESPR@2013-06-26 | ESPR | 0.068% | 5.2% | 1762 |
| GCA@2005-09-23 | EVRI | 0.067% | 5.1% | 648 |
| FOLD@2007-05-31 | FOLD | -0.063% | -4.8% | 1783 |
| ANAC@2010-11-24 |  | -0.062% | -4.7% | 568 |
| OII@2004-01-02 | OII | 0.061% | 4.7% | 1548 |
| GGC@2004-01-02 |  | -0.061% | -4.6% | 648 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00986 | 84.4% | -0.8317% | -6.3% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.02689 | 27.5% | -0.7401% | -5.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00634 | 108.0% | -0.6851% | -5.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00324 | 171.6% | -0.5559% | -4.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00436 | 120.1% | -0.5235% | -4.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00556 | 88.3% | -0.4916% | -3.7% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01005 | 47.2% | -0.4737% | -3.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00539 | 83.0% | -0.4475% | -3.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00465 | 92.5% | -0.4300% | -3.3% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00596 | 69.6% | -0.4148% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -271% of the gross P&L (34% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.27% against 0.87%).
- Against the market: long side -0.15% a year (Sharpe -0.13), short side 1.04% (Sharpe 0.40; positive = its names lagged the market); long share -18%. Raw: long 5.43%, short -4.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 101% | 0.88% | 0.55 | 0.25 |
| mid | -21% | -0.18% | -0.11 | 0.27 |
| high | 20% | 0.17% | 0.13 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.256% | -29.4% | 1826 |
| GMCR@2004-01-02 |  | -0.138% | -15.9% | 541 |
| ATW@2004-01-02 |  | 0.125% | 14.4% | 942 |
| IMMU@2004-01-02 |  | -0.122% | -14.0% | 926 |
| MFRM@2011-11-18 |  | -0.115% | -13.2% | 669 |
| ATKR@2016-06-10 | ATKR | -0.104% | -12.0% | 1155 |
| PCTY@2014-03-19 | PCTY | -0.104% | -11.9% | 1574 |
| AVM@2004-01-02 |  | -0.104% | -11.9% | 1717 |
| CRK@2004-01-02 | CRK | 0.101% | 11.6% | 312 |
| WFR@2004-01-02 | SUNE | 0.099% | 11.4% | 477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01524 | 88.3% | -1.3465% | -15.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.01325 | 98.0% | -1.2985% | -14.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01021 | 114.4% | -1.1678% | -13.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.01165 | 83.0% | -0.9665% | -11.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.01248 | 71.9% | -0.8980% | -10.3% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.01229 | -67.2% | 0.8261% | 9.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00750 | 108.0% | -0.8098% | -9.3% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | -0.02456 | 27.5% | -0.6761% | -7.8% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01349 | 47.2% | -0.6358% | -7.3% |  |
| 2020-11-09 | CHEF@2011-07-28 | CHEF | -0.01410 | 42.7% | -0.6019% | -6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.05 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **49,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
