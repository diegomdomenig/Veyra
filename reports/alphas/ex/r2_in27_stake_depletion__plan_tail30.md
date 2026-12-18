# r2_in27_stake_depletion__plan_tail30

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; numerator: 10b5-1 plan sales only; score -max(DEP - 0.3, 0), carried; W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.00 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.35 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 454% / 26% / 197% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -1.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.07 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.21 | -0.07 |
| residual Sharpe after momentum and reversal | 0.00 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.35 | -0.17 |
| rank IC x 100 | 0.13 | 0.16 |
| IC t-stat | 0.62 | 0.92 |
| P&L t-stat, gross, unsmoothed | -0.66 | -0.23 |
| Sharpe, gross, best-net half-life | -0.18 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.24 |
| best-net half-life | 60 | 2 |
| style R² | 0.36 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.18 | **0.00** | -0.25 | -0.02 | 0.18 |
| unsmoothed (h0) | -0.21 | -0.02 | -0.30 | -0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | -0.20 | -0.03 | 0.04 | -0.08 | -0.38 | 0.03 | -0.43 | 0.03 | 0.34 | 0.31 | 0.30 | 0.32 | -0.33 | 0.36 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.21 | -1.37% | 0.51% | 4.1% |
| 2 | -0.44 | -0.22 | -1.26% | 0.39% | 3.1% |
| 5 | -0.45 | -0.23 | -1.26% | 0.35% | 2.8% |
| 10 | -0.45 | -0.25 | -1.28% | 0.33% | 2.6% |
| 20 | -0.43 | -0.23 | -1.20% | 0.31% | 2.5% |
| 40 | -0.39 | -0.19 | -1.07% | 0.30% | 2.4% |
| 60 | -0.38 | -0.18 | -1.02% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.15 | 0.15 | 0.15 | 0.16 | 0.17 | 0.19 | 0.18 | 0.18 | 0.18 | 0.18 | 0.17 | 0.16 | 0.15 | 0.13 | 0.13 | 0.14 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.06 | 0.77 | 0.80 | 0.40 | 1.06 | 0.77 |
| 2013 | 0.35 | 0.03 | -0.26 | -0.21 | -0.58 | 0.03 | -0.26 |
| 2014 | -0.02 | -1.74 | -1.99 | -1.91 | -2.24 | -1.74 | -1.99 |
| 2015 | -0.28 | -1.81 | -2.01 | -1.55 | -1.81 | -1.81 | -2.01 |
| 2016 | -0.56 | 2.22 | 2.04 | 1.86 | 1.61 | 2.22 | 2.04 |
| 2017 | 0.99 | -0.46 | -0.69 | -0.16 | -0.51 | -0.46 | -0.69 |
| 2018 | 0.44 | -1.22 | -1.44 | -1.01 | -1.30 | -1.22 | -1.44 |
| 2019 | 0.68 | 0.25 | 0.05 | 0.35 | 0.09 | 0.25 | 0.05 |
| 2020 | 0.80 | -2.27 | -2.45 | -2.06 | -2.27 | -2.27 | -2.45 |
| 2021 | -1.07 | 1.76 | 1.60 | 1.66 | 1.44 | 1.76 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.18

- Top 1% of name-days: 454% of the gross P&L (26% of the absolute contributions); top 10 names: 197%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.91% against -0.48%).
- Against the market: long side 0.55% a year (Sharpe 0.24), short side -1.03% (Sharpe -0.26; positive = its names lagged the market); long share -112%. Raw: long 8.41%, short -8.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | 0.21% | 0.17 | 0.23 |
| mid | 60% | -0.29% | -0.19 | 0.32 |
| high | 83% | -0.40% | -0.23 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROKU@2017-09-28 | ROKU | -0.139% | 28.9% | 819 |
| PLUG@2004-01-02 | PLUG | -0.134% | 27.9% | 442 |
| VEEV@2013-10-16 | VEEV | -0.131% | 27.3% | 1826 |
| NKTR@2004-01-02 | NKTR | -0.124% | 25.8% | 2517 |
| GME@2004-01-02 | GME | 0.113% | -23.4% | 2285 |
| WDAY@2012-10-12 | WDAY | -0.110% | 23.0% | 2078 |
| FB@2012-05-18 | FB | -0.110% | 22.9% | 2162 |
| ALKS@2004-01-02 | ALKS | -0.109% | 22.6% | 2517 |
| CVNA@2017-04-28 | CVNA | -0.105% | 21.9% | 903 |
| NBIX@2004-01-02 | NBIX | -0.095% | 19.7% | 2405 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00850 | -86.4% | 0.7342% | -15.3% | yes |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00656 | -82.8% | 0.5430% | -11.3% | yes |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00706 | -71.8% | 0.5076% | -10.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00597 | 79.9% | -0.4769% | 9.9% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00782 | 59.0% | -0.4608% | 9.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00531 | -85.4% | 0.4534% | -9.4% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00551 | 80.4% | -0.4428% | 9.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00641 | 67.6% | -0.4332% | 9.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00620 | 69.2% | -0.4287% | 8.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00460 | 89.7% | -0.4126% | 8.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 478% of the gross P&L (29% of the absolute contributions); top 10 names: 190%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.97% against -0.61%).
- Against the market: long side 0.45% a year (Sharpe 0.19), short side -1.07% (Sharpe -0.25; positive = its names lagged the market); long share -73%. Raw: long 8.32%, short -8.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -62% | 0.38% | 0.28 | 0.23 |
| mid | 52% | -0.32% | -0.19 | 0.33 |
| high | 110% | -0.67% | -0.37 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROKU@2017-09-28 | ROKU | -0.136% | 22.3% | 819 |
| VEEV@2013-10-16 | VEEV | -0.132% | 21.8% | 1826 |
| TTD@2016-09-21 | TTD | -0.116% | 19.0% | 1070 |
| NOW@2012-06-29 | NOW | -0.116% | 19.0% | 2142 |
| NKTR@2004-01-02 | NKTR | -0.114% | 18.8% | 2517 |
| COUP@2016-10-06 | COUP | -0.111% | 18.3% | 1070 |
| NSTG@2013-06-26 | NSTG | -0.109% | 17.9% | 695 |
| GWRE@2012-01-25 | GWRE | -0.108% | 17.8% | 2245 |
| PLUG@2004-01-02 | PLUG | -0.107% | 17.5% | 442 |
| PRTA@2012-12-21 | PRTA | -0.106% | 17.4% | 1911 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00815 | -86.4% | 0.7039% | -11.6% | yes |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00719 | -82.8% | 0.5957% | -9.8% | yes |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00787 | -71.8% | 0.5657% | -9.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00699 | 79.9% | -0.5587% | 9.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00652 | -85.4% | 0.5563% | -9.1% | yes |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00917 | 59.0% | -0.5405% | 8.9% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00743 | 67.6% | -0.5021% | 8.3% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00646 | 69.2% | -0.4465% | 7.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00487 | 89.7% | -0.4371% | 7.2% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00514 | 80.4% | -0.4131% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | 0.03 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **65,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
