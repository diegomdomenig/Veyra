# r2_al62_tech_peer_momentum__xind_l5_1530_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 5 sessions ending at 15:30 of t, peers outside own 2-digit SIC, residual on the company's own sum over the same window.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.68 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.57 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 15% / 44% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 8.9% |
| cost-model cost a year | 3.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.44% / -0.74% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.66 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.51 | 0.52 |
| residual Sharpe after momentum and reversal | 0.68 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.53 |
| rank IC x 100 | 0.13 | 0.13 |
| IC t-stat | 1.20 | 1.06 |
| P&L t-stat, gross, unsmoothed | 1.66 | 1.67 |
| Sharpe, gross, best-net half-life | 0.62 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.69 | **0.68** | 0.07 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.51 | 0.63 | 0.01 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.06 | -0.03 | 0.03 | -0.02 | 0.15 | 0.02 | 0.11 | -0.01 | -0.09 | -0.07 | -0.07 | -0.10 | 0.05 | 0.04 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.01 | 0.51 | -6.90% | 7.81% | 62.0% |
| 2 | -1.73 | 0.30 | -3.86% | 4.27% | 33.9% |
| 5 | -1.14 | 0.33 | -2.56% | 3.04% | 24.1% |
| 10 | -0.65 | 0.47 | -1.47% | 2.28% | 18.1% |
| 20 | -0.22 | 0.60 | -0.51% | 1.70% | 13.5% |
| 40 | 0.09 | 0.69 | 0.24% | 1.29% | 10.2% |
| 60 | 0.12 | 0.62 | 0.32% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.05 | 0.04 | 0.10 | 0.12 | 0.07 | 0.03 | 0.05 | 0.06 | 0.11 | 0.02 | 0.09 | -0.02 | -0.01 | 0.03 | 0.04 | -0.01 | 0.06 | -0.05 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.26 | -0.42 | -0.12 | -4.15 | 0.33 | -0.26 |
| 2013 | 0.13 | 1.50 | 0.81 | 1.75 | -3.03 | 1.23 | 0.64 |
| 2014 | 0.44 | 1.61 | 1.19 | 1.67 | -1.93 | 1.37 | 1.04 |
| 2015 | -0.34 | 0.62 | 0.01 | -0.46 | -4.46 | 0.67 | 0.15 |
| 2016 | 0.19 | 0.13 | -0.48 | 0.25 | -3.35 | -0.13 | -0.69 |
| 2017 | 0.48 | -0.02 | -0.72 | 0.99 | -2.76 | 0.42 | -0.18 |
| 2018 | 0.03 | 1.20 | 0.59 | 0.86 | -2.90 | 0.93 | 0.41 |
| 2019 | 0.69 | 1.35 | 0.66 | 1.88 | -1.91 | 1.26 | 0.67 |
| 2020 | -0.14 | 0.05 | -0.49 | -0.36 | -2.63 | -0.17 | -0.64 |
| 2021 | -0.14 | 0.05 | -0.59 | -0.47 | -4.13 | 0.20 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.69

- Top 1% of name-days: 19% of the gross P&L (15% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.31% against 1.78%).
- Against the market: long side 2.52% a year (Sharpe 0.88), short side -0.73% (Sharpe -0.30; positive = its names lagged the market); long share 141%. Raw: long 10.37%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.60% | 0.45 | 0.26 |
| mid | 35% | 0.62% | 0.37 | 0.30 |
| high | 31% | 0.56% | 0.43 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.235% | 13.2% | 2014 |
| PBYI@2012-10-19 | PBYI | 0.171% | 9.6% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.105% | 5.9% | 2517 |
| XONE@2013-02-07 |  | 0.093% | 5.2% | 379 |
| CGEN@2004-01-02 | CGEN | 0.093% | 5.2% | 421 |
| SAGE@2014-07-18 | SAGE | 0.088% | 4.9% | 1090 |
| AVAN@2008-04-07 | CLDX | -0.088% | -4.9% | 837 |
| INHX@2004-06-04 |  | 0.085% | 4.8% | 40 |
| SPWRA@2008-09-30 | SPWR | 0.081% | 4.6% | 2331 |
| TROX@2012-06-18 | TROX | -0.081% | -4.6% | 1040 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00827 | 295.4% | 2.4445% | 13.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00653 | 281.1% | 1.8351% | 10.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00503 | 199.7% | -1.0056% | -5.7% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.03148 | 30.8% | -0.9685% | -5.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00595 | 140.1% | 0.8332% | 4.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.01131 | 70.0% | 0.7922% | 4.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00441 | 120.1% | 0.5295% | 3.0% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00929 | -48.4% | -0.4500% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00193 | 230.9% | 0.4446% | 2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00340 | 130.4% | -0.4440% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 40% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.14% against 1.16%).
- Against the market: long side 2.18% a year (Sharpe 0.86), short side -1.02% (Sharpe -0.42; positive = its names lagged the market); long share 189%. Raw: long 10.06%, short -8.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 1.00% | 0.86 | 0.25 |
| mid | 14% | 0.17% | 0.14 | 0.30 |
| high | -1% | -0.01% | -0.01 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNTA@2004-06-22 |  | 0.099% | 8.5% | 2205 |
| IIVI@2004-01-02 | IIVI | 0.081% | 7.0% | 1868 |
| MLNX@2007-02-08 |  | 0.076% | 6.6% | 2095 |
| APA@2004-01-02 | APA | -0.074% | -6.4% | 1487 |
| JUNO@2014-12-19 |  | -0.071% | -6.1% | 530 |
| SABR@2014-04-17 | SABR | -0.070% | -6.0% | 1050 |
| DBD@2004-01-02 | DBD | 0.070% | 6.0% | 1932 |
| TROX@2012-06-18 | TROX | -0.069% | -6.0% | 880 |
| CGNX@2004-01-02 | CGNX | 0.069% | 5.9% | 2517 |
| WDC@2004-01-02 | WDC | 0.067% | 5.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00311 | 172.2% | 0.5353% | 4.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00503 | 87.3% | 0.4392% | 3.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00153 | 281.1% | 0.4304% | 3.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00335 | 120.1% | 0.4022% | 3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00124 | 295.4% | -0.3649% | -3.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00423 | 83.4% | -0.3528% | -3.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00367 | 89.7% | 0.3293% | 2.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00161 | 199.7% | -0.3212% | -2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00181 | 170.8% | 0.3096% | 2.7% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00559 | -53.9% | -0.3011% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.12 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **55,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
