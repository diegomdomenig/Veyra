# r2_ps18_lowvol_move_rev__thick5

Only the above-median-volume days of the last 5 (weight 2, the others 0): -sum / sqrt 5.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.09 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 11% / 4% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 14% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.92 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.58% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.63 |
| residual Sharpe after momentum and reversal | -0.09 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.67 |
| rank IC x 100 | 0.09 | 0.17 |
| IC t-stat | 0.82 | 1.15 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.60 |
| Sharpe, gross, best-net half-life | 0.45 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **-0.09** | 0.00 | 0.66 | 0.93 |
| unsmoothed (h0) | 0.73 | -0.09 | 0.00 | 0.66 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.34 | -0.04 | -0.08 | 0.04 | 0.26 | -0.43 | -0.45 | -0.11 | -0.31 | 0.22 | 0.30 | 0.24 | 0.22 | -0.07 | 0.55 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.92 | 0.73 | -4.89% | 6.51% | 51.6% |
| 2 | -0.91 | 0.71 | -2.44% | 4.08% | 32.4% |
| 5 | -0.48 | 0.69 | -1.33% | 2.97% | 23.6% |
| 10 | -0.23 | 0.64 | -0.65% | 2.26% | 17.9% |
| 20 | -0.18 | 0.45 | -0.56% | 1.69% | 13.4% |
| 40 | -0.28 | 0.17 | -0.94% | 1.27% | 10.1% |
| 60 | -0.36 | 0.02 | -1.27% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.13 | 0.08 | 0.04 | 0.00 | -0.01 | -0.01 | 0.07 | 0.11 | 0.10 | 0.13 | 0.11 | 0.05 | -0.01 | -0.01 | 0.03 | -0.04 | -0.08 | -0.06 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 2.83 | -2.73 | 2.83 | -2.73 | 2.26 | 1.38 |
| 2013 | 0.42 | 2.46 | -3.34 | 2.46 | -3.34 | -0.45 | -1.52 |
| 2014 | -0.14 | -0.85 | -4.53 | -0.85 | -4.53 | -1.17 | -1.90 |
| 2015 | -0.24 | -0.24 | -3.87 | -0.24 | -3.87 | -0.80 | -1.46 |
| 2016 | -0.23 | -0.52 | -4.25 | -0.52 | -4.25 | 1.45 | 0.56 |
| 2017 | 0.33 | 0.76 | -3.53 | 0.76 | -3.53 | 0.27 | -0.60 |
| 2018 | 0.24 | 1.42 | -2.72 | 1.42 | -2.72 | -0.65 | -1.51 |
| 2019 | -0.30 | -0.55 | -4.45 | -0.55 | -4.45 | 1.49 | 0.66 |
| 2020 | 0.24 | 1.71 | 0.50 | 1.71 | 0.50 | 0.94 | 0.62 |
| 2021 | 0.26 | 0.94 | -1.19 | 0.94 | -1.19 | 0.94 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: 61% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.97% against 1.87%).
- Against the market: long side 0.87% a year (Sharpe 0.69), short side 1.00% (Sharpe 0.71; positive = its names lagged the market); long share 47%. Raw: long 8.75%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.49% | 0.51 | 0.33 |
| mid | 33% | 0.61% | 0.57 | 0.33 |
| high | 41% | 0.77% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -3.0% | 2285 |
| CHRS@2014-11-06 | CHRS | 0.032% | 1.7% | 1491 |
| BZH@2004-01-02 | BZH | 0.028% | 1.5% | 2307 |
| PLNT@2015-08-06 | PLNT | 0.028% | 1.5% | 1342 |
| GTHX@2017-05-17 | GTHX | -0.026% | -1.4% | 861 |
| WNC@2004-01-02 | WNC | 0.026% | 1.4% | 2517 |
| PCR@2004-01-02 | TPC | 0.026% | 1.4% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.026% | -1.4% | 2013 |
| ECPG@2004-01-02 | ECPG | 0.024% | 1.3% | 2517 |
| JBLU@2004-01-02 | JBLU | 0.024% | 1.3% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00070 | 281.1% | -0.1956% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00105 | 140.1% | 0.1475% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1447% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1343% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00099 | 134.8% | -0.1333% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00089 | 145.0% | 0.1289% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00119 | 95.2% | -0.1133% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00065 | 171.6% | 0.1122% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00055 | 193.5% | 0.1069% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00096 | 108.0% | -0.1035% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.02 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **17,432**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
