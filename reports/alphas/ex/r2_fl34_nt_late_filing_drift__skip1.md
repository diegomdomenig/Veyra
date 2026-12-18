# r2_fl34_nt_late_filing_drift__skip1

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; entered one session later (from t0+1: drops the first day after the notice); half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -113% / 41% / -45% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.72 |
| IC t-stat (Newey-West, 10 lags) | -2.30 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0036 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.77% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / 2.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.65 |
| residual Sharpe after momentum and reversal | 0.70 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.63 |
| rank IC x 100 | -0.42 | 0.17 |
| IC t-stat | -2.30 | 1.25 |
| P&L t-stat, gross, unsmoothed | 2.56 | 2.05 |
| Sharpe, gross, best-net half-life | 0.74 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.49 |
| best-net half-life | 5 | 5 |
| style R² | 0.06 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.70** | 0.15 | -0.00 | 0.04 |
| unsmoothed (h0) | 0.76 | 0.70 | 0.15 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.03 | 0.02 | -0.01 | -0.07 | 0.18 | 0.00 | 0.04 | 0.08 | -0.09 | -0.10 | -0.07 | -0.10 | 0.03 | 0.06 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.53 | 0.76 | 1.76% | 0.49% | 3.9% |
| 2 | 0.54 | 0.74 | 1.78% | 0.41% | 3.3% |
| 5 | 0.54 | 0.74 | 1.77% | 0.38% | 3.0% |
| 10 | 0.53 | 0.72 | 1.69% | 0.36% | 2.9% |
| 20 | 0.46 | 0.65 | 1.41% | 0.34% | 2.7% |
| 40 | 0.36 | 0.56 | 1.06% | 0.33% | 2.6% |
| 60 | 0.32 | 0.52 | 0.89% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.43 | -0.40 | -0.39 | -0.38 | -0.38 | -0.37 | -0.38 | -0.37 | -0.36 | -0.36 | -0.34 | -0.35 | -0.35 | -0.33 | -0.34 | -0.34 | -0.36 | -0.36 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | -1.19 | -1.44 | -1.19 | -1.44 | -1.20 | -1.40 |
| 2013 | -0.54 | 1.23 | 0.94 | 1.23 | 0.94 | 1.26 | 1.01 |
| 2014 | -1.13 | 1.79 | 1.54 | 1.79 | 1.54 | 1.72 | 1.51 |
| 2015 | -0.63 | 0.71 | 0.46 | 0.71 | 0.46 | 0.74 | 0.53 |
| 2016 | 0.39 | 0.21 | -0.02 | 0.21 | -0.02 | 0.34 | 0.14 |
| 2017 | -0.22 | 1.81 | 1.56 | 1.81 | 1.56 | 1.76 | 1.54 |
| 2018 | 0.52 | 2.89 | 2.67 | 2.89 | 2.67 | 2.69 | 2.50 |
| 2019 | 0.44 | 0.14 | -0.09 | 0.14 | -0.09 | 0.04 | -0.15 |
| 2020 | -0.14 | 1.22 | 1.02 | 1.22 | 1.02 | 1.25 | 1.08 |
| 2021 | -2.03 | -0.48 | -0.67 | -0.48 | -0.67 | -0.51 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -113% of the gross P&L (41% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.19% against 2.50%).
- Against the market: long side -0.19% a year (Sharpe -0.12), short side 2.67% (Sharpe 0.74; positive = its names lagged the market); long share -8%. Raw: long 7.68%, short -5.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.33% | 0.56 | 0.45 |
| mid | 11% | 0.28% | 0.14 | 0.32 |
| high | 36% | 0.90% | 0.53 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.440% | -17.6% | 547 |
| CWEI@2004-01-02 |  | -0.293% | -11.7% | 1340 |
| NVAX@2004-01-02 | NVAX | -0.284% | -11.3% | 985 |
| SOLR@2008-07-24 |  | 0.205% | 8.2% | 506 |
| OCN@2004-01-02 | OCN | 0.199% | 7.9% | 1125 |
| IRTC@2016-10-20 | IRTC | -0.181% | -7.2% | 1048 |
| TSLA@2010-06-29 | TSLA | -0.175% | -7.0% | 2517 |
| CSC@2004-01-02 |  | -0.171% | -6.8% | 1340 |
| PUMP@2017-03-17 | PUMP | 0.167% | 6.7% | 525 |
| CRS@2004-01-02 | CRS | -0.159% | -6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02615 | 64.9% | -1.6965% | -6.8% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02737 | -36.9% | 1.0101% | 4.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01011 | -92.8% | 0.9375% | 3.7% | yes |
| 2019-03-01 | XON@2013-08-08 | XON | -0.02522 | -36.5% | 0.9207% | 3.7% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.01532 | 45.2% | -0.6928% | -2.8% |  |
| 2016-02-01 | IMA@2004-01-02 | ALR | -0.01504 | 45.5% | -0.6838% | -2.7% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.01415 | -48.0% | 0.6791% | 2.7% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.01571 | -42.6% | 0.6689% | 2.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00877 | 76.2% | -0.6679% | -2.7% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01309 | -49.9% | 0.6535% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.38 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **39,664**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
