# r2_fq53_multiple_residual_quality__plag21_xevs

Doubt test at equal multiple: rank of __plag21 less its fit on the rank of the plain multiple at the same lagged price.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 333% / 12% / -117% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.65 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.04 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.04 |
| residual Sharpe after momentum and reversal | 0.40 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.01 |
| rank IC x 100 | -0.18 | -0.39 |
| IC t-stat | -1.65 | -2.72 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.14 |
| Sharpe, gross, best-net half-life | 0.08 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.08 | **0.40** | -0.28 | -0.02 | 0.33 |
| unsmoothed (h0) | 0.03 | 0.38 | -0.28 | -0.04 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.27 | -0.05 | 0.08 | -0.02 | -0.57 | 0.04 | -0.43 | -0.02 | 0.29 | 0.29 | 0.39 | 0.33 | -0.22 | 0.47 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.03 | -0.77% | 0.59% | 4.6% |
| 2 | -0.27 | 0.02 | -0.58% | 0.37% | 3.0% |
| 5 | -0.24 | 0.02 | -0.53% | 0.32% | 2.6% |
| 10 | -0.22 | 0.04 | -0.47% | 0.30% | 2.4% |
| 20 | -0.20 | 0.04 | -0.43% | 0.28% | 2.2% |
| 40 | -0.18 | 0.06 | -0.39% | 0.27% | 2.1% |
| 60 | -0.16 | 0.08 | -0.34% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.19 | -0.19 | -0.20 | -0.21 | -0.21 | -0.22 | -0.22 | -0.22 | -0.21 | -0.22 | -0.22 | -0.23 | -0.23 | -0.24 | -0.24 | -0.23 | -0.23 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | -0.70 | -1.01 | -0.46 | -0.95 | -0.70 | -1.01 |
| 2013 | 0.28 | 1.12 | 0.76 | 1.20 | 0.62 | 1.12 | 0.76 |
| 2014 | 0.73 | 2.90 | 2.57 | 2.66 | 2.12 | 2.90 | 2.57 |
| 2015 | -0.10 | 0.74 | 0.38 | 0.65 | 0.07 | 0.74 | 0.38 |
| 2016 | 0.22 | 1.41 | 1.08 | 1.09 | 0.56 | 1.41 | 1.08 |
| 2017 | -0.30 | -0.89 | -1.18 | -0.67 | -1.13 | -0.89 | -1.18 |
| 2018 | -0.55 | -1.05 | -1.29 | -1.07 | -1.45 | -1.05 | -1.29 |
| 2019 | -0.77 | -0.58 | -0.79 | -0.64 | -0.96 | -0.58 | -0.79 |
| 2020 | -1.03 | -1.66 | -1.84 | -1.66 | -1.98 | -1.66 | -1.84 |
| 2021 | 0.07 | 1.47 | 1.31 | 1.10 | 0.85 | 1.47 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.08

- Top 1% of name-days: 333% of the gross P&L (12% of the absolute contributions); top 10 names: -117%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.17%).
- Against the market: long side 0.40% a year (Sharpe 0.32), short side -0.22% (Sharpe -0.12; positive = its names lagged the market); long share 223%. Raw: long 8.26%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 0.14% | 0.16 | 0.31 |
| mid | 55% | 0.09% | 0.08 | 0.34 |
| high | -37% | -0.06% | -0.06 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.077% | -45.4% | 565 |
| GME@2004-01-02 | GME | 0.057% | 33.4% | 2285 |
| RGEN@2004-01-02 | RGEN | -0.047% | -27.5% | 1911 |
| EPAM@2012-02-08 | EPAM | -0.046% | -27.2% | 2098 |
| DXCM@2005-04-14 | DXCM | -0.044% | -26.1% | 2480 |
| CLVS@2011-11-16 | CLVS | 0.043% | 25.4% | 993 |
| MPWR@2004-11-19 | MPWR | -0.043% | -25.2% | 2468 |
| MED@2004-01-02 | MED | 0.042% | 24.8% | 2465 |
| TYL@2004-01-02 | TYL | -0.042% | -24.8% | 2480 |
| MELI@2007-08-10 | MELI | -0.041% | -24.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00178 | 172.2% | -0.3064% | -18.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00189 | 151.2% | -0.2856% | -16.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00128 | 170.8% | 0.2191% | 12.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00127 | 168.1% | 0.2142% | 12.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1825% | 10.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00152 | 120.1% | -0.1823% | -10.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00132 | 134.8% | 0.1781% | 10.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00169 | 87.0% | -0.1472% | -8.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00191 | 76.3% | -0.1461% | -8.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00164 | 86.9% | -0.1429% | -8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.03

- Top 1% of name-days: 142% of the gross P&L (12% of the absolute contributions); top 10 names: -188%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against 0.06%).
- Against the market: long side 0.41% a year (Sharpe 0.32), short side -0.34% (Sharpe -0.19; positive = its names lagged the market); long share 565%. Raw: long 8.27%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.02% | 0.02 | 0.31 |
| mid | 272% | 0.18% | 0.15 | 0.34 |
| high | -201% | -0.13% | -0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.070% | -108.7% | 565 |
| RGEN@2004-01-02 | RGEN | -0.046% | -70.7% | 1911 |
| EPAM@2012-02-08 | EPAM | -0.045% | -69.0% | 2098 |
| CWEI@2004-01-02 |  | -0.042% | -65.5% | 1296 |
| CLVS@2011-11-16 | CLVS | 0.042% | 64.5% | 993 |
| KBH@2004-01-02 | KBH | 0.042% | 64.5% | 2517 |
| MPWR@2004-11-19 | MPWR | -0.041% | -63.5% | 2468 |
| ZGNX@2010-11-23 | ZGNX | -0.041% | -63.5% | 1321 |
| TLRY@2018-07-19 | TLRY | 0.041% | 62.9% | 588 |
| SZI@2004-05-12 | XPO | 0.039% | 61.1% | 2370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00180 | 172.2% | -0.3106% | -48.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00167 | 151.2% | -0.2518% | -39.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00127 | 170.8% | 0.2163% | 33.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00119 | 168.1% | 0.2004% | 31.1% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00199 | 87.0% | -0.1730% | -26.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00143 | 120.1% | -0.1713% | -26.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1509% | 23.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00100 | 146.0% | 0.1464% | 22.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00189 | 76.3% | -0.1445% | -22.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00156 | 86.9% | -0.1357% | -21.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.18 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **67,811**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
