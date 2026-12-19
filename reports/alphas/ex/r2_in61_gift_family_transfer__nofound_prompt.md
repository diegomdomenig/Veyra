# r2_in61_gift_family_transfer__nofound_prompt

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; owners whose stake is worth < 1% of the market cap at E - 1 (not founders), events whose earliest trade date is at most 5 sessions before E (prompt reports).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 464% / 38% / 150% |
| rank IC (1 session ahead), mean | -0.0096 |
| IC information ratio, annualised | -1.50 |
| IC t-stat (Newey-West, 10 lags) | -3.84 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.72 |
| residual Sharpe after momentum and reversal | 0.58 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.77 |
| rank IC x 100 | -0.96 | -0.24 |
| IC t-stat | -3.84 | -1.26 |
| P&L t-stat, gross, unsmoothed | 1.94 | 2.20 |
| Sharpe, gross, best-net half-life | 0.59 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.46 |
| best-net half-life | 5 | 0 |
| style R² | 0.01 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.58** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.62 | 0.58 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.04 | -0.03 | 0.04 | -0.00 | 0.04 | -0.00 | 0.03 | -0.01 | -0.04 | -0.03 | -0.04 | -0.03 | 0.02 | 0.01 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.62 | 0.33% | 0.48% | 3.8% |
| 2 | 0.27 | 0.60 | 0.43% | 0.37% | 3.0% |
| 5 | 0.29 | 0.59 | 0.47% | 0.33% | 2.6% |
| 10 | 0.09 | 0.38 | 0.16% | 0.30% | 2.4% |
| 20 | -0.02 | 0.25 | -0.03% | 0.28% | 2.2% |
| 40 | -0.00 | 0.27 | -0.00% | 0.27% | 2.1% |
| 60 | 0.10 | 0.38 | 0.19% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.96 | -0.94 | -0.85 | -0.85 | -0.91 | -0.90 | -0.97 | -0.96 | -0.93 | -0.79 | -0.75 | -0.77 | -0.76 | -0.76 | -0.86 | -0.84 | -0.77 | -0.86 | -0.86 | -0.86 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 0.07 | -0.38 | 0.07 | -0.38 | 0.28 | -0.08 |
| 2013 | -0.65 | 1.31 | 0.89 | 1.31 | 0.89 | 1.28 | 0.93 |
| 2014 | -1.73 | 1.17 | 0.66 | 1.17 | 0.66 | 0.89 | 0.54 |
| 2015 | -0.88 | 0.99 | 0.63 | 0.99 | 0.63 | 0.64 | 0.34 |
| 2016 | -1.29 | 0.32 | -0.45 | 0.32 | -0.45 | -0.72 | -1.08 |
| 2017 | -1.71 | -2.01 | -2.32 | -2.01 | -2.32 | -1.73 | -1.99 |
| 2018 | -0.11 | 1.17 | 0.78 | 1.17 | 0.78 | 1.58 | 1.23 |
| 2019 | -1.82 | 0.04 | -0.32 | 0.04 | -0.32 | 0.03 | -0.22 |
| 2020 | -1.85 | 0.99 | 0.49 | 0.99 | 0.49 | 1.00 | 0.76 |
| 2021 | -0.27 | 1.52 | 1.24 | 1.52 | 1.24 | 1.44 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 464% of the gross P&L (38% of the absolute contributions); top 10 names: 150%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.99% against 0.96%).
- Against the market: long side 1.34% a year (Sharpe 0.71), short side -0.34% (Sharpe -0.29; positive = its names lagged the market); long share 135%. Raw: long 5.49%, short -4.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.10% | 0.12 | 0.11 |
| mid | 11% | 0.11% | 0.10 | 0.15 |
| high | 78% | 0.76% | 0.58 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | 0.302% | 31.4% | 1258 |
| W@2014-10-02 | W | 0.230% | 23.8% | 726 |
| TWLO@2016-06-23 | TWLO | 0.220% | 22.9% | 547 |
| ROKU@2017-09-28 | ROKU | 0.187% | 19.4% | 417 |
| AMZN@2004-01-02 | AMZN | 0.180% | 18.7% | 1507 |
| MNK@2013-07-01 | MNK | -0.135% | -14.0% | 657 |
| IDXX@2004-01-02 | IDXX | 0.124% | 12.9% | 1507 |
| TDCw@2007-09-12 | TDC | 0.118% | 12.3% | 1507 |
| MOT@2004-01-02 | MSI | 0.110% | 11.4% | 1507 |
| SPWRA@2008-09-30 | SPWR | 0.108% | 11.2% | 1328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.01543 | -43.3% | -0.6677% | -6.9% |  |
| 2012-08-07 | BSFT@2010-06-16 | BSFT | 0.01548 | 34.2% | 0.5299% | 5.5% |  |
| 2021-02-05 | TDCw@2007-09-12 | TDC | 0.01423 | 37.1% | 0.5276% | 5.5% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00785 | 64.4% | 0.5056% | 5.3% |  |
| 2021-02-09 | GLUU@2007-03-22 | GLUU | 0.01386 | 34.9% | 0.4843% | 5.0% |  |
| 2021-02-08 | TDCw@2007-09-12 | TDC | 0.01387 | 30.1% | 0.4178% | 4.3% |  |
| 2015-03-12 | ACAD@2004-05-27 | ACAD | 0.01877 | -22.2% | -0.4169% | -4.3% |  |
| 2018-07-26 | FB@2012-05-18 | FB | 0.02057 | -19.0% | -0.3900% | -4.1% |  |
| 2018-04-27 | INT@2004-01-02 | INT | 0.01819 | -21.3% | -0.3872% | -4.0% |  |
| 2020-09-21 | ROKU@2017-09-28 | ROKU | 0.02091 | 17.7% | 0.3694% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.93 | -0.79 | -0.71 |

## Trials

Trials in this window, every evaluation counted: **85,619**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
