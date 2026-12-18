# r2_fq4_sbc_burden__style

Rank of the main score residualised each session on the ranks of book, sales and earnings to price, sales growth and 12-1 momentum (burden among firms of the same valuation, growth and trend).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.72** |
| Sharpe, gross, unsmoothed | -0.88 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.62 / -0.74 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.77 / -0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 12% / -14% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.63 |
| IC t-stat (Newey-West, 10 lags) | -1.97 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.72 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.04 |
| Sharpe, net, traded one session later | -1.06 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.70% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / -0.79% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.72 | -0.46 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.88 | -0.62 |
| residual Sharpe after momentum and reversal | -0.62 | -0.33 |
| Sharpe, gross, returns clipped at ±30% | -0.77 | -0.42 |
| rank IC x 100 | -0.17 | 0.09 |
| IC t-stat | -1.97 | 0.67 |
| P&L t-stat, gross, unsmoothed | -2.72 | -1.92 |
| Sharpe, gross, best-net half-life | -0.72 | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.04 | -0.66 |
| best-net half-life | 40 | 40 |
| style R² | 0.25 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.72 | **-0.62** | -0.10 | -0.01 | 0.07 |
| unsmoothed (h0) | -0.88 | -0.74 | -0.10 | -0.04 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.00 | -0.22 | -0.04 | -0.03 | -0.15 | -0.22 | 0.03 | -0.18 | 0.05 | 0.30 | 0.25 | 0.28 | 0.36 | -0.16 | 0.25 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | -0.88 | -2.18% | 0.48% | 3.8% |
| 2 | -1.21 | -0.86 | -1.99% | 0.33% | 2.6% |
| 5 | -1.16 | -0.83 | -1.91% | 0.29% | 2.3% |
| 10 | -1.12 | -0.80 | -1.84% | 0.28% | 2.2% |
| 20 | -1.09 | -0.78 | -1.80% | 0.27% | 2.1% |
| 40 | -1.04 | -0.72 | -1.70% | 0.26% | 2.1% |
| 60 | -1.06 | -0.75 | -1.74% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.17 | -0.16 | -0.16 | -0.16 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.15 | -0.14 | -0.14 | -0.14 | -0.13 | -0.13 | -0.13 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.30 | -0.70 | -0.35 | -0.94 | -0.30 | -0.70 |
| 2013 | -0.09 | -0.35 | -0.74 | -0.63 | -1.18 | -0.35 | -0.74 |
| 2014 | -0.59 | -2.22 | -2.60 | -2.35 | -2.89 | -2.22 | -2.60 |
| 2015 | -0.46 | -1.90 | -2.20 | -1.97 | -2.38 | -1.90 | -2.20 |
| 2016 | -0.08 | 0.66 | 0.34 | 0.64 | 0.19 | 0.66 | 0.34 |
| 2017 | -0.21 | -0.57 | -0.90 | -0.59 | -1.04 | -0.57 | -0.90 |
| 2018 | -0.09 | -0.54 | -0.87 | -0.90 | -1.36 | -0.54 | -0.87 |
| 2019 | -0.13 | -1.29 | -1.62 | -1.25 | -1.72 | -1.29 | -1.62 |
| 2020 | -0.34 | -1.28 | -1.52 | -1.55 | -1.86 | -1.28 | -1.52 |
| 2021 | 0.32 | 0.50 | 0.19 | 0.21 | -0.24 | 0.50 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.72

- Top 1% of name-days: -25% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe -0.77 (return a year -1.24% against -1.19%).
- Against the market: long side -0.40% a year (Sharpe -0.32), short side -0.79% (Sharpe -0.71; positive = its names lagged the market); long share 34%. Raw: long 7.47%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | 0.06% | 0.06 | 0.34 |
| mid | 16% | -0.19% | -0.22 | 0.33 |
| high | 89% | -1.06% | -1.25 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.083% | -7.0% | 2307 |
| STRP@2013-08-01 |  | 0.074% | -6.2% | 565 |
| BLNK@2018-02-14 | BLNK | 0.068% | -5.7% | 336 |
| TSLA@2010-06-29 | TSLA | -0.065% | 5.5% | 2478 |
| MELI@2007-08-10 | MELI | 0.054% | -4.6% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.054% | -4.6% | 2438 |
| GME@2004-01-02 | GME | 0.054% | -4.5% | 2285 |
| LNG@2004-01-02 | LNG | -0.053% | 4.4% | 2460 |
| ADPT@2014-06-25 | ADPT | -0.051% | 4.3% | 442 |
| COST@2004-01-02 | COST | -0.051% | 4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00207 | 151.2% | 0.3137% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00144 | 146.0% | 0.2096% | -1.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00160 | 112.4% | 0.1795% | -1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00131 | 134.8% | 0.1770% | -1.5% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00319 | 48.3% | 0.1543% | -1.3% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00208 | -71.8% | -0.1493% | 1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00130 | 114.4% | 0.1492% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00138 | 103.9% | 0.1438% | -1.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00170 | 84.2% | 0.1428% | -1.2% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | 0.00275 | 50.8% | 0.1397% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.88

- Top 1% of name-days: -21% of the gross P&L (13% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.91 (return a year -1.48% against -1.45%).
- Against the market: long side -0.54% a year (Sharpe -0.43), short side -0.91% (Sharpe -0.80; positive = its names lagged the market); long share 37%. Raw: long 7.34%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | -0.04% | -0.04 | 0.34 |
| mid | 21% | -0.30% | -0.35 | 0.33 |
| high | 76% | -1.11% | -1.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.083% | -5.7% | 565 |
| UBNT@2011-10-14 | UI | 0.078% | -5.4% | 2307 |
| TSLA@2010-06-29 | TSLA | -0.064% | 4.4% | 2478 |
| MELI@2007-08-10 | MELI | 0.058% | -4.0% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.057% | -3.9% | 333 |
| SGMS@2004-01-02 | SGMS | 0.054% | -3.7% | 2358 |
| ADPT@2014-06-25 | ADPT | -0.050% | 3.5% | 442 |
| LNG@2004-01-02 | LNG | -0.050% | 3.5% | 2451 |
| AMZN@2004-01-02 | AMZN | -0.050% | 3.4% | 2517 |
| HEES@2006-01-31 | HEES | 0.049% | -3.4% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00207 | 151.2% | 0.3136% | -2.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00160 | 146.0% | 0.2339% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00146 | 134.8% | 0.1967% | -1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00143 | 112.4% | 0.1603% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00136 | 114.4% | 0.1556% | -1.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00177 | 84.2% | 0.1490% | -1.0% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00205 | -71.8% | -0.1471% | 1.0% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00290 | 48.3% | 0.1399% | -1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00137 | 98.0% | -0.1341% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00144 | 92.7% | 0.1336% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.04 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **19,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
