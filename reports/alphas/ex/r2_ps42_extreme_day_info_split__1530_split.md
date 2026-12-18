# r2_ps42_extreme_day_info_split__1530_split

__1530 with day t (age 0) followed whatever its info, the split from age 1 on (NW2: big moves with or without news continue about a day).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.68 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.66 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 42% / 4% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.75 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.75 |
| residual Sharpe after momentum and reversal | 0.68 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.74 |
| rank IC x 100 | 0.12 | 0.11 |
| IC t-stat | 1.91 | 1.60 |
| P&L t-stat, gross, unsmoothed | 1.79 | 2.39 |
| Sharpe, gross, best-net half-life | 0.36 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.63 | **0.68** | 0.09 | -0.12 | 0.02 |
| unsmoothed (h0) | 0.60 | 0.58 | 0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | 0.06 | 0.01 | -0.03 | 0.03 | 0.51 | 0.10 | 0.18 | 0.18 | -0.19 | -0.17 | -0.10 | -0.11 | 0.11 | 0.30 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | 0.60 | -9.97% | 13.67% | 108.5% |
| 2 | -0.88 | 0.63 | -3.57% | 5.88% | 46.6% |
| 5 | -0.84 | 0.35 | -2.41% | 3.17% | 25.2% |
| 10 | -0.72 | 0.26 | -1.55% | 1.87% | 14.9% |
| 20 | -0.48 | 0.27 | -0.89% | 1.15% | 9.1% |
| 40 | -0.24 | 0.33 | -0.43% | 0.78% | 6.2% |
| 60 | -0.14 | 0.36 | -0.26% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.08 | 0.02 | 0.02 | 0.03 | 0.08 | 0.08 | 0.14 | 0.03 | 0.04 | 0.10 | 0.02 | 0.02 | 0.02 | 0.09 | 0.09 | -0.03 | 0.00 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.32 | -2.22 | 1.03 | -1.62 | 0.15 | -0.45 |
| 2013 | 0.24 | 3.08 | 0.74 | 3.06 | -0.21 | 0.58 | -0.10 |
| 2014 | -0.12 | 1.63 | -0.60 | 0.35 | -2.67 | 0.18 | -0.45 |
| 2015 | 0.05 | 0.19 | -1.54 | 0.98 | -1.28 | 1.05 | 0.50 |
| 2016 | 0.15 | -0.27 | -1.68 | -0.13 | -2.27 | -0.98 | -1.56 |
| 2017 | 0.10 | 0.30 | -1.34 | 0.28 | -1.60 | 1.47 | 1.01 |
| 2018 | -0.15 | -1.32 | -3.34 | -1.87 | -4.45 | 0.56 | 0.06 |
| 2019 | 0.06 | 1.37 | -0.31 | 0.48 | -2.05 | -0.07 | -0.54 |
| 2020 | 0.49 | 1.91 | 0.98 | 1.67 | 0.23 | -0.00 | -0.43 |
| 2021 | 0.24 | 0.03 | -1.05 | 0.47 | -1.05 | 0.62 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.63

- Top 1% of name-days: 49% of the gross P&L (42% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 2.57% against 2.55%).
- Against the market: long side -0.27% a year (Sharpe -0.08), short side 2.81% (Sharpe 0.84; positive = its names lagged the market); long share -11%. Raw: long 7.52%, short -4.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.92% | 0.37 | 0.32 |
| mid | 18% | 0.46% | 0.18 | 0.34 |
| high | 46% | 1.18% | 0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.231% | 9.0% | 718 |
| WVE@2015-11-11 | WVE | 0.209% | 8.2% | 523 |
| PRVB@2018-07-24 | PRVB | -0.139% | -5.4% | 249 |
| GME@2004-01-02 | GME | -0.131% | -5.1% | 2186 |
| HRTX@2014-01-23 | HRTX | -0.130% | -5.1% | 1535 |
| DCOM@2004-01-02 | DCOM | -0.128% | -5.0% | 2133 |
| AUPH@2014-09-02 | AUPH | -0.125% | -4.9% | 517 |
| LE@2014-04-07 | LE | 0.109% | 4.3% | 1516 |
| HTI@2004-11-01 | HALO | 0.107% | 4.2% | 2315 |
| ICPT@2012-10-11 | ICPT | 0.105% | 4.1% | 1964 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.04714 | -28.7% | -1.3550% | -5.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.01169 | 85.8% | 1.0033% | 3.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00986 | 92.7% | -0.9138% | -3.6% |  |
| 2020-06-29 | AXSM@2015-11-19 | AXSM | 0.08005 | -11.0% | -0.8799% | -3.5% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | 0.02213 | -39.7% | -0.8780% | -3.4% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01310 | 65.4% | -0.8568% | -3.4% |  |
| 2020-06-03 | NTLA@2016-05-06 | NTLA | 0.08358 | 10.2% | 0.8540% | 3.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00772 | 108.0% | -0.8340% | -3.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.01136 | -72.0% | 0.8176% | 3.2% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.02063 | -38.4% | -0.7918% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 33% of the gross P&L (17% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 3.82% against 3.94%).
- Against the market: long side -1.18% a year (Sharpe -0.22), short side 5.12% (Sharpe 1.03; positive = its names lagged the market); long share -30%. Raw: long 6.14%, short -2.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.95% | 0.24 | 0.33 |
| mid | 16% | 0.61% | 0.16 | 0.34 |
| high | 60% | 2.37% | 0.70 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.270% | 6.8% | 59 |
| PRVB@2018-07-24 | PRVB | -0.256% | -6.5% | 26 |
| ESPR@2013-06-26 | ESPR | -0.241% | -6.1% | 173 |
| AUPH@2014-09-02 | AUPH | -0.235% | -6.0% | 63 |
| NVAX@2004-01-02 | NVAX | 0.227% | 5.7% | 93 |
| TGTX@2013-05-30 | TGTX | 0.192% | 4.9% | 115 |
| EDIT@2016-02-03 | EDIT | 0.179% | 4.5% | 96 |
| ACOR@2006-02-10 | ACOR | 0.176% | 4.5% | 169 |
| LBIO@2015-02-26 | IOVA | -0.173% | -4.4% | 69 |
| ASPS@2009-08-10 | ASPS | 0.172% | 4.4% | 201 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.02623 | 134.8% | 3.5365% | 9.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02785 | 92.7% | -2.5816% | -6.6% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.05949 | -38.4% | -2.2840% | -5.8% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.07608 | -28.7% | -2.1870% | -5.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.02279 | 85.8% | 1.9557% | 5.0% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.11620 | 14.8% | -1.7220% | -4.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.02065 | 74.1% | -1.5312% | -3.9% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.04605 | 33.2% | 1.5291% | 3.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01506 | 99.8% | -1.5026% | -3.8% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | -0.06329 | 22.0% | -1.3929% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.11 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **36,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
