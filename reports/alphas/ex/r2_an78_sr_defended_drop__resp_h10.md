# r2_an78_sr_defended_drop__resp_h10

As ctrl_resp, DECAY over 10 sessions.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.72 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.70 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 302% / 22% / 4% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.58 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.48 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.52 | 0.43 |
| residual Sharpe after momentum and reversal | 0.72 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.47 |
| rank IC x 100 | 0.30 | 0.09 |
| IC t-stat | 1.58 | 0.55 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.32 |
| Sharpe, gross, best-net half-life | 0.48 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.63 | **0.72** | -0.15 | 0.06 | 0.12 |
| unsmoothed (h0) | 0.52 | 0.43 | -0.07 | 0.15 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.08 | -0.34 | 0.05 | -0.01 | 0.07 | -0.58 | -0.01 | -0.16 | -0.01 | 0.23 | 0.24 | 0.29 | 0.24 | -0.15 | 0.44 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.52 | -1.85% | 3.19% | 25.4% |
| 2 | -0.39 | 0.47 | -1.04% | 2.08% | 16.5% |
| 5 | -0.17 | 0.54 | -0.41% | 1.45% | 11.5% |
| 10 | 0.03 | 0.63 | 0.06% | 0.99% | 7.8% |
| 20 | 0.10 | 0.59 | 0.19% | 0.69% | 5.5% |
| 40 | 0.10 | 0.50 | 0.19% | 0.50% | 3.9% |
| 60 | 0.11 | 0.48 | 0.21% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.23 | 0.23 | 0.14 | 0.15 | 0.07 | 0.06 | -0.01 | 0.06 | 0.17 | 0.11 | 0.22 | 0.29 | 0.26 | 0.20 | 0.12 | 0.20 | 0.07 | 0.10 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.56 | 1.49 | 0.84 | 1.02 | -0.09 | 0.63 | 0.22 |
| 2013 | 0.62 | -0.72 | -1.44 | -0.15 | -1.47 | -0.44 | -0.89 |
| 2014 | 0.67 | 1.50 | 0.87 | 1.42 | 0.21 | 0.75 | 0.36 |
| 2015 | 0.45 | -0.60 | -1.24 | -0.24 | -1.31 | -0.20 | -0.54 |
| 2016 | 0.24 | 1.35 | 0.61 | 1.36 | 0.09 | 1.45 | 1.05 |
| 2017 | -0.30 | -1.43 | -2.10 | -1.59 | -2.88 | -1.42 | -1.78 |
| 2018 | -0.71 | 2.31 | 1.57 | 3.23 | 1.70 | 1.47 | 1.06 |
| 2019 | -0.44 | 0.36 | -0.30 | -0.14 | -1.18 | 0.85 | 0.44 |
| 2020 | 0.14 | 0.84 | 0.46 | 0.34 | -0.52 | 0.98 | 0.70 |
| 2021 | 0.72 | 1.09 | 0.58 | 0.47 | -0.58 | 0.53 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.63

- Top 1% of name-days: 302% of the gross P&L (22% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.37% against 1.29%).
- Against the market: long side 0.96% a year (Sharpe 0.46), short side 0.32% (Sharpe 0.25; positive = its names lagged the market); long share 75%. Raw: long 8.42%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.05% | -0.04 | 0.25 |
| mid | 28% | 0.36% | 0.29 | 0.32 |
| high | 76% | 0.98% | 0.71 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.115% | -8.9% | 2277 |
| VRX@2004-01-02 | BHC | -0.096% | -7.4% | 2485 |
| P@2011-06-15 |  | 0.080% | 6.2% | 1634 |
| SOLR@2008-07-24 |  | -0.072% | -5.6% | 506 |
| MWK@2019-06-12 | ATER | 0.070% | 5.4% | 148 |
| PBYI@2012-10-19 | PBYI | 0.066% | 5.1% | 1919 |
| MRTX@2013-07-15 | MRTX | -0.064% | -5.0% | 1080 |
| CREE@2004-01-02 | WOLF | 0.063% | 4.9% | 2485 |
| KMRT@2004-01-02 | SHLD | 0.063% | 4.9% | 1490 |
| KBH@2004-01-02 | KBH | 0.059% | 4.6% | 2485 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00276 | 295.4% | 0.8158% | 6.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00519 | -92.8% | -0.4813% | -3.7% | yes |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00586 | 71.9% | 0.4219% | 3.3% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00711 | 58.5% | 0.4155% | 3.2% |  |
| 2017-05-01 | OCN@2004-01-02 | OCN | 0.01064 | 35.4% | 0.3765% | 2.9% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00777 | -44.4% | -0.3455% | -2.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00446 | 74.6% | 0.3324% | 2.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00501 | -62.8% | -0.3150% | -2.4% |  |
| 2017-09-28 | HIIQ@2013-02-08 | HIIQ | 0.01233 | -24.2% | -0.2983% | -2.3% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.00595 | -49.5% | -0.2945% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 357% of the gross P&L (38% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.52% against 1.56%).
- Against the market: long side 0.81% a year (Sharpe 0.25), short side 0.74% (Sharpe 0.47; positive = its names lagged the market); long share 52%. Raw: long 6.92%, short -5.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.41% | 0.24 | 0.22 |
| mid | 45% | 0.71% | 0.39 | 0.28 |
| high | 28% | 0.44% | 0.22 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.188% | -12.1% | 2169 |
| P@2011-06-15 |  | 0.153% | 9.8% | 1498 |
| MMR@2004-01-02 |  | 0.138% | 8.9% | 356 |
| PCG@2004-01-02 | PCG | 0.113% | 7.2% | 2169 |
| WVE@2015-11-11 | WVE | -0.100% | -6.4% | 446 |
| ACIA@2016-05-13 |  | 0.095% | 6.1% | 800 |
| MRVL@2004-01-02 | MRVL | 0.094% | 6.0% | 2169 |
| VRTX@2004-01-02 | VRTX | 0.088% | 5.7% | 2169 |
| CREE@2004-01-02 | WOLF | 0.082% | 5.2% | 2169 |
| ALGN@2004-01-02 | ALGN | 0.080% | 5.2% | 2169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.01594 | 87.0% | 1.3869% | 8.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01488 | 74.6% | 1.1099% | 7.1% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.02197 | -49.5% | -1.0868% | -7.0% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.02293 | 40.4% | 0.9267% | 6.0% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.02218 | 31.5% | 0.6976% | 4.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00966 | 71.9% | 0.6950% | 4.5% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.01364 | -50.7% | -0.6917% | -4.4% |  |
| 2018-07-25 | NVRO@2014-11-06 | NVRO | 0.01887 | 35.7% | 0.6736% | 4.3% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | 0.01423 | 45.6% | 0.6494% | 4.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.01193 | -51.5% | -0.6138% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.39 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **94,257**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
