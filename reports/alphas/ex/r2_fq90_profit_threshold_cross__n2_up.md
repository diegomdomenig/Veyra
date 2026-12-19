# r2_fq90_profit_threshold_cross__n2_up

Net-income up-events only, streak 2 (a broader up book).

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.28 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.46 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 521% / 35% / 71% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.45 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.32 | 0.41 |
| residual Sharpe after momentum and reversal | 0.28 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.49 |
| rank IC x 100 | 0.11 | -0.14 |
| IC t-stat | 0.67 | -1.03 |
| P&L t-stat, gross, unsmoothed | 0.98 | 1.28 |
| Sharpe, gross, best-net half-life | 0.38 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.24 |
| best-net half-life | 5 | 2 |
| style R² | 0.13 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.38 | **0.28** | 0.16 | 0.01 | 0.07 |
| unsmoothed (h0) | 0.32 | 0.23 | 0.15 | 0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | -0.06 | 0.04 | -0.03 | 0.08 | 0.24 | -0.01 | -0.03 | 0.09 | -0.07 | -0.00 | 0.05 | 0.10 | 0.13 | 0.13 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.32 | 0.04% | 0.58% | 4.6% |
| 2 | 0.11 | 0.38 | 0.31% | 0.46% | 3.7% |
| 5 | 0.13 | 0.38 | 0.36% | 0.42% | 3.3% |
| 10 | 0.13 | 0.37 | 0.34% | 0.39% | 3.1% |
| 20 | 0.13 | 0.37 | 0.32% | 0.37% | 2.9% |
| 40 | 0.10 | 0.35 | 0.24% | 0.34% | 2.7% |
| 60 | 0.04 | 0.30 | 0.09% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.13 | 0.15 | 0.18 | 0.18 | 0.19 | 0.20 | 0.19 | 0.19 | 0.21 | 0.23 | 0.24 | 0.23 | 0.21 | 0.19 | 0.17 | 0.15 | 0.16 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.77 | 0.52 | 0.78 | 0.46 | 0.77 | 0.52 |
| 2013 | -0.17 | 0.03 | -0.27 | -0.41 | -0.79 | 0.03 | -0.27 |
| 2014 | 0.30 | 1.01 | 0.72 | 0.77 | 0.40 | 1.01 | 0.72 |
| 2015 | 1.06 | 1.11 | 0.89 | 1.27 | 1.00 | 1.11 | 0.89 |
| 2016 | -0.28 | -0.71 | -0.95 | -0.09 | -0.38 | -0.71 | -0.95 |
| 2017 | -0.36 | 1.02 | 0.73 | 1.17 | 0.80 | 1.02 | 0.73 |
| 2018 | -0.66 | 0.34 | 0.06 | 0.31 | -0.02 | 0.34 | 0.06 |
| 2019 | 0.23 | -1.87 | -2.12 | -1.90 | -2.20 | -1.87 | -2.12 |
| 2020 | -0.62 | 0.60 | 0.41 | -0.16 | -0.40 | 0.60 | 0.41 |
| 2021 | 1.16 | 1.68 | 1.39 | 2.04 | 1.70 | 1.68 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.38

- Top 1% of name-days: 521% of the gross P&L (35% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.21% against 1.03%).
- Against the market: long side 1.42% a year (Sharpe 0.45), short side -0.39% (Sharpe -0.23; positive = its names lagged the market); long share 138%. Raw: long 9.29%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.04% | -0.02 | 0.36 |
| mid | 92% | 0.95% | 0.56 | 0.34 |
| high | 11% | 0.12% | 0.09 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.145% | 14.1% | 2098 |
| LGF@2004-01-02 | LGF.A | 0.141% | 13.7% | 2496 |
| FSLR@2006-11-17 | FSLR | 0.132% | 12.8% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.123% | 11.9% | 442 |
| DYN@2012-10-03 |  | -0.109% | -10.6% | 1028 |
| SIG@2004-11-16 | SIG | 0.100% | 9.7% | 2517 |
| ONXX@2004-01-02 |  | 0.100% | 9.7% | 462 |
| VRX@2004-01-02 | BHC | 0.099% | 9.6% | 2517 |
| EXPI@2018-05-21 | EXPI | 0.094% | 9.1% | 293 |
| CENX@2004-01-02 | CENX | -0.094% | -9.1% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01416 | 55.4% | 0.7838% | 7.6% |  |
| 2016-03-10 | FBST@2004-01-02 | EFOI | 0.01325 | -40.9% | -0.5419% | -5.3% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.01246 | -43.4% | -0.5405% | -5.2% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.01254 | 43.1% | 0.5399% | 5.2% |  |
| 2012-11-01 | ABMD@2004-01-02 | ABMD | 0.01664 | -31.3% | -0.5215% | -5.1% |  |
| 2020-02-19 | SSTI@2017-06-07 | SSTI | 0.01514 | 32.6% | 0.4930% | 4.8% |  |
| 2016-05-11 | ODP@2004-01-02 | ODP | 0.01216 | -40.4% | -0.4911% | -4.8% |  |
| 2016-02-24 | XXIA@2004-01-02 | XXIA | 0.01689 | 27.6% | 0.4660% | 4.5% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00797 | -54.7% | -0.4362% | -4.2% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | 0.01062 | 39.4% | 0.4184% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 643% of the gross P&L (36% of the absolute contributions); top 10 names: 106%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.07% against 0.87%).
- Against the market: long side 1.44% a year (Sharpe 0.46), short side -0.58% (Sharpe -0.34; positive = its names lagged the market); long share 167%. Raw: long 9.32%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.01 | 0.36 |
| mid | 92% | 0.80% | 0.46 | 0.34 |
| high | 6% | 0.05% | 0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.146% | 16.7% | 2098 |
| FSLR@2006-11-17 | FSLR | 0.139% | 15.9% | 2517 |
| LGF@2004-01-02 | LGF.A | 0.115% | 13.2% | 2496 |
| FLGT@2016-09-29 | FLGT | 0.113% | 13.0% | 442 |
| SSP@2004-01-02 | SSP | 0.109% | 12.5% | 2055 |
| TEX@2004-01-02 | TEX | 0.103% | 11.8% | 2517 |
| VRX@2004-01-02 | BHC | 0.103% | 11.7% | 2517 |
| ONXX@2004-01-02 |  | 0.096% | 11.0% | 462 |
| CCw@2015-06-19 | CC | 0.092% | 10.5% | 1385 |
| GNW@2004-05-25 | GNW | -0.091% | -10.4% | 965 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01444 | 55.4% | 0.7992% | 9.2% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.01245 | 43.1% | 0.5362% | 6.1% |  |
| 2016-03-10 | FBST@2004-01-02 | EFOI | 0.01231 | -40.9% | -0.5035% | -5.8% |  |
| 2016-05-11 | ODP@2004-01-02 | ODP | 0.01193 | -40.4% | -0.4818% | -5.5% |  |
| 2012-11-01 | ABMD@2004-01-02 | ABMD | 0.01512 | -31.3% | -0.4738% | -5.4% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.01059 | -43.4% | -0.4593% | -5.3% |  |
| 2016-02-24 | XXIA@2004-01-02 | XXIA | 0.01658 | 27.6% | 0.4576% | 5.2% |  |
| 2020-02-19 | SSTI@2017-06-07 | SSTI | 0.01403 | 32.6% | 0.4568% | 5.2% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.00940 | 46.8% | 0.4400% | 5.0% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00798 | -54.7% | -0.4368% | -5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.03 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **91,513**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
