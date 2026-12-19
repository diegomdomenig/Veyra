# r2_fc33_accruals_at_filing__epos_h5

Doubt test: __epos (eps_sue >= 0) held 5 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.13 / 1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 16% / -27% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 2.09 |
| IC t-stat (Newey-West, 10 lags) | 3.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0119 / 4.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 1.00 |
| residual Sharpe after momentum and reversal | 0.93 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 1.19 |
| rank IC x 100 | 0.27 | 0.35 |
| IC t-stat | 3.96 | 4.76 |
| P&L t-stat, gross, unsmoothed | 3.06 | 3.44 |
| Sharpe, gross, best-net half-life | 0.62 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.93** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.93 | 0.93 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | -0.11 | -0.00 | 0.01 | -0.14 | 0.04 | 0.10 | -0.08 | 0.05 | 0.01 | -0.05 | 0.04 | 0.01 | -0.02 | 0.06 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.93 | -0.90% | 2.65% | 21.0% |
| 2 | -0.30 | 0.82 | -0.46% | 1.64% | 13.0% |
| 5 | -0.24 | 0.72 | -0.38% | 1.43% | 11.4% |
| 10 | -0.36 | 0.57 | -0.58% | 1.35% | 10.7% |
| 20 | -0.33 | 0.42 | -0.57% | 1.09% | 8.7% |
| 40 | 0.21 | 0.61 | 0.35% | 0.41% | 3.2% |
| 60 | 0.24 | 0.62 | 0.41% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.18 | 0.06 | 0.20 | 0.29 | 0.21 | 0.18 | 0.18 | 0.13 | 0.17 | 0.08 | 0.08 | -0.02 | 0.02 | 0.02 | 0.06 | 0.07 | 0.00 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.05 | -1.42 | -0.05 | -1.42 | 0.90 | 0.53 |
| 2013 | -0.05 | 1.79 | -0.29 | 1.79 | -0.29 | 0.20 | -0.35 |
| 2014 | 0.34 | 0.62 | -1.30 | 0.62 | -1.30 | -0.49 | -0.89 |
| 2015 | 0.16 | -0.55 | -1.47 | -0.55 | -1.47 | -0.08 | -0.45 |
| 2016 | 0.47 | 2.69 | 1.22 | 2.69 | 1.22 | 2.01 | 1.56 |
| 2017 | 0.62 | 1.73 | 0.11 | 1.73 | 0.11 | 1.52 | 1.14 |
| 2018 | 0.34 | 1.09 | -0.42 | 1.09 | -0.42 | 0.71 | 0.34 |
| 2019 | 0.25 | 0.03 | -1.55 | 0.03 | -1.55 | 1.43 | 1.04 |
| 2020 | 0.36 | 1.51 | 0.48 | 1.51 | 0.48 | -1.11 | -1.42 |
| 2021 | 0.27 | 1.57 | 0.09 | 1.57 | 0.09 | 1.83 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 18% of the gross P&L (16% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.00% against 1.82%).
- Against the market: long side 1.87% a year (Sharpe 1.10), short side -0.04% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 2.80%, short -0.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.10% | 0.79 | 0.08 |
| mid | 17% | 0.31% | 0.26 | 0.09 |
| high | 22% | 0.40% | 0.39 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.287% | -15.8% | 63 |
| IPAR@2004-01-02 | IPAR | 0.092% | 5.1% | 107 |
| SWKS@2004-01-02 | SWKS | 0.083% | 4.6% | 84 |
| WDC@2004-01-02 | WDC | -0.083% | -4.5% | 62 |
| CNC@2004-01-02 | CNC | -0.080% | -4.4% | 88 |
| RVBD@2006-09-21 | RVBD | -0.078% | -4.3% | 30 |
| GTN@2004-01-02 | GTN | -0.077% | -4.3% | 91 |
| UBNT@2011-10-14 | UI | 0.074% | 4.1% | 100 |
| ERTS@2004-01-02 | EA | -0.070% | -3.9% | 87 |
| AZPN@2004-01-02 | AZPN | -0.070% | -3.9% | 92 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.03853 | 72.0% | -2.7751% | -15.3% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.04820 | -18.3% | -0.8843% | -4.9% |  |
| 2019-02-08 | ERTS@2004-01-02 | EA | -0.04236 | 16.1% | -0.6800% | -3.7% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02620 | 25.9% | -0.6778% | -3.7% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.01091 | -60.9% | 0.6641% | 3.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00771 | 69.6% | -0.5372% | -3.0% |  |
| 2021-10-27 | SCHN@2004-01-02 | SCHN | 0.09042 | -5.6% | -0.5067% | -2.8% |  |
| 2020-08-17 | CLVS@2011-11-16 | CLVS | 0.02377 | 20.1% | 0.4784% | 2.6% |  |
| 2015-05-19 | ICPT@2012-10-11 | ICPT | -0.02897 | -16.1% | 0.4657% | 2.6% |  |
| 2014-03-17 | GTN@2004-01-02 | GTN | 0.04359 | -10.6% | -0.4603% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.01 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **81,713**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
