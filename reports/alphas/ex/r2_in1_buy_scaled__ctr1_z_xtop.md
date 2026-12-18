# r2_in1_buy_scaled__ctr1_z_xtop

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; without CEO, CFO, COO, president and chair purchases; signed size ln((1 + bps) / (1 + centre)), centre 1 bp, decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.93 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.87 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 26% / 46% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0025 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.71 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.71 |
| residual Sharpe after momentum and reversal | 0.93 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.64 |
| rank IC x 100 | 0.52 | 0.04 |
| IC t-stat | 3.38 | 0.35 |
| P&L t-stat, gross, unsmoothed | 2.47 | 2.16 |
| Sharpe, gross, best-net half-life | 0.89 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.90 | **0.93** | 0.08 | -0.05 | 0.05 |
| unsmoothed (h0) | 0.81 | 0.85 | 0.07 | -0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.04 | 0.19 | -0.02 | -0.04 | 0.08 | 0.23 | 0.05 | 0.17 | 0.01 | -0.19 | -0.20 | -0.26 | -0.22 | 0.16 | 0.15 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.81 | 0.17% | 1.28% | 10.2% |
| 2 | 0.16 | 0.73 | 0.34% | 0.93% | 7.4% |
| 5 | 0.26 | 0.76 | 0.52% | 0.77% | 6.1% |
| 10 | 0.38 | 0.83 | 0.75% | 0.63% | 5.0% |
| 20 | 0.51 | 0.90 | 0.97% | 0.49% | 3.9% |
| 40 | 0.55 | 0.89 | 1.01% | 0.39% | 3.1% |
| 60 | 0.56 | 0.89 | 1.03% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.52 | 0.50 | 0.51 | 0.51 | 0.48 | 0.46 | 0.47 | 0.46 | 0.49 | 0.48 | 0.49 | 0.52 | 0.49 | 0.52 | 0.52 | 0.51 | 0.51 | 0.52 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 1.17 | 0.84 | 1.16 | 0.54 | 0.97 | 0.72 |
| 2013 | 0.33 | -1.91 | -2.45 | -1.65 | -2.65 | -1.52 | -1.94 |
| 2014 | 1.18 | 0.36 | -0.14 | 0.19 | -0.76 | 0.62 | 0.15 |
| 2015 | 0.71 | 2.21 | 1.82 | 2.02 | 1.26 | 1.78 | 1.43 |
| 2016 | -0.18 | 0.55 | 0.15 | -0.31 | -0.99 | 0.96 | 0.60 |
| 2017 | 0.41 | 1.50 | 1.08 | 1.80 | 1.00 | 1.17 | 0.81 |
| 2018 | 0.05 | 0.95 | 0.49 | 0.86 | 0.04 | 0.60 | 0.24 |
| 2019 | 0.39 | 2.18 | 1.81 | 2.53 | 1.80 | 2.41 | 2.12 |
| 2020 | 0.26 | 2.16 | 1.85 | 2.03 | 1.46 | 1.84 | 1.57 |
| 2021 | 1.43 | -1.51 | -1.91 | -1.24 | -1.93 | -1.14 | -1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.90

- Top 1% of name-days: 130% of the gross P&L (26% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.53% against 1.71%).
- Against the market: long side 1.26% a year (Sharpe 0.68), short side 0.46% (Sharpe 0.22; positive = its names lagged the market); long share 73%. Raw: long 9.13%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.29% | 0.96 | 0.30 |
| mid | 18% | 0.30% | 0.21 | 0.29 |
| high | 7% | 0.12% | 0.11 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.139% | 8.1% | 2328 |
| MDCO@2004-01-02 |  | 0.123% | 7.2% | 2034 |
| AXK@2004-01-02 | AXDX | 0.098% | 5.7% | 1302 |
| BLNK@2018-02-14 | BLNK | 0.093% | 5.4% | 336 |
| TDG@2006-03-15 | TDG | 0.092% | 5.4% | 2517 |
| TROX@2012-06-18 | TROX | 0.090% | 5.3% | 1658 |
| FAST@2004-01-02 | FAST | -0.088% | -5.2% | 2517 |
| CWH@2016-10-07 | CWH | 0.085% | 5.0% | 1070 |
| UPWK@2018-10-03 | UPWK | 0.082% | 4.8% | 568 |
| ARVN@2018-09-27 | ARVN | 0.080% | 4.7% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00850 | 199.7% | 1.6982% | 9.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00723 | -81.2% | -0.5872% | -3.4% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00230 | 193.5% | 0.4449% | 2.6% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00607 | 62.1% | -0.3773% | -2.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00367 | 95.1% | 0.3491% | 2.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00706 | 47.8% | -0.3378% | -2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00382 | 87.7% | 0.3355% | 2.0% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00643 | -49.6% | -0.3190% | -1.9% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00633 | -49.8% | -0.3151% | -1.8% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00668 | 45.9% | 0.3064% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 114% of the gross P&L (32% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.59% against 1.70%).
- Against the market: long side 1.21% a year (Sharpe 0.56), short side 0.49% (Sharpe 0.22; positive = its names lagged the market); long share 71%. Raw: long 9.09%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.37% | 0.92 | 0.30 |
| mid | 10% | 0.16% | 0.10 | 0.29 |
| high | 10% | 0.16% | 0.13 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.144% | 8.5% | 1302 |
| AVII@2004-01-02 | SRPT | 0.139% | 8.2% | 2328 |
| KOD@2018-10-04 | KOD | 0.111% | 6.6% | 504 |
| REXX@2007-07-25 | REXX | -0.107% | -6.3% | 839 |
| MDCO@2004-01-02 |  | 0.098% | 5.8% | 2034 |
| AAOI@2013-09-26 | AAOI | 0.095% | 5.6% | 1553 |
| LTD@2004-01-02 |  | -0.092% | -5.4% | 2433 |
| ARVN@2018-09-27 | ARVN | 0.091% | 5.4% | 525 |
| FAST@2004-01-02 | FAST | -0.082% | -4.8% | 2517 |
| MDCA@2004-01-02 | MDCA | 0.081% | 4.8% | 692 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00884 | 199.7% | 1.7657% | 10.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01081 | -62.3% | -0.6734% | -4.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00748 | 67.6% | 0.5054% | 3.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00472 | 95.1% | 0.4486% | 2.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00519 | -81.2% | -0.4215% | -2.5% | yes |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00903 | -44.1% | -0.3981% | -2.4% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | -0.01112 | 35.4% | -0.3933% | -2.3% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.02056 | 18.1% | 0.3727% | 2.2% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00752 | 46.6% | 0.3502% | 2.1% |  |
| 2021-11-04 | RCII@2004-01-02 | RCII | -0.01835 | -18.4% | 0.3376% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.29 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **14,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
