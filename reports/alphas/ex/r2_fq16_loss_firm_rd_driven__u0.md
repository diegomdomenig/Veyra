# r2_fq16_loss_firm_rd_driven__u0

The main score universe-wide: profitable firms get a raw 0, so investing loss firms rank above them and failing ones below (variant d).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.75 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.00 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 20% / 26% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | 0.0060 / 3.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.49% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.57 | 0.27 |
| residual Sharpe after momentum and reversal | 0.75 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.59 |
| rank IC x 100 | -0.10 | 0.14 |
| IC t-stat | -0.86 | 1.24 |
| P&L t-stat, gross, unsmoothed | 1.74 | 0.81 |
| Sharpe, gross, best-net half-life | 0.74 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **0.75** | 0.07 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.57 | 0.55 | 0.08 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.12 | -0.21 | 0.03 | 0.03 | -0.15 | 0.08 | 0.05 | 0.11 | 0.13 | -0.09 | -0.04 | 0.27 | 0.02 | 0.06 | 0.17 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.57 | 0.86% | 0.48% | 3.8% |
| 2 | 0.34 | 0.58 | 0.96% | 0.42% | 3.4% |
| 5 | 0.32 | 0.56 | 0.91% | 0.40% | 3.2% |
| 10 | 0.30 | 0.53 | 0.84% | 0.39% | 3.1% |
| 20 | 0.33 | 0.56 | 0.94% | 0.38% | 3.0% |
| 40 | 0.45 | 0.67 | 1.26% | 0.38% | 3.0% |
| 60 | 0.53 | 0.74 | 1.49% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.08 | -0.08 | -0.08 | -0.08 | -0.07 | -0.08 | -0.09 | -0.08 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.11 | -0.10 | -0.10 | -0.09 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | 0.70 | 0.46 | 0.70 | 0.42 | 0.70 | 0.46 |
| 2013 | -0.56 | -0.55 | -0.77 | -0.51 | -0.80 | -0.55 | -0.77 |
| 2014 | -0.61 | 0.98 | 0.77 | 0.60 | 0.35 | 0.98 | 0.77 |
| 2015 | -0.66 | 1.10 | 0.86 | 0.98 | 0.71 | 1.10 | 0.86 |
| 2016 | 0.49 | -0.42 | -0.68 | 0.01 | -0.27 | -0.42 | -0.68 |
| 2017 | -0.02 | -1.13 | -1.34 | -0.94 | -1.19 | -1.13 | -1.34 |
| 2018 | 0.18 | 3.10 | 2.86 | 2.26 | 1.98 | 3.10 | 2.86 |
| 2019 | -0.56 | -1.05 | -1.28 | -1.04 | -1.30 | -1.05 | -1.28 |
| 2020 | 0.00 | 1.50 | 1.27 | 0.62 | 0.33 | 1.50 | 1.27 |
| 2021 | 1.12 | 2.51 | 2.34 | 2.36 | 2.16 | 2.51 | 2.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: -68% of the gross P&L (20% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.57% against 2.12%).
- Against the market: long side 1.76% a year (Sharpe 0.44), short side 0.32% (Sharpe 0.07; positive = its names lagged the market); long share 84%. Raw: long 9.62%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.34% | 0.76 | 0.38 |
| mid | -6% | -0.12% | -0.07 | 0.35 |
| high | 42% | 0.89% | 0.66 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISIS@2004-01-02 | IONS | 0.148% | 7.0% | 2517 |
| REGN@2004-01-02 | REGN | 0.141% | 6.7% | 2517 |
| HTI@2004-11-01 | HALO | 0.141% | 6.7% | 2349 |
| SGEN@2004-01-02 | SGEN | 0.133% | 6.3% | 2476 |
| EXAS@2004-01-02 | EXAS | -0.114% | -5.4% | 2430 |
| NKTR@2004-01-02 | NKTR | 0.113% | 5.3% | 2476 |
| ACAD@2004-05-27 | ACAD | -0.104% | -4.9% | 2245 |
| AXSM@2015-11-19 | AXSM | 0.103% | 4.9% | 695 |
| ITMN@2004-01-02 |  | -0.103% | -4.9% | 630 |
| RNG@2013-09-27 | RNG | 0.098% | 4.6% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00554 | 199.7% | 1.1056% | 5.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00329 | 295.4% | -0.9720% | -4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00372 | 230.9% | 0.8593% | 4.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00761 | 97.6% | -0.7430% | -3.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00384 | 170.8% | -0.6565% | -3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00358 | 168.1% | -0.6015% | -2.8% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.01486 | 38.4% | 0.5713% | 2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00391 | 130.4% | 0.5098% | 2.4% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.01239 | 39.7% | -0.4923% | -2.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00500 | 95.9% | 0.4794% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: -103% of the gross P&L (20% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.99% against 1.59%).
- Against the market: long side 1.34% a year (Sharpe 0.35), short side 0.20% (Sharpe 0.04; positive = its names lagged the market); long share 87%. Raw: long 9.21%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.90% | 0.52 | 0.38 |
| mid | 0% | 0.00% | 0.00 | 0.35 |
| high | 43% | 0.69% | 0.51 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.131% | 8.2% | 2511 |
| SGEN@2004-01-02 | SGEN | 0.116% | 7.3% | 2476 |
| NKTR@2004-01-02 | NKTR | 0.113% | 7.1% | 2467 |
| ACAD@2004-05-27 | ACAD | -0.106% | -6.7% | 2236 |
| HTI@2004-11-01 | HALO | 0.105% | 6.6% | 2216 |
| ISIS@2004-01-02 | IONS | 0.099% | 6.2% | 2505 |
| EXAS@2004-01-02 | EXAS | -0.098% | -6.2% | 2428 |
| STRP@2013-08-01 |  | -0.098% | -6.1% | 565 |
| ITMN@2004-01-02 |  | -0.093% | -5.9% | 630 |
| VRTX@2004-01-02 | VRTX | 0.093% | 5.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00530 | 199.7% | 1.0592% | 6.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00294 | 295.4% | -0.8695% | -5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00323 | 230.9% | 0.7462% | 4.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00720 | 97.6% | -0.7025% | -4.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00360 | 170.8% | -0.6141% | -3.9% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.01388 | 38.4% | 0.5335% | 3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00317 | 168.1% | -0.5327% | -3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00401 | 130.4% | 0.5227% | 3.3% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.01135 | 39.7% | -0.4509% | -2.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00281 | 151.2% | -0.4254% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.10 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **51,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
