# r2_xs21_ea_insider_contra_response__ctr1_z_h20

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); as __ctr1, DEC(x, 20) (short hold), z-scored.

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.82 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.73 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 82% / 41% / 56% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.79 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.79 |
| residual Sharpe after momentum and reversal | 0.82 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.74 |
| rank IC x 100 | 0.26 | -0.14 |
| IC t-stat | 1.11 | -0.70 |
| P&L t-stat, gross, unsmoothed | 2.34 | 2.61 |
| Sharpe, gross, best-net half-life | 0.70 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.33 |
| best-net half-life | 20 | 5 |
| style R² | 0.06 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.78 | **0.82** | 0.06 | -0.06 | 0.03 |
| unsmoothed (h0) | 0.77 | 0.80 | 0.06 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.10 | -0.02 | -0.02 | -0.03 | 0.15 | 0.07 | 0.11 | -0.03 | -0.11 | -0.10 | -0.17 | -0.12 | 0.10 | 0.06 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.77 | -0.03% | 1.57% | 12.4% |
| 2 | 0.15 | 0.73 | 0.34% | 1.22% | 9.6% |
| 5 | 0.23 | 0.78 | 0.52% | 1.06% | 8.4% |
| 10 | 0.20 | 0.69 | 0.48% | 0.92% | 7.3% |
| 20 | 0.38 | 0.70 | 0.84% | 0.49% | 3.9% |
| 40 | 0.33 | 0.65 | 0.67% | 0.39% | 3.1% |
| 60 | 0.33 | 0.64 | 0.63% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.19 | 0.24 | 0.26 | 0.24 | 0.18 | 0.17 | 0.20 | 0.19 | 0.37 | 0.34 | 0.33 | 0.40 | 0.42 | 0.46 | 0.52 | 0.56 | 0.56 | 0.59 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.54 | 0.84 | 0.02 | -0.93 | 0.17 | -0.24 |
| 2013 | 0.75 | 1.06 | 0.42 | 1.20 | 0.36 | 0.17 | -0.16 |
| 2014 | 0.56 | 0.77 | 0.13 | -0.07 | -1.04 | 0.01 | -0.36 |
| 2015 | 0.82 | 1.60 | 1.03 | 2.58 | 1.78 | 1.05 | 0.73 |
| 2016 | -1.48 | -0.21 | -0.68 | -0.14 | -0.85 | -0.60 | -0.93 |
| 2017 | 0.07 | 0.92 | 0.32 | 0.41 | -0.33 | 1.24 | 0.94 |
| 2018 | -0.52 | -0.21 | -0.90 | -0.37 | -1.44 | 0.66 | 0.32 |
| 2019 | 0.60 | 0.71 | 0.09 | 1.11 | 0.22 | 1.56 | 1.23 |
| 2020 | -0.13 | 0.96 | 0.58 | 1.34 | 0.77 | 1.50 | 1.20 |
| 2021 | 2.15 | 0.96 | 0.48 | 0.90 | 0.23 | 0.81 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.78

- Top 1% of name-days: 82% of the gross P&L (41% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.57% against 1.76%).
- Against the market: long side 1.50% a year (Sharpe 0.62), short side 0.27% (Sharpe 0.11; positive = its names lagged the market); long share 85%. Raw: long 7.59%, short -5.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.46% | 0.79 | 0.24 |
| mid | 2% | 0.04% | 0.02 | 0.22 |
| high | 15% | 0.26% | 0.19 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.259% | 14.7% | 367 |
| ASPS@2009-08-10 | ASPS | 0.130% | 7.4% | 1621 |
| HIBB@2004-01-02 | HIBB | 0.108% | 6.1% | 1818 |
| PLCE@2004-01-02 | PLCE | 0.108% | 6.1% | 1818 |
| SCTY@2012-12-13 |  | 0.105% | 6.0% | 559 |
| OPK@2007-06-13 | OPK | 0.099% | 5.6% | 987 |
| VSTO@2015-02-10 | VSTO | 0.091% | 5.2% | 1096 |
| RLYP@2013-11-15 |  | 0.090% | 5.1% | 334 |
| ORI@2004-01-02 | ORI | -0.084% | -4.8% | 1818 |
| MTSC@2004-01-02 |  | 0.083% | 4.7% | 1704 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01700 | 95.1% | 1.6162% | 9.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.02082 | 67.6% | 1.4077% | 8.0% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.01210 | -58.3% | 0.7053% | 4.0% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | -0.02288 | 28.4% | -0.6496% | -3.7% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | 0.02286 | 28.3% | 0.6467% | 3.7% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00706 | 73.1% | 0.5160% | 2.9% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01307 | 39.3% | -0.5133% | -2.9% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00994 | -51.4% | -0.5108% | -2.9% |  |
| 2015-12-16 | SCTY@2012-12-13 | SCTY | 0.01424 | 34.1% | 0.4849% | 2.8% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00811 | 58.6% | 0.4751% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.77

- Top 1% of name-days: 83% of the gross P&L (45% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.59% against 1.68%).
- Against the market: long side 1.55% a year (Sharpe 0.64), short side 0.13% (Sharpe 0.05; positive = its names lagged the market); long share 92%. Raw: long 6.12%, short -4.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.23% | 0.66 | 0.19 |
| mid | -2% | -0.04% | -0.02 | 0.17 |
| high | 29% | 0.49% | 0.35 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | 0.176% | 10.4% | 1428 |
| SCTY@2012-12-13 |  | 0.169% | 10.0% | 439 |
| ARVN@2018-09-27 | ARVN | 0.141% | 8.4% | 287 |
| AVII@2004-01-02 | SRPT | 0.138% | 8.2% | 1330 |
| HIBB@2004-01-02 | HIBB | 0.130% | 7.7% | 1428 |
| ASPS@2009-08-10 | ASPS | 0.105% | 6.3% | 1276 |
| KMRT@2004-01-02 | SHLD | 0.102% | 6.1% | 833 |
| OVAS@2013-04-30 | OVAS | 0.101% | 6.0% | 285 |
| FNB@2004-01-02 | FNB | -0.099% | -5.9% | 1428 |
| AXK@2004-01-02 | AXDX | 0.096% | 5.7% | 757 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01100 | 95.1% | 1.0455% | 6.2% |  |
| 2015-12-16 | SCTY@2012-12-13 | SCTY | 0.02115 | 34.1% | 0.7204% | 4.3% |  |
| 2016-04-06 | AVII@2004-01-02 | SRPT | 0.03608 | 19.3% | 0.6965% | 4.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00973 | -64.1% | 0.6241% | 3.7% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | -0.02171 | 28.4% | -0.6165% | -3.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00981 | -61.3% | 0.6010% | 3.6% |  |
| 2015-04-07 | OVAS@2013-04-30 | OVAS | -0.04779 | -11.6% | 0.5527% | 3.3% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01045 | -51.4% | -0.5369% | -3.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00933 | 55.7% | 0.5192% | 3.1% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00865 | 58.6% | 0.5073% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.15 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **45,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
