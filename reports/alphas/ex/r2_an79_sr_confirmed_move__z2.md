# r2_an79_sr_confirmed_move__z2

As main with the shock threshold |z[d]| >= 2.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.52 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.76 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 17% / -13% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.64 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.62 | 0.45 |
| residual Sharpe after momentum and reversal | 0.52 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.66 |
| rank IC x 100 | 0.21 | 0.24 |
| IC t-stat | 3.50 | 3.27 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.49 |
| Sharpe, gross, best-net half-life | 0.65 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.30 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.72 | **0.52** | 0.09 | 0.09 | 0.08 |
| unsmoothed (h0) | 0.62 | 0.25 | 0.16 | 0.26 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.09 | 0.08 | -0.03 | 0.01 | 0.08 | 0.18 | -0.15 | 0.16 | -0.02 | -0.10 | -0.03 | 0.03 | -0.01 | 0.16 | 0.10 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.62 | -1.73% | 3.08% | 24.4% |
| 2 | -0.35 | 0.56 | -0.85% | 1.94% | 15.4% |
| 5 | -0.17 | 0.59 | -0.37% | 1.43% | 11.4% |
| 10 | 0.02 | 0.67 | 0.04% | 1.07% | 8.5% |
| 20 | 0.18 | 0.72 | 0.33% | 0.77% | 6.1% |
| 40 | 0.19 | 0.65 | 0.35% | 0.58% | 4.6% |
| 60 | 0.14 | 0.56 | 0.24% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.22 | 0.21 | 0.22 | 0.19 | 0.19 | 0.18 | 0.16 | 0.17 | 0.15 | 0.16 | 0.15 | 0.19 | 0.18 | 0.16 | 0.12 | 0.11 | 0.11 | 0.11 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.48 | 0.83 | 0.13 | -1.59 | 1.13 | 0.64 |
| 2013 | 0.39 | 2.15 | 1.31 | 1.43 | -0.59 | 2.26 | 1.54 |
| 2014 | 0.18 | -0.45 | -0.92 | -0.31 | -1.84 | -0.40 | -0.80 |
| 2015 | -0.18 | 0.24 | -0.28 | -0.59 | -1.90 | 0.28 | -0.15 |
| 2016 | 0.60 | 0.38 | -0.17 | 1.43 | 0.11 | -0.06 | -0.54 |
| 2017 | 0.03 | 0.64 | 0.08 | 0.55 | -1.05 | 0.68 | 0.21 |
| 2018 | -0.09 | 2.22 | 1.55 | -0.67 | -2.40 | 2.04 | 1.48 |
| 2019 | 0.38 | -0.36 | -0.94 | 2.25 | 0.79 | -0.86 | -1.35 |
| 2020 | 0.00 | 0.87 | 0.41 | 0.20 | -0.56 | 1.04 | 0.61 |
| 2021 | 0.57 | 1.06 | 0.61 | 2.02 | 0.93 | 1.20 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.72

- Top 1% of name-days: -9% of the gross P&L (17% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.40% against 1.36%).
- Against the market: long side 0.95% a year (Sharpe 0.52), short side 0.41% (Sharpe 0.29; positive = its names lagged the market); long share 70%. Raw: long 8.81%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.20% | 0.26 | 0.14 |
| mid | 30% | 0.41% | 0.39 | 0.33 |
| high | 55% | 0.75% | 0.59 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.084% | 6.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.069% | -5.1% | 2323 |
| CWEI@2004-01-02 |  | -0.061% | -4.5% | 1194 |
| SOLR@2008-07-24 |  | 0.061% | 4.5% | 500 |
| FOSL@2004-01-02 | FOSL | -0.055% | -4.0% | 2053 |
| X@2004-01-02 | X | -0.048% | -3.5% | 2517 |
| GME@2004-01-02 | GME | 0.047% | 3.5% | 2238 |
| URBN@2004-01-02 | URBN | -0.047% | -3.5% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.047% | -3.4% | 749 |
| ESPR@2013-06-26 | ESPR | -0.044% | -3.2% | 1650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00579 | 74.1% | -0.4291% | -3.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00406 | -92.8% | 0.3769% | 2.8% | yes |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00467 | -55.0% | 0.2571% | 1.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00438 | -51.9% | 0.2271% | 1.7% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.00533 | 41.7% | 0.2225% | 1.6% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00422 | 51.2% | -0.2162% | -1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00244 | 87.7% | -0.2143% | -1.6% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00354 | 57.8% | -0.2046% | -1.5% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00428 | -44.4% | 0.1902% | 1.4% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00213 | -86.4% | -0.1838% | -1.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: -38% of the gross P&L (13% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.66% against 1.59%).
- Against the market: long side 0.89% a year (Sharpe 0.37), short side 0.73% (Sharpe 0.37; positive = its names lagged the market); long share 55%. Raw: long 8.75%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.29% | 0.28 | 0.14 |
| mid | 38% | 0.60% | 0.43 | 0.33 |
| high | 44% | 0.71% | 0.41 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.157% | -9.8% | 954 |
| TSLA@2010-06-29 | TSLA | 0.107% | 6.7% | 695 |
| MYOK@2015-10-29 | MYOK | -0.073% | -4.6% | 312 |
| SOLR@2008-07-24 |  | 0.070% | 4.4% | 221 |
| ENDP@2004-01-02 | ENDP | -0.069% | -4.3% | 1046 |
| EAT@2004-01-02 | EAT | 0.064% | 4.0% | 1171 |
| MTDR@2012-02-02 | MTDR | -0.061% | -3.8% | 1181 |
| SPLK@2012-04-19 | SPLK | -0.058% | -3.6% | 1005 |
| CREE@2004-01-02 | WOLF | -0.056% | -3.5% | 1095 |
| FD@2004-01-02 | M | -0.055% | -3.4% | 1236 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00574 | -92.8% | 0.5324% | 3.3% | yes |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.01656 | 26.3% | -0.4354% | -2.7% |  |
| 2016-04-29 | STX@2004-01-02 | STX | -0.02030 | -19.1% | 0.3871% | 2.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00607 | -51.5% | 0.3126% | 2.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00420 | 74.1% | -0.3112% | -2.0% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.00850 | 35.7% | -0.3035% | -1.9% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.00644 | 45.6% | -0.2938% | -1.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00467 | -62.2% | -0.2906% | -1.8% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.00671 | 41.7% | 0.2800% | 1.8% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | 0.00697 | -39.2% | -0.2733% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.22 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **94,327**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
