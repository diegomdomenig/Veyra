# r2_fc33_accruals_at_filing__small

The main in the smaller half by market cap (previous session); other names neutral.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.62 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.71 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 19% / -34% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.11 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 1.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.46 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.12 |
| residual Sharpe after momentum and reversal | 0.62 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.59 |
| rank IC x 100 | 0.15 | 0.17 |
| IC t-stat | 3.11 | 3.63 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.37 |
| Sharpe, gross, best-net half-life | 0.45 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.57 | **0.62** | -0.03 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.49 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.08 | -0.04 | 0.01 | -0.01 | 0.01 | -0.07 | 0.08 | -0.09 | -0.02 | 0.05 | 0.04 | -0.01 | 0.04 | -0.07 | 0.03 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.48 | -2.04% | 3.91% | 31.0% |
| 2 | -0.34 | 0.30 | -1.31% | 2.23% | 17.7% |
| 5 | -0.04 | 0.53 | -0.10% | 1.33% | 10.5% |
| 10 | 0.10 | 0.57 | 0.23% | 0.88% | 6.9% |
| 20 | -0.01 | 0.35 | -0.03% | 0.65% | 5.2% |
| 40 | 0.11 | 0.42 | 0.29% | 0.56% | 4.4% |
| 60 | 0.16 | 0.45 | 0.43% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.15 | 0.12 | 0.11 | 0.06 | 0.09 | 0.06 | 0.11 | 0.12 | 0.08 | 0.07 | 0.08 | 0.10 | 0.10 | 0.10 | 0.11 | 0.13 | 0.15 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.29 | 0.02 | -1.86 | -2.49 | -0.35 | -0.53 |
| 2013 | 0.20 | 1.27 | 0.66 | 1.22 | 0.00 | 2.43 | 2.04 |
| 2014 | 0.24 | -0.58 | -1.19 | 0.56 | -0.54 | -0.96 | -1.32 |
| 2015 | 0.06 | 1.17 | 0.55 | -0.40 | -1.48 | -0.27 | -0.63 |
| 2016 | 0.36 | 1.78 | 1.23 | 0.74 | -0.22 | 2.29 | 1.92 |
| 2017 | 0.15 | 0.58 | 0.04 | 0.40 | -0.65 | 1.30 | 0.97 |
| 2018 | 0.15 | 2.14 | 1.58 | 0.86 | -0.17 | 1.42 | 1.09 |
| 2019 | 0.27 | 1.46 | 0.83 | 1.63 | 0.62 | 2.22 | 1.84 |
| 2020 | -0.01 | -1.69 | -2.14 | 0.09 | -0.70 | -1.67 | -1.96 |
| 2021 | 0.15 | 0.82 | 0.36 | 1.09 | 0.24 | 0.91 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.57

