# r2_sh3_svr_band_decomposition__dsv_fast

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; fast band on SH26's directional ratio dsv in place of q*.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / -28% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.31 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.86 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -2.32 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 11.3% |
| cost-model cost a year | 3.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.54 |
| residual Sharpe after momentum and reversal | 0.73 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.69 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.31 | 0.14 |
| P&L t-stat, gross, unsmoothed | 1.97 | 1.62 |
| Sharpe, gross, best-net half-life | 0.53 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.61 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.73** | 0.00 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.66 | 0.73 | 0.00 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | -0.01 | 0.03 | -0.01 | -0.01 | 0.08 | -0.11 | 0.02 | 0.06 | -0.08 | -0.08 | -0.06 | -0.01 | 0.04 | 0.08 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.86 | 0.66 | -5.95% | 6.37% | 50.6% |
| 2 | -3.38 | 0.12 | -3.54% | 3.41% | 27.0% |
| 5 | -2.49 | 0.12 | -2.64% | 2.52% | 20.0% |
| 10 | -1.85 | 0.25 | -2.04% | 2.06% | 16.3% |
| 20 | -1.32 | 0.37 | -1.55% | 1.73% | 13.8% |
| 40 | -0.88 | 0.46 | -1.16% | 1.51% | 12.0% |
| 60 | -0.63 | 0.53 | -0.91% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.06 | -0.13 | -0.12 | -0.10 | -0.06 | -0.07 | -0.10 | -0.05 | -0.02 | 0.01 | 0.02 | 0.01 | 0.02 | 0.00 | -0.02 | -0.03 | -0.05 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.27 | -7.71 | 0.27 | -7.71 | 0.81 | -0.71 |
| 2013 | 0.03 | 0.78 | -8.19 | 0.78 | -8.19 | 0.93 | -0.48 |
| 2014 | 0.36 | 2.62 | -5.04 | 2.62 | -5.04 | 2.71 | 1.42 |
| 2015 | 0.47 | 2.07 | -5.19 | 2.07 | -5.19 | 0.82 | -0.55 |
| 2016 | 0.04 | 1.81 | -4.98 | 1.81 | -4.98 | -0.29 | -1.56 |
| 2017 | 0.37 | 2.70 | -5.48 | 2.70 | -5.48 | 0.59 | -0.91 |
| 2018 | -0.35 | -0.40 | -6.97 | -0.40 | -6.97 | -0.27 | -1.61 |
| 2019 | -0.21 | -1.24 | -7.89 | -1.24 | -7.89 | -0.54 | -1.79 |
| 2020 | -0.00 | 0.47 | -3.67 | 0.47 | -3.67 | 0.92 | 0.25 |
| 2021 | -0.37 | -1.23 | -6.74 | -1.23 | -6.74 | -0.42 | -1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 0.79% against 0.67%).
- Against the market: long side 0.79% a year (Sharpe 1.15), short side -0.14% (Sharpe -0.21; positive = its names lagged the market); long share 122%. Raw: long 8.67%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.07% | -0.10 | 0.35 |
| mid | 39% | 0.26% | 0.37 | 0.34 |
| high | 73% | 0.48% | 0.96 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.041% | -6.1% | 1732 |
| SNTA@2007-02-06 | MDGL | -0.033% | -4.9% | 1287 |
| HP@2004-01-02 | HP | 0.032% | 4.7% | 2517 |
| TLRY@2018-07-19 | TLRY | -0.032% | -4.7% | 576 |
| KPTI@2013-11-06 | KPTI | -0.030% | -4.5% | 1677 |
| YELL@2004-01-02 | YRCW | -0.029% | -4.4% | 1376 |
| ESPR@2013-06-26 | ESPR | -0.029% | -4.3% | 1752 |
| LXU@2004-01-02 | LXU | -0.027% | -4.1% | 1592 |
| STRP@2013-08-01 |  | -0.027% | -4.0% | 555 |
| DBD@2004-01-02 | DBD | 0.026% | 3.9% | 1922 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 230.9% | -0.2424% | -3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00108 | 151.2% | -0.1636% | -2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00101 | 145.0% | -0.1468% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1409% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1395% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00094 | 134.8% | 0.1267% | 1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00099 | 119.6% | -0.1183% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00065 | 170.8% | -0.1115% | -1.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00105 | 106.0% | -0.1113% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00075 | 146.0% | -0.1095% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.18 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **24,726**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
