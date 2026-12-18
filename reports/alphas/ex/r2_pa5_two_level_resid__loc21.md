# r2_pa5_two_level_resid__loc21

The local leg alone over 21 sessions (theme momentum at a month).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.38** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.51 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.35 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 15% / 11% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -1.72 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / -0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.38 | -0.41 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.42 | -0.41 |
| residual Sharpe after momentum and reversal | -0.51 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.35 | -0.41 |
| rank IC x 100 | -0.08 | -0.08 |
| IC t-stat | -1.11 | -1.01 |
| P&L t-stat, gross, unsmoothed | -1.26 | -1.29 |
| Sharpe, gross, best-net half-life | -0.38 | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.96 | -0.93 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.38 | **-0.51** | 0.12 | -0.02 | 0.14 |
| unsmoothed (h0) | -0.42 | -0.11 | 0.00 | -0.18 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.07 | 0.03 | -0.05 | -0.10 | 0.35 | 0.03 | 0.15 | 0.13 | -0.14 | -0.17 | -0.14 | -0.11 | 0.13 | 0.16 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.04 | -0.42 | -4.92% | 3.99% | 31.7% |
| 2 | -1.78 | -0.38 | -2.74% | 1.90% | 15.1% |
| 5 | -1.57 | -0.48 | -2.36% | 1.39% | 11.1% |
| 10 | -1.53 | -0.62 | -2.29% | 1.12% | 8.9% |
| 20 | -1.37 | -0.59 | -2.02% | 0.89% | 7.1% |
| 40 | -1.09 | -0.45 | -1.63% | 0.71% | 5.7% |
| 60 | -0.96 | -0.38 | -1.45% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.08 | -0.12 | -0.09 | -0.06 | -0.06 | -0.04 | 0.01 | -0.01 | 0.00 | -0.01 | -0.00 | 0.00 | 0.01 | -0.03 | -0.04 | -0.08 | -0.07 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 2.24 | 1.48 | 0.59 | -2.95 | 2.24 | 1.48 |
| 2013 | -0.05 | 0.02 | -0.81 | -0.85 | -4.54 | 0.02 | -0.81 |
| 2014 | 0.37 | -1.34 | -1.91 | 1.07 | -2.46 | -1.34 | -1.91 |
| 2015 | -0.17 | 0.40 | -0.22 | 0.02 | -2.99 | 0.40 | -0.22 |
| 2016 | -0.23 | 1.21 | 0.53 | -0.63 | -3.46 | 1.21 | 0.53 |
| 2017 | -0.26 | -0.23 | -0.87 | 0.29 | -3.33 | -0.23 | -0.87 |
| 2018 | -0.12 | -0.31 | -0.87 | -0.71 | -3.95 | -0.31 | -0.87 |
| 2019 | -0.35 | -1.04 | -1.65 | -1.03 | -4.27 | -1.04 | -1.65 |
| 2020 | -0.05 | -0.85 | -1.30 | -1.06 | -2.49 | -0.85 | -1.30 |
| 2021 | -0.32 | -2.33 | -2.80 | -0.89 | -3.42 | -2.33 | -2.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.38

- Top 1% of name-days: 130% of the gross P&L (15% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -0.51% against -0.57%).
- Against the market: long side -0.29% a year (Sharpe -0.30), short side -0.29% (Sharpe -0.30; positive = its names lagged the market); long share 50%. Raw: long 7.58%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | 0.16% | 0.18 | 0.35 |
| mid | 49% | -0.28% | -0.31 | 0.34 |
| high | 78% | -0.45% | -0.59 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.095% | -16.6% | 1649 |
| PBYI@2012-10-19 | PBYI | -0.090% | 15.7% | 1848 |
| HZNw@2015-06-23 | HZN | 0.037% | -6.4% | 238 |
| STRP@2013-08-01 |  | -0.036% | 6.3% | 430 |
| LNG@2004-01-02 | LNG | 0.036% | -6.3% | 2387 |
| PCRX@2011-02-03 | PCRX | -0.036% | 6.3% | 1567 |
| WIX@2013-11-06 | WIX | -0.035% | 6.2% | 1159 |
| SIG@2004-11-16 | SIG | -0.034% | 6.0% | 2495 |
| STMP@2004-01-02 |  | 0.033% | -5.8% | 2153 |
| IRBT@2005-11-09 | IRBT | -0.033% | 5.7% | 2366 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00279 | 295.4% | -0.8231% | 14.4% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00383 | 60.2% | 0.2307% | -4.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00138 | 151.2% | -0.2088% | 3.6% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00194 | 106.0% | -0.2056% | 3.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00248 | 78.6% | -0.1950% | 3.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00278 | 69.6% | 0.1937% | -3.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00105 | 168.1% | 0.1772% | -3.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00136 | 124.5% | 0.1688% | -2.9% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00247 | -67.2% | 0.1663% | -2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 130.4% | 0.1634% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.68% against -0.67%).
- Against the market: long side -0.31% a year (Sharpe -0.30), short side -0.37% (Sharpe -0.36; positive = its names lagged the market); long share 45%. Raw: long 7.58%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.05% | 0.06 | 0.31 |
| mid | 52% | -0.35% | -0.39 | 0.33 |
| high | 55% | -0.37% | -0.42 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.047% | -6.9% | 440 |
| MSTR@2004-01-02 | MSTR | -0.042% | 6.3% | 1608 |
| ASPS@2009-08-10 | ASPS | -0.041% | 6.0% | 1516 |
| MGNX@2013-10-10 | MGNX | 0.040% | -5.9% | 745 |
| SIG@2004-11-16 | SIG | -0.039% | 5.8% | 1735 |
| SGMS@2004-01-02 | SGMS | 0.034% | -5.1% | 2393 |
| COUP@2014-03-07 | QUOT | 0.033% | -5.0% | 1303 |
| CD@2004-01-02 | CAR | -0.033% | 4.9% | 2366 |
| TGI@2004-01-02 | TGI | -0.031% | 4.7% | 2357 |
| SPR@2006-11-21 | SPR | -0.031% | 4.5% | 2145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00154 | 168.1% | 0.2592% | -3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1779% | -2.6% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00150 | 108.3% | -0.1624% | 2.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00120 | 124.5% | 0.1499% | -2.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00156 | 95.1% | -0.1479% | 2.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00161 | 87.0% | -0.1404% | 2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1352% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00091 | 146.0% | -0.1321% | 2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00116 | 112.2% | -0.1297% | 1.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00162 | 76.6% | 0.1245% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.10 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **5,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
