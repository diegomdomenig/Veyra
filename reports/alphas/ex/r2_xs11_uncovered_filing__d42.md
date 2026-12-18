# r2_xs11_uncovered_filing__d42

As main, decayed over 42 sessions (a longer drift).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.60 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.46 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 25% / 11% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.41 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.40 | 0.29 |
| residual Sharpe after momentum and reversal | 0.60 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.42 |
| rank IC x 100 | 0.05 | 0.07 |
| IC t-stat | 1.21 | 1.55 |
| P&L t-stat, gross, unsmoothed | 1.11 | 0.84 |
| Sharpe, gross, best-net half-life | 0.26 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.46 | **0.60** | 0.03 | -0.10 | 0.04 |
| unsmoothed (h0) | 0.40 | 0.59 | 0.02 | -0.13 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.01 | 0.03 | 0.02 | -0.07 | 0.31 | -0.01 | 0.05 | 0.17 | -0.10 | -0.08 | -0.05 | -0.08 | 0.10 | 0.13 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.40 | -1.17% | 1.78% | 14.1% |
| 2 | -0.29 | 0.46 | -0.58% | 1.26% | 10.0% |
| 5 | -0.28 | 0.39 | -0.53% | 1.01% | 8.0% |
| 10 | -0.26 | 0.35 | -0.45% | 0.81% | 6.4% |
| 20 | -0.24 | 0.31 | -0.38% | 0.62% | 4.9% |
| 40 | -0.25 | 0.25 | -0.36% | 0.48% | 3.8% |
| 60 | -0.22 | 0.26 | -0.31% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.06 | 0.04 | 0.03 | 0.00 | 0.03 | 0.03 | 0.01 | 0.03 | 0.03 | 0.00 | 0.00 | 0.00 | 0.01 | 0.00 | -0.00 | 0.00 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | -0.86 | -1.81 | -1.01 | -2.22 | 0.26 | -0.30 |
| 2013 | 0.05 | 0.60 | -0.34 | 0.27 | -0.98 | 0.47 | -0.11 |
| 2014 | -0.24 | 0.52 | -0.42 | 0.70 | -0.51 | -0.67 | -1.14 |
| 2015 | 0.32 | 2.55 | 1.79 | 2.35 | 1.39 | 1.27 | 0.80 |
| 2016 | 0.16 | 0.69 | -0.06 | 1.36 | 0.36 | -0.68 | -1.18 |
| 2017 | 0.20 | -0.18 | -1.02 | -0.59 | -1.52 | 0.59 | 0.08 |
| 2018 | -0.01 | 0.37 | -0.48 | 0.17 | -0.90 | 0.80 | 0.31 |
| 2019 | 0.05 | 0.51 | -0.28 | 0.38 | -0.64 | -0.49 | -0.97 |
| 2020 | 0.11 | 0.69 | 0.18 | 0.90 | 0.25 | 0.39 | -0.02 |
| 2021 | 0.07 | -0.47 | -1.15 | -0.78 | -1.65 | 0.56 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.46

- Top 1% of name-days: -6% of the gross P&L (25% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.90% against 0.93%).
- Against the market: long side -0.21% a year (Sharpe -0.14), short side 1.13% (Sharpe 0.71; positive = its names lagged the market); long share -23%. Raw: long 7.65%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.30% | 0.22 | 0.34 |
| mid | 45% | 0.42% | 0.32 | 0.35 |
| high | 23% | 0.21% | 0.20 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.099% | -10.7% | 251 |
| NVAX@2004-01-02 | NVAX | 0.086% | 9.2% | 920 |
| TMSTw@2014-06-19 | TMST | -0.074% | -7.9% | 1102 |
| BCEI@2011-12-15 |  | 0.071% | 7.6% | 1525 |
| ZGNX@2010-11-23 | ZGNX | -0.066% | -7.0% | 1343 |
| BXC@2004-12-14 | BXC | 0.065% | 6.9% | 106 |
| WAB@2004-01-02 | WAB | 0.062% | 6.6% | 2317 |
| RVNC@2014-02-06 | RVNC | -0.059% | -6.3% | 1479 |
| RETA@2016-05-26 | RETA | 0.057% | 6.2% | 641 |
| LPSN@2004-01-02 | LPSN | 0.057% | 6.1% | 2018 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00367 | 172.2% | -0.6328% | -6.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00659 | 87.7% | -0.5778% | -6.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00146 | 295.4% | 0.4308% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00143 | 281.1% | 0.4031% | 4.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00349 | 112.4% | 0.3917% | 4.2% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00739 | 50.6% | -0.3739% | -4.0% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00646 | 55.7% | 0.3594% | 3.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00450 | -69.4% | 0.3124% | 3.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00369 | 84.4% | 0.3114% | 3.3% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.00576 | -53.5% | -0.3083% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -35% of the gross P&L (15% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.96% against 0.86%).
- Against the market: long side -0.33% a year (Sharpe -0.21), short side 1.16% (Sharpe 0.69; positive = its names lagged the market); long share -40%. Raw: long 7.53%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.31% | 0.21 | 0.34 |
| mid | 36% | 0.31% | 0.23 | 0.35 |
| high | 28% | 0.24% | 0.22 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.114% | -13.3% | 584 |
| MARA@2014-07-28 | MARA | -0.113% | -13.2% | 164 |
| NVAX@2004-01-02 | NVAX | 0.083% | 9.7% | 276 |
| AAVL@2014-07-31 | ADVM | -0.080% | -9.4% | 430 |
| BCEI@2011-12-15 | BCEI | 0.079% | 9.3% | 811 |
| NABI@2004-01-02 | VXRT | -0.077% | -9.0% | 206 |
| BXC@2004-12-14 | BXC | 0.076% | 8.8% | 101 |
| CDIS@2004-01-02 | HLX | 0.073% | 8.5% | 1141 |
| TMSTw@2014-06-19 | TMST | -0.071% | -8.3% | 375 |
| RVNC@2014-02-06 | RVNC | -0.069% | -8.0% | 673 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00727 | 172.2% | -1.2515% | -14.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00687 | 87.7% | -0.6029% | -7.1% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00761 | -57.8% | -0.4395% | -5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00140 | 295.4% | 0.4127% | 4.8% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00753 | 50.6% | -0.3807% | -4.5% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00588 | -63.6% | -0.3742% | -4.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00662 | 55.7% | 0.3688% | 4.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00322 | 112.4% | 0.3618% | 4.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00121 | 281.1% | 0.3397% | 4.0% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00430 | -69.4% | 0.2980% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.05 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **15,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
