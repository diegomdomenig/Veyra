# r2_in35_no_sell_into_strength__h40

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; event form: +1 from the first session all hold for H sessions, ending at the first sale known after it; 0 elsewhere; H = 40 (variant d).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.37 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.13 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1265% / 33% / 167% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0093 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / 0.56% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | -0.23 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.03 | -0.33 |
| residual Sharpe after momentum and reversal | 0.37 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | -0.20 |
| rank IC x 100 | 0.71 | 0.35 |
| IC t-stat | 1.75 | 1.03 |
| P&L t-stat, gross, unsmoothed | -0.10 | -1.22 |
| Sharpe, gross, best-net half-life | 0.11 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.33 |
| best-net half-life | 10 | 10 |
| style R² | 0.21 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.11 | **0.37** | 0.01 | -0.13 | 0.11 |
| unsmoothed (h0) | -0.03 | 0.27 | -0.00 | -0.13 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.27 | -0.25 | -0.05 | 0.10 | -0.07 | -0.20 | 0.05 | 0.35 | -0.02 | 0.05 | -0.02 | -0.12 | -0.11 | -0.09 | -0.06 | 0.21 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | -0.03 | -0.50% | 0.41% | 3.3% |
| 2 | -0.22 | 0.01 | -0.30% | 0.27% | 2.1% |
| 5 | -0.20 | 0.01 | -0.28% | 0.24% | 1.9% |
| 10 | -0.10 | 0.11 | -0.15% | 0.24% | 1.9% |
| 20 | -0.26 | -0.05 | -0.39% | 0.23% | 1.8% |
| 40 | -0.49 | -0.27 | -0.74% | 0.22% | 1.7% |
| 60 | -0.44 | -0.20 | -0.68% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.52 | 0.32 | 0.41 | 0.43 | 0.32 | 0.23 | 0.24 | 0.36 | 0.39 | 0.33 | 0.05 | 0.07 | -0.03 | 0.06 | 0.14 | 0.01 | -0.01 | -0.13 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | -1.01 | -1.32 | -0.75 | -1.13 | -1.01 | -1.32 |
| 2013 | 0.03 | 0.40 | 0.19 | -1.19 | -1.72 | 0.40 | 0.19 |
| 2014 | 2.01 | 0.38 | 0.06 | 0.16 | -0.46 | 0.38 | 0.06 |
| 2015 | 0.11 | 0.80 | 0.39 | 1.05 | 0.28 | 0.80 | 0.39 |
| 2016 | -0.06 | 0.57 | 0.31 | -0.23 | -0.62 | 0.57 | 0.31 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.35 | -0.41 | -0.63 | 0.63 | 0.28 | -0.41 | -0.63 |
| 2019 | 0.77 | -0.89 | -1.11 | -1.85 | -2.08 | -0.89 | -1.11 |
| 2020 | 1.39 | 0.03 | -0.13 | 0.02 | -0.19 | 0.03 | -0.13 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.11

