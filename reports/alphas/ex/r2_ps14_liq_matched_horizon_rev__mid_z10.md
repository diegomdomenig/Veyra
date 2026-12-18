# r2_ps14_liq_matched_horizon_rev__mid_z10

-Z_10 to t-1 only in the middle third of slow.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.48 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.74 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 18% / -0% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 12.4% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 1.18% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.59 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.64 | 0.56 |
| residual Sharpe after momentum and reversal | 0.48 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.60 |
| rank IC x 100 | 0.01 | 0.05 |
| IC t-stat | 0.16 | 0.51 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.60 |
| Sharpe, gross, best-net half-life | 0.70 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.45 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.73 | **0.48** | -0.18 | 0.49 | 0.42 |
| unsmoothed (h0) | 0.64 | 0.07 | -0.06 | 0.76 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.33 | -0.02 | -0.12 | 0.07 | 0.16 | -0.36 | -0.43 | -0.13 | -0.27 | 0.22 | 0.30 | 0.23 | 0.22 | -0.09 | 0.45 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | 0.64 | -3.88% | 5.91% | 46.9% |
| 2 | -0.32 | 0.66 | -1.04% | 2.96% | 23.5% |
| 5 | -0.02 | 0.73 | -0.08% | 2.10% | 16.7% |
| 10 | 0.10 | 0.70 | 0.31% | 1.56% | 12.4% |
| 20 | 0.08 | 0.53 | 0.26% | 1.13% | 9.0% |
| 40 | -0.02 | 0.31 | -0.07% | 0.83% | 6.6% |
| 60 | -0.10 | 0.19 | -0.32% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.03 | 0.03 | -0.01 | 0.00 | 0.02 | 0.05 | 0.06 | 0.13 | 0.13 | 0.05 | 0.05 | -0.01 | 0.02 | 0.07 | 0.04 | 0.04 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.90 | -0.36 | 0.49 | -2.96 | 1.27 | 0.38 |
| 2013 | -0.24 | -0.23 | -1.74 | -0.97 | -5.09 | -0.11 | -1.19 |
| 2014 | -0.14 | -0.67 | -1.67 | -1.01 | -3.70 | -0.61 | -1.35 |
| 2015 | -0.09 | -0.58 | -1.59 | -0.13 | -2.80 | -0.83 | -1.54 |
| 2016 | 0.02 | 1.60 | 0.57 | 0.01 | -2.75 | 1.97 | 1.17 |
| 2017 | 0.31 | 0.34 | -0.78 | 0.76 | -2.08 | 0.18 | -0.67 |
| 2018 | -0.12 | 0.07 | -0.92 | 0.38 | -2.35 | -0.01 | -0.72 |
| 2019 | 0.16 | 2.22 | 1.27 | 0.70 | -1.93 | 2.24 | 1.53 |
| 2020 | 0.28 | 1.18 | 0.82 | 1.90 | 1.12 | 1.00 | 0.71 |
| 2021 | 0.08 | 1.74 | 1.06 | 1.34 | -0.21 | 1.61 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.73

- Top 1% of name-days: 101% of the gross P&L (18% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.28% against 2.28%).
- Against the market: long side 0.91% a year (Sharpe 0.51), short side 1.37% (Sharpe 0.69; positive = its names lagged the market); long share 40%. Raw: long 8.79%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.70% | 0.49 | 0.35 |
| mid | 32% | 0.72% | 0.55 | 0.33 |
| high | 37% | 0.85% | 0.60 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANGI@2011-11-17 | ANGI | -0.058% | -2.5% | 1418 |
| WDR@2004-01-02 |  | 0.053% | 2.3% | 2368 |
| AMED@2004-01-02 | AMED | -0.052% | -2.3% | 1977 |
| CYBX@2004-01-02 | LIVN | 0.051% | 2.3% | 2517 |
| OTIC@2014-08-13 | OTIC | 0.048% | 2.1% | 259 |
| EDMC@2009-10-02 | EDMC | -0.047% | -2.1% | 147 |
| BIIB@2004-01-02 | BIIB | 0.045% | 2.0% | 2517 |
| BTE@2006-03-27 | BTE | -0.042% | -1.9% | 964 |
| OSTK@2004-01-02 | OSTK | -0.041% | -1.8% | 1196 |
| FARO@2004-01-02 | FARO | 0.040% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00437 | -82.8% | 0.3619% | 1.6% | yes |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00415 | 57.8% | -0.2397% | -1.1% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00237 | -91.8% | -0.2174% | -1.0% | yes |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00353 | -58.4% | -0.2063% | -0.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00233 | 80.4% | 0.1871% | 0.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00214 | 83.4% | 0.1788% | 0.8% |  |
| 2014-10-24 | DRIV@2004-01-02 | DRIV | -0.00375 | 47.6% | -0.1784% | -0.8% |  |
| 2020-06-11 | RETA@2016-05-26 | RETA | 0.00609 | 28.1% | 0.1711% | 0.8% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00336 | 50.4% | 0.1694% | 0.7% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.00383 | 44.0% | 0.1682% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 67% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.26% against 2.28%).
- Against the market: long side 0.84% a year (Sharpe 0.43), short side 1.43% (Sharpe 0.64; positive = its names lagged the market); long share 37%. Raw: long 8.72%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.41% | 0.26 | 0.35 |
| mid | 44% | 1.00% | 0.68 | 0.33 |
| high | 38% | 0.87% | 0.60 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EROS@2013-11-13 | EROS | -0.061% | -2.7% | 864 |
| CSTM@2013-05-23 | CSTM | 0.057% | 2.5% | 1527 |
| VECO@2004-01-02 | VECO | 0.055% | 2.4% | 950 |
| WDR@2004-01-02 |  | 0.053% | 2.3% | 1507 |
| OTIC@2014-08-13 | OTIC | 0.052% | 2.3% | 203 |
| RAVN@2004-01-02 | RAVN | 0.047% | 2.1% | 1296 |
| CZZ@2007-08-16 |  | -0.046% | -2.0% | 1815 |
| TK@2004-01-02 | TK | -0.046% | -2.0% | 1147 |
| HOLI@2008-08-01 | HOLI | 0.046% | 2.0% | 1847 |
| MMYT@2010-08-12 | MMYT | 0.045% | 2.0% | 1081 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00453 | -82.8% | 0.3748% | 1.6% | yes |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00445 | 71.6% | -0.3182% | -1.4% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00391 | 66.0% | 0.2583% | 1.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00266 | 84.2% | -0.2244% | -1.0% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00265 | 80.4% | 0.2129% | 0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00236 | -89.9% | 0.2124% | 0.9% | yes |
| 2015-06-15 | TRAK@2005-12-13 | TRAK | 0.00327 | 58.0% | 0.1900% | 0.8% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00296 | -62.3% | -0.1845% | -0.8% |  |
| 2020-03-17 | EXTN@2015-11-04 | EXTN | -0.00826 | 21.2% | -0.1755% | -0.8% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00234 | -73.9% | 0.1727% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.02 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **11,818**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