- Top 1% of name-days: -2% of the gross P&L (19% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.61% against 1.35%).
- Against the market: long side 0.87% a year (Sharpe 0.29), short side 0.48% (Sharpe 0.17; positive = its names lagged the market); long share 64%. Raw: long 8.53%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.82% | 0.43 | 0.58 |
| mid | 37% | 0.50% | 0.30 | 0.35 |
| high | 2% | 0.03% | 0.03 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | -0.546% | -40.5% | 41 |
| SUSQ@2004-01-02 |  | -0.245% | -18.2% | 782 |
| FSLR@2006-11-17 | FSLR | 0.184% | 13.6% | 2397 |
| BKS@2004-01-02 | BKS | 0.134% | 9.9% | 1482 |
| UVV@2004-01-02 | UVV | 0.130% | 9.6% | 2416 |
| APEI@2007-11-09 | APEI | -0.125% | -9.3% | 1285 |
| ANDE@2004-01-02 | ANDE | 0.109% | 8.1% | 2413 |
| ONB@2004-01-02 | ONB | 0.105% | 7.8% | 2435 |
| BECN@2004-09-23 | BECN | -0.102% | -7.6% | 2375 |
| GME@2004-01-02 | GME | -0.096% | -7.1% | 1076 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-07 | FSLR@2006-11-17 | FSLR | 0.13447 | 8.5% | 1.1429% | 8.5% |  |
| 2012-05-25 | EDMC@2009-10-02 | EDMC | 0.11858 | 9.4% | 1.1112% | 8.2% |  |
| 2012-06-11 | EDMC@2009-10-02 | EDMC | 0.09828 | -10.4% | -1.0180% | -7.5% |  |
| 2012-06-01 | EDMC@2009-10-02 | EDMC | 0.10158 | -9.7% | -0.9872% | -7.3% |  |
| 2012-04-26 | SUSQ@2004-01-02 | SUSQ | -0.18475 | 5.0% | -0.9176% | -6.8% |  |
| 2012-05-22 | EDMC@2009-10-02 | EDMC | 0.11187 | -8.2% | -0.9142% | -6.8% |  |
| 2012-05-17 | EDMC@2009-10-02 | EDMC | 0.11346 | -7.2% | -0.8188% | -6.1% |  |
| 2012-06-22 | EDMC@2009-10-02 | EDMC | 0.09431 | 8.0% | 0.7502% | 5.6% |  |
| 2012-07-09 | EDMC@2009-10-02 | EDMC | 0.09273 | -8.1% | -0.7496% | -5.6% |  |
| 2012-05-25 | CECO@2004-01-02 | CECO | -0.06521 | 11.4% | -0.7441% | -5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -5% of the gross P&L (24% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 2.01% against 2.09%).
- Against the market: long side 1.01% a year (Sharpe 0.23), short side 1.10% (Sharpe 0.24; positive = its names lagged the market); long share 48%. Raw: long 7.87%, short -5.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 2.22% | 0.64 | 0.54 |
| mid | -10% | -0.21% | -0.07 | 0.32 |
| high | 4% | 0.08% | 0.05 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCHN@2004-01-02 | SCHN | -0.315% | -15.0% | 465 |
| EDMC@2009-10-02 | EDMC | -0.306% | -14.6% | 20 |
| SHLM@2004-01-02 | SHLM | -0.282% | -13.5% | 376 |
| ZUMZ@2005-05-06 | ZUMZ | -0.273% | -13.0% | 650 |
| BKE@2004-01-02 | BKE | 0.244% | 11.6% | 674 |
| METH@2004-01-09 | MEI | 0.239% | 11.4% | 659 |
| FRAN@2011-07-22 | FRAN | -0.236% | -11.3% | 420 |
| MIK@2014-06-27 | MIK | 0.232% | 11.1% | 184 |
| ATU@2004-01-02 | EPAC | 0.229% | 10.9% | 639 |
| DOMO@2018-06-29 | DOMO | 0.225% | 10.8% | 93 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-17 | LE@2014-04-07 | LE | 0.07897 | 18.8% | 1.4879% | 7.1% |  |
| 2012-05-25 | EDMC@2009-10-02 | EDMC | 0.14780 | 9.4% | 1.3851% | 6.6% |  |
| 2012-08-07 | FSLR@2006-11-17 | FSLR | 0.13447 | 8.5% | 1.1429% | 5.5% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.05526 | -20.7% | 1.1421% | 5.5% |  |
| 2016-01-25 | TCS@2013-11-01 | TCS | -0.11894 | -9.4% | 1.1143% | 5.3% |  |
| 2020-04-17 | GCO@2004-01-02 | GCO | -0.05391 | 20.2% | -1.0902% | -5.2% |  |
| 2012-03-13 | BXS@2004-01-02 | BXS | 0.14071 | 7.4% | 1.0427% | 5.0% |  |
| 2012-05-11 | EDMC@2009-10-02 | EDMC | 0.12873 | -8.0% | -1.0352% | -5.0% |  |
| 2013-06-12 | TTWO@2004-01-02 | TTWO | -0.11318 | -8.6% | 0.9695% | 4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00636 | 151.2% | 0.9620% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.01 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **80,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