- Top 1% of name-days: 1265% of the gross P&L (33% of the absolute contributions); top 10 names: 167%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.19% against 0.16%).
- Against the market: long side -0.34% a year (Sharpe -0.20), short side 0.56% (Sharpe 0.52; positive = its names lagged the market); long share -157%. Raw: long 3.30%, short -3.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | 0.18% | 0.22 | 0.07 |
| mid | -157% | -0.25% | -0.31 | 0.08 |
| high | 145% | 0.23% | 0.27 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HELE@2004-01-02 | HELE | 0.090% | 57.1% | 688 |
| TWX@2004-01-02 | TWX | 0.076% | 48.6% | 501 |
| VPHM@2004-01-02 |  | 0.071% | 45.4% | 98 |
| EGN@2004-01-02 |  | -0.068% | -43.0% | 509 |
| RRC@2004-01-02 | RRC | -0.061% | -38.6% | 634 |
| PCYC@2004-01-02 | PCYC | 0.058% | 36.9% | 313 |
| ACTG@2004-01-02 | ACTG | -0.051% | -32.5% | 410 |
| MW@2004-01-02 | TLRD | 0.051% | 32.4% | 580 |
| HOMB@2006-06-23 | HOMB | 0.049% | 31.5% | 688 |
| WYNN@2004-01-02 | WYNN | 0.047% | 29.6% | 688 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-11 | VPHM@2004-01-02 | VPHM | 0.02653 | 25.5% | 0.6764% | 43.1% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.01533 | -29.7% | -0.4557% | -29.0% |  |
| 2014-07-16 | TWX@2004-01-02 | TWX | 0.02268 | 17.1% | 0.3871% | 24.7% |  |
| 2020-07-30 | KRA@2009-12-17 | KRA | 0.01517 | -23.7% | -0.3593% | -22.9% |  |
| 2016-02-10 | KPPC@2007-05-29 | KS | 0.01176 | -30.5% | -0.3583% | -22.8% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.02030 | -17.1% | -0.3477% | -22.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00276 | 124.5% | -0.3439% | -21.9% |  |
| 2020-03-16 | CBG@2004-06-10 | CBRE | 0.01908 | -17.2% | -0.3283% | -20.9% |  |
| 2020-03-16 | GLW@2004-01-02 | GLW | 0.01994 | -16.4% | -0.3270% | -20.8% |  |
| 2020-03-16 | PXD@2004-01-02 | PXD | 0.02053 | -15.5% | -0.3183% | -20.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -3276% of the gross P&L (35% of the absolute contributions); top 10 names: 535%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.02% against -0.04%).
- Against the market: long side -0.82% a year (Sharpe -0.50), short side 0.84% (Sharpe 0.80; positive = its names lagged the market); long share -6681%. Raw: long 2.33%, short -2.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -157% | 0.07% | 0.09 | 0.05 |
| mid | 767% | -0.32% | -0.41 | 0.06 |
| high | -510% | 0.21% | 0.26 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EGN@2004-01-02 |  | -0.074% | 178.0% | 348 |
| RRC@2004-01-02 | RRC | -0.072% | 172.7% | 433 |
| CACC@2004-01-02 | CACC | 0.069% | -166.5% | 450 |
| PCYC@2004-01-02 | PCYC | 0.060% | -145.1% | 176 |
| KPPC@2007-05-29 |  | -0.057% | 136.9% | 348 |
| CDT@2004-01-02 | BDC | -0.054% | 130.8% | 487 |
| ACTG@2004-01-02 | ACTG | -0.052% | 124.3% | 269 |
| NFX@2004-01-02 |  | 0.050% | -119.6% | 399 |
| PLCM@2004-01-02 | PLCM | -0.047% | 113.6% | 340 |
| FANG@2012-10-12 | FANG | -0.046% | 110.2% | 450 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-25 | PCYC@2004-01-02 | PCYC | 0.02295 | 16.9% | 0.3870% | -93.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00297 | 124.5% | -0.3698% | 89.3% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.01235 | -29.7% | -0.3670% | 88.6% |  |
| 2016-02-10 | KPPC@2007-05-29 | KS | 0.01204 | -30.5% | -0.3667% | 88.6% |  |
| 2020-03-16 | WLP@2004-01-02 | ANTM | 0.02030 | -17.1% | -0.3477% | 84.0% |  |
| 2020-03-18 | ALGT@2006-12-08 | ALGT | 0.01207 | -28.3% | -0.3418% | 82.5% |  |
| 2020-03-16 | CBG@2004-06-10 | CBRE | 0.01908 | -17.2% | -0.3283% | 79.3% |  |
| 2020-03-16 | GLW@2004-01-02 | GLW | 0.01994 | -16.4% | -0.3270% | 79.0% |  |
| 2020-03-16 | PXD@2004-01-02 | PXD | 0.02053 | -15.5% | -0.3183% | 76.9% |  |
| 2012-07-25 | LL@2007-11-09 | LL | 0.01098 | 26.8% | 0.2943% | -71.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.91 | 0.93 |

## Trials

Trials in this window, every evaluation counted: **73,831**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
