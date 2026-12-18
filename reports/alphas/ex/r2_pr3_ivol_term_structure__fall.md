# r2_pr3_ivol_term_structure__fall

Main score, only where the 21-session residual return is zero or negative.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.04 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.04 / -0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 252% / 14% / 118% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.21 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.16% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 43% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.06 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.35 | -0.39 |
| residual Sharpe after momentum and reversal | -0.04 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.03 |
| rank IC x 100 | -0.11 | -0.09 |
| IC t-stat | -1.21 | -0.87 |
| P&L t-stat, gross, unsmoothed | -1.05 | -1.24 |
| Sharpe, gross, best-net half-life | 0.15 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.16 | **-0.04** | 0.25 | -0.00 | 0.26 |
| unsmoothed (h0) | -0.35 | -0.38 | 0.12 | -0.06 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.13 | 0.39 | -0.09 | -0.00 | 0.33 | 0.49 | 0.01 | 0.25 | -0.12 | -0.34 | -0.38 | -0.40 | -0.37 | 0.30 | 0.55 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.82 | -0.35 | -5.61% | 4.67% | 37.1% |
| 2 | -1.54 | -0.26 | -2.91% | 2.17% | 17.2% |
| 5 | -1.18 | -0.24 | -2.18% | 1.49% | 11.8% |
| 10 | -0.82 | -0.11 | -1.53% | 1.08% | 8.6% |
| 20 | -0.37 | 0.07 | -0.73% | 0.63% | 5.0% |
| 40 | -0.15 | 0.16 | -0.32% | 0.43% | 3.4% |
| 60 | -0.13 | 0.15 | -0.30% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.16 | -0.15 | -0.04 | -0.02 | -0.01 | -0.03 | -0.05 | -0.04 | -0.08 | -0.03 | -0.03 | -0.02 | -0.09 | -0.10 | -0.09 | -0.12 | -0.13 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.33 | -0.80 | 0.52 | -2.79 | -0.06 | -0.49 |
| 2013 | 0.10 | 0.74 | 0.25 | 1.17 | -2.21 | 0.71 | 0.27 |
| 2014 | 0.08 | 0.79 | 0.30 | -0.18 | -2.98 | 0.52 | 0.09 |
| 2015 | -0.13 | 0.43 | 0.16 | -0.82 | -3.33 | 0.33 | 0.08 |
| 2016 | -0.08 | -2.16 | -2.45 | -1.25 | -3.68 | -2.22 | -2.47 |
| 2017 | 0.50 | 0.44 | 0.03 | 1.74 | -1.29 | 0.84 | 0.47 |
| 2018 | -0.35 | 0.85 | 0.52 | -0.97 | -3.73 | 0.81 | 0.52 |
| 2019 | -0.28 | 0.13 | -0.29 | -1.49 | -4.72 | -0.01 | -0.36 |
| 2020 | -0.07 | 1.01 | 0.81 | 0.06 | -1.43 | 1.02 | 0.83 |
| 2021 | -0.83 | -0.22 | -0.47 | -1.86 | -4.18 | -0.22 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.16

- Top 1% of name-days: 252% of the gross P&L (14% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.08% against 0.35%).
- Against the market: long side 0.54% a year (Sharpe 0.39), short side -0.14% (Sharpe -0.13; positive = its names lagged the market); long share 133%. Raw: long 8.37%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -143% | -0.51% | -0.53 | 0.33 |
| mid | 94% | 0.33% | 0.31 | 0.34 |
| high | 149% | 0.53% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.103% | 29.3% | 943 |
| GME@2004-01-02 | GME | 0.072% | 20.3% | 2271 |
| TSLA@2010-06-29 | TSLA | 0.071% | 20.1% | 2442 |
| STRP@2013-08-01 |  | 0.062% | 17.7% | 332 |
| ZS@2018-03-16 | ZS | 0.053% | 15.2% | 507 |
| TTD@2016-09-21 | TTD | 0.051% | 14.4% | 866 |
| NFLX@2004-01-02 | NFLX | 0.049% | 14.0% | 2497 |
| PBYI@2012-10-19 | PBYI | -0.046% | -13.1% | 1752 |
| ABMD@2004-01-02 | ABMD | 0.045% | 12.9% | 2447 |
| TKMR@2010-11-15 | ABUS | -0.045% | -12.8% | 224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00260 | 145.0% | 0.3776% | 10.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00159 | 230.9% | 0.3664% | 10.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00219 | 151.2% | 0.3312% | 9.4% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00366 | -64.0% | -0.2343% | -6.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00172 | 119.6% | -0.2061% | -5.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00234 | 85.3% | 0.1992% | 5.7% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.00277 | 68.1% | 0.1886% | 5.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00197 | 95.2% | 0.1876% | 5.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00198 | -92.8% | 0.1835% | 5.2% | yes |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00282 | 64.9% | 0.1832% | 5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 24% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.38 (return a year -0.73% against -0.69%).
- Against the market: long side 1.21% a year (Sharpe 0.66), short side -1.89% (Sharpe -0.90; positive = its names lagged the market); long share -181%. Raw: long 9.08%, short -9.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | -1.03% | -0.86 | 0.34 |
| mid | -37% | 0.26% | 0.23 | 0.33 |
| high | -12% | 0.08% | 0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCRX@2004-01-02 | BCRX | -0.052% | 7.5% | 500 |
| DXCM@2005-04-14 | DXCM | 0.050% | -7.3% | 1013 |
| KPTI@2013-11-06 | KPTI | 0.047% | -6.7% | 800 |
| ABMD@2004-01-02 | ABMD | 0.044% | -6.4% | 1155 |
| ITMN@2004-01-02 |  | -0.044% | 6.3% | 348 |
| TTD@2016-09-21 | TTD | 0.042% | -6.1% | 362 |
| RAVN@2004-01-02 |  | -0.042% | 6.1% | 1404 |
| OSTK@2004-01-02 | OSTK | -0.042% | 6.0% | 1192 |
| PLT@2004-01-02 | POLY | 0.041% | -5.9% | 1314 |
| SIG@2004-11-16 | SIG | -0.040% | 5.8% | 1185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00259 | 170.8% | -0.4427% | 6.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00268 | 145.0% | 0.3880% | -5.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00267 | 119.6% | -0.3197% | 4.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00236 | 121.7% | -0.2873% | 4.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00326 | 84.2% | -0.2747% | 4.0% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00407 | -64.0% | -0.2605% | 3.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00156 | 146.0% | -0.2272% | 3.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00239 | -92.8% | 0.2220% | -3.2% | yes |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00460 | 47.3% | 0.2174% | -3.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00257 | 83.0% | -0.2136% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | 0.03 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **6,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
