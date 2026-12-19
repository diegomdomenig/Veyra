# r2_ps34_cvwap_run__bot

Main within the less liquid half.

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.15 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 12% / 11% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -0.94 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.16 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.88 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 12.2% |
| cost-model cost a year | 5.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.56% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 1.04 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.12 | 0.98 |
| residual Sharpe after momentum and reversal | 0.81 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.15 | 1.06 |
| rank IC x 100 | -0.08 | -0.06 |
| IC t-stat | -0.94 | -0.61 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.25 |
| Sharpe, gross, best-net half-life | 0.68 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.03 |
| best-net half-life | 20 | 10 |
| style R² | 0.36 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.12 | **0.81** | -0.00 | 0.48 | 0.49 |
| unsmoothed (h0) | 1.12 | 0.81 | -0.00 | 0.48 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.26 | 0.03 | -0.05 | 0.01 | 0.25 | -0.29 | -0.42 | -0.11 | -0.20 | 0.16 | 0.25 | 0.17 | 0.18 | -0.04 | 0.36 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.16 | 1.12 | -5.51% | 8.11% | 64.4% |
| 2 | -0.74 | 1.12 | -1.80% | 4.27% | 33.9% |
| 5 | -0.31 | 1.03 | -0.75% | 2.93% | 23.3% |
| 10 | -0.09 | 0.92 | -0.20% | 2.14% | 17.0% |
| 20 | -0.07 | 0.68 | -0.16% | 1.54% | 12.2% |
| 40 | -0.18 | 0.37 | -0.44% | 1.13% | 8.9% |
| 60 | -0.28 | 0.19 | -0.71% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.00 | -0.03 | -0.17 | -0.11 | -0.05 | -0.15 | -0.03 | -0.07 | -0.00 | 0.08 | 0.13 | 0.10 | 0.11 | 0.09 | 0.05 | -0.09 | -0.05 | -0.15 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 1.11 | -3.63 | 1.11 | -3.63 | 1.42 | 0.41 |
| 2013 | -0.33 | 1.26 | -4.36 | 1.26 | -4.36 | -0.90 | -2.10 |
| 2014 | -0.00 | 0.66 | -3.86 | 0.66 | -3.86 | 1.18 | 0.16 |
| 2015 | 0.27 | 2.13 | -1.96 | 2.13 | -1.96 | -0.42 | -1.18 |
| 2016 | -0.51 | -0.11 | -3.98 | -0.11 | -3.98 | 0.17 | -0.84 |
| 2017 | -0.09 | -0.02 | -4.54 | -0.02 | -4.54 | 1.09 | 0.22 |
| 2018 | 0.11 | 1.22 | -3.22 | 1.22 | -3.22 | -0.87 | -1.76 |
| 2019 | -0.56 | -1.40 | -6.15 | -1.40 | -6.15 | 0.75 | -0.08 |
| 2020 | 0.40 | 2.81 | 1.26 | 2.81 | 1.26 | 1.61 | 1.19 |
| 2021 | 0.04 | 1.67 | -1.78 | 1.67 | -1.78 | 1.54 | 0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.12

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 2.78% against 2.86%).
- Against the market: long side 1.85% a year (Sharpe 0.82), short side 1.00% (Sharpe 0.49; positive = its names lagged the market); long share 65%. Raw: long 9.74%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.58% | 0.84 | 0.67 |
| mid | 45% | 1.28% | 0.99 | 0.33 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCR@2004-01-02 | TPC | 0.061% | 2.1% | 2517 |
| WATT@2014-03-28 | WATT | 0.057% | 2.0% | 595 |
| CVM@2004-01-02 | CVM | 0.051% | 1.8% | 587 |
| ICPT@2012-10-11 | ICPT | -0.050% | -1.7% | 297 |
| FLXN@2014-02-12 |  | 0.049% | 1.7% | 1170 |
| HOLI@2008-08-01 | HOLI | 0.048% | 1.7% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.046% | -1.6% | 901 |
| CHRS@2014-11-06 | CHRS | 0.045% | 1.6% | 1490 |
| CCXI@2012-02-08 | CCXI | 0.045% | 1.6% | 255 |
| ZAGG@2009-11-10 | ZAGG | 0.044% | 1.5% | 1085 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00175 | 281.1% | -0.4918% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00162 | 230.9% | 0.3749% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00193 | 171.6% | 0.3310% | 1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00204 | 130.4% | -0.2667% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00131 | 193.5% | 0.2535% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00201 | 119.6% | 0.2403% | 0.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00259 | -87.3% | -0.2264% | -0.8% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00133 | 168.1% | 0.2242% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00186 | 120.1% | -0.2231% | -0.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00255 | -85.4% | 0.2174% | 0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.02 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **81,405**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
