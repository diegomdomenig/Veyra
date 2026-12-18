# r2_fq49_owner_earnings_yield__xsbc

Rank of the main score less its fit on the rank of the yield without the stock-pay charge (__nosbc): what the charge adds.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.63** |
| Sharpe, gross, unsmoothed | -0.64 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.60 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.64 / -0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 12% / -3% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.00 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -1.86% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -1.18% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.63 | -0.36 |
| best-gross half-life | 10 | 40 |
| Sharpe, gross, unsmoothed | -0.64 | -0.41 |
| residual Sharpe after momentum and reversal | -0.60 | -0.27 |
| Sharpe, gross, returns clipped at ±30% | -0.64 | -0.27 |
| rank IC x 100 | -0.01 | 0.43 |
| IC t-stat | -0.12 | 2.40 |
| P&L t-stat, gross, unsmoothed | -2.00 | -1.23 |
| Sharpe, gross, best-net half-life | -0.65 | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.51 |
| best-net half-life | 20 | 60 |
| style R² | 0.36 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.63 | **-0.60** | -0.06 | 0.01 | 0.02 |
| unsmoothed (h0) | -0.64 | -0.58 | -0.06 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.09 | -0.17 | -0.01 | -0.09 | -0.13 | -0.06 | -0.03 | -0.18 | 0.08 | 0.34 | 0.28 | 0.36 | 0.38 | -0.26 | 0.36 | -1.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | -0.64 | -2.91% | 1.35% | 10.7% |
| 2 | -1.02 | -0.64 | -2.09% | 0.52% | 4.2% |
| 5 | -0.94 | -0.64 | -1.94% | 0.37% | 3.0% |
| 10 | -0.91 | -0.63 | -1.87% | 0.31% | 2.5% |
| 20 | -0.91 | -0.65 | -1.86% | 0.28% | 2.3% |
| 40 | -0.91 | -0.65 | -1.85% | 0.27% | 2.1% |
| 60 | -0.92 | -0.67 | -1.87% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | -0.02 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 | -0.03 | -0.01 | -0.00 | 0.00 | -0.00 | -0.00 | -0.00 | -0.01 | -0.01 | -0.01 | -0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 0.99 | 0.63 | 1.03 | -0.03 | 1.02 | 0.67 |
| 2013 | 0.40 | -0.13 | -0.51 | -0.04 | -1.14 | -0.17 | -0.54 |
| 2014 | -0.33 | -2.07 | -2.44 | -1.87 | -2.88 | -2.12 | -2.47 |
| 2015 | -0.25 | -1.49 | -1.80 | -1.22 | -2.03 | -1.70 | -1.99 |
| 2016 | 0.30 | 1.02 | 0.76 | 1.18 | 0.47 | 1.04 | 0.80 |
| 2017 | -0.35 | -1.02 | -1.33 | -1.14 | -2.03 | -1.04 | -1.33 |
| 2018 | -0.47 | -2.21 | -2.53 | -2.19 | -3.10 | -2.22 | -2.52 |
| 2019 | 0.22 | -0.05 | -0.38 | -0.18 | -1.13 | -0.13 | -0.45 |
| 2020 | -0.50 | -1.53 | -1.71 | -1.64 | -2.17 | -1.46 | -1.64 |
| 2021 | 0.39 | 0.11 | -0.13 | -0.14 | -0.88 | 0.15 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.63

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -1.30% against -1.30%).
- Against the market: long side -0.17% a year (Sharpe -0.13), short side -1.15% (Sharpe -0.72; positive = its names lagged the market); long share 13%. Raw: long 7.71%, short -9.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.32% | -0.35 | 0.32 |
| mid | 27% | -0.35% | -0.36 | 0.34 |
| high | 49% | -0.63% | -0.65 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.087% | -6.7% | 2307 |
| BLNK@2018-02-14 | BLNK | 0.066% | -5.1% | 336 |
| TSLA@2010-06-29 | TSLA | -0.061% | 4.6% | 2478 |
| GME@2004-01-02 | GME | 0.058% | -4.4% | 2285 |
| FTNT@2009-11-18 | FTNT | -0.058% | 4.4% | 2456 |
| AMZN@2004-01-02 | AMZN | -0.057% | 4.3% | 2517 |
| MELI@2007-08-10 | MELI | 0.054% | -4.2% | 2517 |
| TASR@2004-01-02 | AXON | -0.052% | 4.0% | 2266 |
| PANW@2012-07-20 | PANW | -0.050% | 3.8% | 2081 |
| SGMS@2004-01-02 | SGMS | 0.049% | -3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00268 | 68.6% | 0.1838% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00124 | 134.8% | 0.1666% | -1.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00314 | 48.3% | 0.1516% | -1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00135 | 103.9% | 0.1406% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00087 | 151.2% | 0.1316% | -1.0% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00246 | 51.7% | 0.1271% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00087 | 146.0% | 0.1264% | -1.0% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00185 | -67.2% | -0.1240% | 1.0% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | 0.00220 | 50.7% | 0.1116% | -0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00119 | 92.7% | 0.1103% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.64

- Top 1% of name-days: 7% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.65 (return a year -1.31% against -1.31%).
- Against the market: long side -0.22% a year (Sharpe -0.18), short side -1.09% (Sharpe -0.70; positive = its names lagged the market); long share 17%. Raw: long 7.66%, short -8.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.21% | -0.23 | 0.32 |
| mid | 30% | -0.39% | -0.40 | 0.34 |
| high | 54% | -0.71% | -0.72 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.082% | -6.3% | 2307 |
| GME@2004-01-02 | GME | 0.061% | -4.7% | 2262 |
| TSLA@2010-06-29 | TSLA | -0.059% | 4.5% | 2478 |
| AMZN@2004-01-02 | AMZN | -0.057% | 4.3% | 2517 |
| FTNT@2009-11-18 | FTNT | -0.056% | 4.3% | 2456 |
| MELI@2007-08-10 | MELI | 0.055% | -4.2% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.055% | -4.2% | 333 |
| TASR@2004-01-02 | AXON | -0.049% | 3.8% | 2266 |
| PANW@2012-07-20 | PANW | -0.049% | 3.7% | 2081 |
| GNRC@2010-02-11 | GNRC | 0.046% | -3.5% | 2469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00179 | 134.8% | 0.2417% | -1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00198 | 92.7% | 0.1839% | -1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00267 | 68.6% | 0.1833% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00103 | 146.0% | 0.1507% | -1.2% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00275 | 48.3% | 0.1327% | -1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00115 | 114.4% | 0.1315% | -1.0% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00229 | 51.7% | 0.1181% | -0.9% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00173 | -67.2% | -0.1164% | 0.9% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | 0.00222 | 50.7% | 0.1125% | -0.9% |  |
| 2020-03-24 | AL@2011-04-19 | AL | 0.00245 | 45.4% | 0.1110% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.15 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **57,906**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
