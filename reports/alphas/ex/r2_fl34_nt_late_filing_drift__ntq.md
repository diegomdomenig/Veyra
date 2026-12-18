# r2_fl34_nt_late_filing_drift__ntq

FL34 late-filing drift: minus the sum over the firm's NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; NT 10-Q only; half-life 42 sessions, kernel cut at 210.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -93% / 49% / -31% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.26 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.73% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.39% / 2.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.53 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.54 | 0.51 |
| residual Sharpe after momentum and reversal | 0.55 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.54 |
| rank IC x 100 | -0.44 | 0.19 |
| IC t-stat | -2.26 | 1.15 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.67 |
| Sharpe, gross, best-net half-life | 0.53 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.43 |
| best-net half-life | 10 | 10 |
| style R² | 0.05 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.55** | 0.15 | -0.09 | 0.03 |
| unsmoothed (h0) | 0.54 | 0.55 | 0.15 | -0.09 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.01 | 0.04 | -0.01 | -0.05 | 0.14 | 0.09 | 0.03 | 0.07 | -0.09 | -0.08 | -0.08 | -0.11 | -0.02 | 0.05 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.54 | 1.72% | 0.53% | 4.2% |
| 2 | 0.38 | 0.53 | 1.73% | 0.44% | 3.5% |
| 5 | 0.38 | 0.53 | 1.74% | 0.41% | 3.3% |
| 10 | 0.39 | 0.53 | 1.73% | 0.39% | 3.1% |
| 20 | 0.37 | 0.51 | 1.60% | 0.37% | 2.9% |
| 40 | 0.34 | 0.49 | 1.41% | 0.35% | 2.8% |
| 60 | 0.32 | 0.47 | 1.26% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.45 | -0.45 | -0.45 | -0.43 | -0.45 | -0.46 | -0.47 | -0.49 | -0.46 | -0.45 | -0.43 | -0.45 | -0.45 | -0.48 | -0.45 | -0.44 | -0.44 | -0.44 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.89 | -1.72 | -1.92 | -1.72 | -1.92 | -1.80 | -1.95 |
| 2013 | -0.43 | 1.35 | 1.10 | 1.35 | 1.10 | 1.09 | 0.88 |
| 2014 | -0.75 | 1.18 | 0.94 | 1.18 | 0.94 | 1.02 | 0.82 |
| 2015 | -0.38 | 1.02 | 0.84 | 1.02 | 0.84 | 0.98 | 0.83 |
| 2016 | 0.32 | 0.24 | 0.05 | 0.24 | 0.05 | 0.17 | 0.01 |
| 2017 | -0.11 | 0.95 | 0.76 | 0.95 | 0.76 | 1.03 | 0.86 |
| 2018 | 0.33 | 1.97 | 1.80 | 1.97 | 1.80 | 2.03 | 1.88 |
| 2019 | 0.04 | -0.47 | -0.63 | -0.47 | -0.63 | -0.62 | -0.75 |
| 2020 | -0.47 | 1.54 | 1.40 | 1.54 | 1.40 | 1.66 | 1.54 |
| 2021 | -2.11 | -0.17 | -0.30 | -0.17 | -0.30 | -0.02 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -93% of the gross P&L (49% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 2.27% against 2.50%).
- Against the market: long side -0.24% a year (Sharpe -0.14), short side 2.72% (Sharpe 0.57; positive = its names lagged the market); long share -10%. Raw: long 7.63%, short -5.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 2.06% | 0.54 | 0.44 |
| mid | -1% | -0.03% | -0.01 | 0.32 |
| high | 19% | 0.48% | 0.22 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRTC@2016-10-20 | IRTC | -0.421% | -16.8% | 1048 |
| NVAX@2004-01-02 | NVAX | -0.417% | -16.6% | 985 |
| PUMP@2017-03-17 | PUMP | 0.351% | 14.0% | 525 |
| XON@2013-08-08 |  | 0.323% | 12.9% | 1343 |
| WCC@2004-01-02 | WCC | -0.317% | -12.7% | 2517 |
| GVA@2004-01-02 | GVA | -0.292% | -11.7% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.291% | 11.6% | 817 |
| FLR@2004-01-02 | FLR | -0.286% | -11.4% | 2517 |
| SUPN@2012-05-01 | SUPN | -0.282% | -11.3% | 1638 |
| OCN@2004-01-02 | OCN | 0.278% | 11.1% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03147 | 64.9% | -2.0416% | -8.2% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.03764 | 45.2% | -1.7018% | -6.8% |  |
| 2019-04-30 | PI@2016-07-21 | PI | -0.04302 | 34.9% | -1.5009% | -6.0% |  |
| 2019-05-21 | CIR@2004-01-02 | CIR | -0.03684 | 40.2% | -1.4826% | -5.9% |  |
| 2019-03-25 | AVYA@2018-01-17 | AVYA | -0.04450 | 32.6% | -1.4486% | -5.8% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03203 | -41.2% | 1.3181% | 5.3% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.03518 | -36.9% | 1.2983% | 5.2% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | -0.02860 | 40.6% | -1.1612% | -4.6% |  |
| 2019-10-04 | AVYA@2018-01-17 | AVYA | -0.03662 | 30.7% | -1.1255% | -4.5% |  |
| 2019-03-01 | XON@2013-08-08 | XON | -0.03073 | -36.5% | 1.1220% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.37 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **39,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
