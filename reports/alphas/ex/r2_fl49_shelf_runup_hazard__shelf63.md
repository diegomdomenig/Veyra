# r2_fl49_shelf_runup_hazard__shelf63

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 63 sessions, whether or not it has sold from it since; others 0, sessions with none NaN (the short-hold reading).

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 50% / 0% |
| rank IC (1 session ahead), mean | -0.0094 |
| IC information ratio, annualised | -1.17 |
| IC t-stat (Newey-West, 10 lags) | -3.79 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0264 / -4.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | 1.63% |
| daily turnover | 7.9% |
| cost-model cost a year | 8.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.58% / 3.48% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.47 | 0.45 |
| residual Sharpe after momentum and reversal | 0.45 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.52 |
| rank IC x 100 | -0.94 | -0.21 |
| IC t-stat | -3.79 | -1.23 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.57 |
| Sharpe, gross, best-net half-life | 0.47 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.31 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.45** | -0.02 | 0.06 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.45 | -0.02 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.11 | 0.03 | 0.02 | -0.08 | -0.05 | -0.03 | -0.00 | 0.07 | -0.03 | -0.01 | 0.13 | 0.02 | 0.04 | 0.04 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.47 | 1.63% | 0.99% | 7.9% |
| 2 | 0.24 | 0.40 | 1.42% | 0.74% | 5.9% |
| 5 | 0.25 | 0.40 | 1.46% | 0.65% | 5.1% |
| 10 | 0.24 | 0.39 | 1.36% | 0.59% | 4.7% |
| 20 | 0.20 | 0.35 | 1.09% | 0.53% | 4.2% |
| 40 | 0.19 | 0.34 | 0.98% | 0.48% | 3.8% |
| 60 | 0.19 | 0.34 | 0.91% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.94 | -0.94 | -0.92 | -0.93 | -0.91 | -0.91 | -0.91 | -0.91 | -0.91 | -0.88 | -0.92 | -0.91 | -0.91 | -0.94 | -0.91 | -0.90 | -0.88 | -0.90 | -0.90 | -0.90 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.37 | 2.25 | 1.93 | 2.25 | 1.93 | 2.25 | 1.93 |
| 2013 | -0.30 | -0.49 | -0.76 | -0.49 | -0.76 | -0.49 | -0.76 |
| 2014 | -0.96 | 0.68 | 0.46 | 0.68 | 0.46 | 0.68 | 0.46 |
| 2015 | -1.85 | 0.45 | 0.24 | 0.45 | 0.24 | 0.45 | 0.24 |
| 2016 | 0.43 | -0.25 | -0.49 | -0.25 | -0.49 | -0.25 | -0.49 |
| 2017 | -1.27 | 0.20 | -0.00 | 0.20 | -0.00 | 0.20 | -0.00 |
| 2018 | -0.61 | 0.01 | -0.17 | 0.01 | -0.17 | 0.01 | -0.17 |
| 2019 | -1.01 | 1.36 | 1.16 | 1.36 | 1.16 | 1.36 | 1.16 |
| 2020 | -0.68 | 0.89 | 0.72 | 0.89 | 0.72 | 0.89 | 0.72 |
| 2021 | -1.80 | 0.12 | -0.05 | 0.12 | -0.05 | 0.12 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -13% of the gross P&L (50% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 2.89% against 2.88%).
- Against the market: long side -0.58% a year (Sharpe -0.22), short side 3.48% (Sharpe 0.51; positive = its names lagged the market); long share -20%. Raw: long 7.28%, short -4.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.93% | 0.36 | 0.49 |
| mid | 36% | 1.03% | 0.29 | 0.28 |
| high | -3% | -0.08% | -0.03 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RCAP@2013-06-05 | RCAP | 0.434% | 15.1% | 210 |
| STRP@2013-08-01 |  | -0.407% | -14.1% | 523 |
| CLVS@2011-11-16 | CLVS | 0.400% | 13.9% | 1871 |
| IPOA@2017-09-29 | SPCE | -0.383% | -13.3% | 503 |
| TMSTw@2014-06-19 | TMST | -0.339% | -11.8% | 1132 |
| SIEN@2014-10-29 | SIEN | 0.318% | 11.0% | 250 |
| GPRE@2006-03-15 | GPRE | 0.289% | 10.1% | 1827 |
| AMTX@2014-06-06 | AMTX | -0.284% | -9.9% | 127 |
| MRVL@2004-01-02 | MRVL | -0.283% | -9.8% | 2517 |
| YELL@2004-01-02 | YRCW | 0.267% | 9.3% | 1386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.02173 | 151.2% | -3.2853% | -11.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.02642 | 95.9% | -2.5346% | -8.8% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | -0.03080 | -69.3% | 2.1354% | 7.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.02684 | 75.0% | -2.0116% | -7.0% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.02813 | -69.4% | 1.9511% | 6.8% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.03344 | 55.7% | -1.8621% | -6.5% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | -0.02921 | -63.6% | 1.8572% | 6.5% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.04513 | 38.8% | -1.7510% | -6.1% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | -0.03334 | -50.2% | 1.6733% | 5.8% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.02217 | -74.4% | 1.6486% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.77 | -0.77 | -0.82 |

## Trials

Trials in this window, every evaluation counted: **50,584**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
