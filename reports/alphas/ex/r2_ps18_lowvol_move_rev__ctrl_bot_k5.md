# r2_ps18_lowvol_move_rev__ctrl_bot_k5

Plain control, k = 5, less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.24 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.58 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 13.2% |
| cost-model cost a year | 6.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.29% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.62 |
| residual Sharpe after momentum and reversal | -0.24 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.65 |
| rank IC x 100 | -0.08 | -0.05 |
| IC t-stat | -0.77 | -0.39 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.51 |
| Sharpe, gross, best-net half-life | 0.40 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.52 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **-0.24** | -0.00 | 0.87 | 0.89 |
| unsmoothed (h0) | 0.66 | -0.24 | -0.00 | 0.87 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | 0.02 | -0.11 | 0.05 | 0.22 | -0.40 | -0.46 | -0.11 | -0.32 | 0.20 | 0.29 | 0.19 | 0.21 | -0.06 | 0.52 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 0.66 | -5.46% | 7.48% | 59.3% |
| 2 | -0.75 | 0.52 | -2.62% | 4.19% | 33.3% |
| 5 | -0.44 | 0.49 | -1.53% | 3.00% | 23.8% |
| 10 | -0.19 | 0.52 | -0.68% | 2.25% | 17.9% |
| 20 | -0.13 | 0.40 | -0.46% | 1.67% | 13.2% |
| 40 | -0.20 | 0.19 | -0.77% | 1.25% | 9.9% |
| 60 | -0.27 | 0.07 | -1.06% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.10 | -0.17 | -0.23 | -0.23 | -0.18 | -0.13 | -0.05 | -0.01 | 0.08 | 0.10 | 0.06 | 0.02 | -0.08 | -0.02 | 0.00 | -0.06 | -0.06 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.77 | -1.62 | 2.77 | -1.62 | 1.67 | 0.89 |
| 2013 | -0.11 | 1.03 | -3.65 | 1.03 | -3.65 | -1.81 | -2.77 |
| 2014 | -0.19 | -1.02 | -4.37 | -1.02 | -4.37 | -0.45 | -1.09 |
| 2015 | -0.22 | 0.14 | -2.91 | 0.14 | -2.91 | -0.95 | -1.50 |
| 2016 | -0.71 | -2.05 | -5.31 | -2.05 | -5.31 | 0.94 | 0.27 |
| 2017 | 0.06 | 0.17 | -3.34 | 0.17 | -3.34 | 0.82 | 0.08 |
| 2018 | 0.13 | 1.49 | -2.00 | 1.49 | -2.00 | -0.15 | -0.87 |
| 2019 | -0.44 | -0.83 | -4.33 | -0.83 | -4.33 | 1.55 | 0.87 |
| 2020 | 0.21 | 2.08 | 1.10 | 2.08 | 1.10 | 0.78 | 0.52 |
| 2021 | 0.11 | 1.09 | -0.97 | 1.09 | -0.97 | 1.05 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: 87% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.28% against 2.27%).
- Against the market: long side 1.41% a year (Sharpe 0.56), short side 0.86% (Sharpe 0.37; positive = its names lagged the market); long share 62%. Raw: long 9.29%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.99% | 0.43 | 0.66 |
| mid | 57% | 1.28% | 0.77 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.071% | -3.1% | 1187 |
| MXWL@2004-01-02 | MXWL | -0.056% | -2.5% | 901 |
| HOLI@2008-08-01 | HOLI | 0.056% | 2.5% | 2390 |
| CHRS@2014-11-06 | CHRS | 0.055% | 2.4% | 1490 |
| ICPT@2012-10-11 | ICPT | -0.053% | -2.3% | 297 |
| MGNX@2013-10-10 | MGNX | 0.052% | 2.3% | 1648 |
| GCO@2004-01-02 | GCO | 0.050% | 2.2% | 2249 |
| BZH@2004-01-02 | BZH | 0.047% | 2.1% | 2135 |
| BWS@2004-01-02 | CAL | 0.047% | 2.1% | 2517 |
| GTHX@2017-05-17 | GTHX | -0.047% | -2.1% | 860 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00136 | 281.1% | -0.3815% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00167 | 171.6% | 0.2868% | 1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00204 | 119.6% | 0.2439% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2174% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00149 | 145.0% | 0.2160% | 1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00225 | 95.1% | -0.2138% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00186 | 109.7% | 0.2039% | 0.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00220 | -87.3% | -0.1920% | -0.8% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 130.4% | 0.1909% | 0.8% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00224 | 82.0% | 0.1836% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.09 | -1.93 |

## Trials

Trials in this window, every evaluation counted: **19,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
