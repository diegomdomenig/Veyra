# r2_fs88_line_item_withdrawal__is_h63

Income-statement withdrawals of the last 63 sessions.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.23** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.35 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.24 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -329% / 45% / 14% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 2.3% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.17 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.03 | -0.08 |
| residual Sharpe after momentum and reversal | 0.35 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.17 |
| rank IC x 100 | 0.27 | 0.19 |
| IC t-stat | 0.82 | 0.70 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.28 |
| Sharpe, gross, best-net half-life | 0.23 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.05 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.23 | **0.35** | 0.01 | -0.13 | 0.03 |
| unsmoothed (h0) | -0.03 | 0.10 | 0.02 | -0.13 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | -0.03 | 0.02 | -0.05 | -0.10 | 0.02 | 0.16 | 0.04 | 0.01 | -0.03 | -0.08 | -0.03 | -0.06 | 0.05 | 0.05 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | -0.03 | -0.55% | 0.37% | 3.0% |
| 2 | -0.15 | -0.00 | -0.40% | 0.31% | 2.4% |
| 5 | -0.17 | -0.02 | -0.45% | 0.29% | 2.3% |
| 10 | -0.33 | -0.19 | -0.93% | 0.28% | 2.2% |
| 20 | -0.28 | -0.14 | -0.83% | 0.29% | 2.3% |
| 40 | 0.08 | 0.23 | 0.24% | 0.29% | 2.3% |
| 60 | -0.00 | 0.16 | -0.01% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.22 | 0.17 | 0.21 | 0.16 | 0.25 | 0.31 | 0.35 | 0.38 | 0.50 | 0.56 | 0.49 | 0.49 | 0.33 | 0.26 | 0.38 | 0.43 | 0.38 | 0.25 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 2.61 | -0.60 | -0.80 | -1.45 | -1.66 | -0.60 | -0.80 |
| 2015 | 0.13 | 0.33 | 0.17 | -0.67 | -0.99 | 0.33 | 0.17 |
| 2016 | -0.58 | -0.05 | -0.26 | -0.03 | -0.28 | -0.05 | -0.26 |
| 2017 | 0.40 | 1.51 | 1.41 | 0.64 | 0.55 | 1.51 | 1.41 |
| 2018 | -0.61 | 0.39 | 0.19 | -0.89 | -1.11 | 0.39 | 0.19 |
| 2019 | 1.44 | 0.28 | 0.06 | 1.19 | 0.96 | 0.28 | 0.06 |
| 2020 | 1.34 | -0.35 | -0.49 | 0.73 | 0.58 | -0.35 | -0.49 |
| 2021 | -1.44 | 0.33 | 0.12 | -0.72 | -0.95 | 0.33 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.23

- Top 1% of name-days: -329% of the gross P&L (45% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.66% against 0.68%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 0.69% (Sharpe 0.23; positive = its names lagged the market); long share -2%. Raw: long 3.24%, short -2.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 164% | 1.11% | 0.65 | 0.16 |
| mid | -28% | -0.19% | -0.08 | 0.21 |
| high | -35% | -0.24% | -0.14 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | 0.337% | 49.8% | 374 |
| REGI@2012-01-19 | REGI | -0.290% | -42.9% | 1540 |
| SGMS@2004-01-02 | SGMS | -0.254% | -37.6% | 1540 |
| SNCR@2006-06-15 | SNCR | 0.251% | 37.1% | 804 |
| NTN@2004-01-02 | BTX | 0.235% | 34.8% | 127 |
| IMMU@2004-01-02 |  | -0.193% | -28.5% | 689 |
| CDE@2004-01-02 | CDE | 0.182% | 27.0% | 1049 |
| LC@2014-12-11 | LC | -0.180% | -26.6% | 478 |
| CLSK@2020-01-24 | CLSK | 0.176% | 26.0% | 220 |
| FMI@2013-09-25 |  | -0.171% | -25.2% | 682 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.04160 | -46.0% | 1.9143% | 28.4% |  |
| 2017-09-19 | SNCR@2006-06-15 | SNCR | -0.03770 | -41.4% | 1.5598% | 23.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.01568 | 98.0% | -1.5367% | -22.8% |  |
| 2017-06-23 | SNCR@2006-06-15 | SNCR | -0.03798 | 33.3% | -1.2660% | -18.8% |  |
| 2019-05-06 | SBGI@2004-01-02 | SBGI | -0.03216 | 34.5% | -1.1111% | -16.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.02169 | 47.8% | -1.0369% | -15.4% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.02242 | -39.4% | 0.8830% | 13.1% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02204 | -39.7% | 0.8741% | 13.0% |  |
| 2015-11-24 | WFR@2004-01-02 | SUNE | -0.02338 | 37.3% | -0.8729% | -12.9% |  |
| 2020-03-24 | KBH@2004-01-02 | KBH | -0.02317 | 37.6% | -0.8719% | -12.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 2631% of the gross P&L (50% of the absolute contributions); top 10 names: 614%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.07% against -0.09%).
- Against the market: long side 0.12% a year (Sharpe 0.12), short side -0.21% (Sharpe -0.08; positive = its names lagged the market); long share -140%. Raw: long 2.46%, short -2.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -579% | 0.50% | 0.34 | 0.10 |
| mid | -108% | 0.09% | 0.04 | 0.12 |
| high | 788% | -0.68% | -0.48 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRZO@2004-01-02 | CRZO | -0.279% | 321.4% | 605 |
| LC@2014-12-11 | LC | -0.255% | 293.6% | 311 |
| SGMS@2004-01-02 | SGMS | -0.210% | 241.6% | 877 |
| ENDP@2004-01-02 | ENDP | 0.198% | -227.4% | 609 |
| SNCR@2006-06-15 | SNCR | 0.195% | -224.8% | 442 |
| WWE@2004-01-02 | WWE | -0.178% | 205.2% | 877 |
| WFR@2004-01-02 | SUNE | 0.168% | -193.8% | 223 |
| PLCE@2004-01-02 | PLCE | -0.166% | 190.8% | 877 |
| ISIS@2004-01-02 | IONS | -0.166% | 190.8% | 877 |
| CIT@2009-12-10 | CIT | 0.160% | -183.9% | 877 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-27 | SNCR@2006-06-15 | SNCR | -0.04155 | -46.0% | 1.9121% | -220.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.03517 | 47.8% | -1.6816% | 193.8% |  |
| 2017-05-25 | BCRX@2004-01-02 | BCRX | -0.04063 | 31.2% | -1.2673% | 146.1% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02226 | 46.8% | -1.0425% | 120.1% |  |
| 2020-03-19 | NTRA@2015-07-02 | NTRA | -0.02235 | 40.0% | -0.8928% | 102.9% |  |
| 2020-03-18 | AGS@2018-01-26 | AGS | -0.02053 | -41.3% | 0.8489% | -97.8% |  |
| 2017-04-28 | SNCR@2006-06-15 | SNCR | -0.04157 | 20.4% | -0.8476% | 97.7% |  |
| 2021-07-19 | NTN@2004-01-02 | BTX | -0.03721 | 21.4% | -0.7960% | 91.7% |  |
| 2020-03-24 | KBH@2004-01-02 | KBH | -0.02085 | 37.6% | -0.7844% | 90.4% |  |
| 2019-05-06 | SBGI@2004-01-02 | SBGI | -0.02247 | 34.5% | -0.7764% | 89.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.25 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **49,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
