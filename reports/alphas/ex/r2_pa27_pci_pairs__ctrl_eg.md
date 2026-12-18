# r2_pa27_pci_pairs__ctrl_eg

Control (rx_stat_coint at decision-1 timing): same candidates, Engle-Granger pairs (ADF t <= -3.34, half-life 2-20), each stock's 3 best by ADF t, minus the mean signed spread z at t-1.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 15% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / -0.55% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.88 |
| residual Sharpe after momentum and reversal | 0.77 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.92 |
| rank IC x 100 | -0.03 | -0.06 |
| IC t-stat | -0.25 | -0.57 |
| P&L t-stat, gross, unsmoothed | 2.46 | 2.44 |
| Sharpe, gross, best-net half-life | 0.34 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.77** | -0.11 | 0.26 | 0.34 |
| unsmoothed (h0) | 0.93 | 0.77 | -0.11 | 0.26 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.18 | -0.13 | -0.04 | 0.04 | 0.05 | -0.67 | -0.07 | -0.27 | -0.22 | 0.29 | 0.29 | 0.24 | 0.23 | -0.25 | 0.53 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.93 | -2.15% | 3.66% | 29.0% |
| 2 | -0.36 | 0.81 | -0.65% | 1.86% | 14.8% |
| 5 | -0.19 | 0.76 | -0.32% | 1.40% | 11.1% |
| 10 | -0.19 | 0.60 | -0.34% | 1.16% | 9.2% |
| 20 | -0.08 | 0.51 | -0.14% | 0.85% | 6.8% |
| 40 | -0.09 | 0.34 | -0.19% | 0.64% | 5.0% |
| 60 | -0.04 | 0.34 | -0.08% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.07 | -0.09 | -0.07 | -0.06 | -0.07 | -0.05 | -0.03 | -0.01 | 0.04 | -0.02 | -0.03 | -0.05 | -0.03 | -0.01 | -0.07 | -0.08 | -0.13 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.81 | 0.15 | 2.81 | 0.15 | 1.56 | 1.17 |
| 2013 | 0.16 | 1.61 | -1.83 | 1.61 | -1.83 | 0.69 | 0.07 |
| 2014 | -0.12 | -1.12 | -4.18 | -1.12 | -4.18 | -0.00 | -0.60 |
| 2015 | -0.38 | 0.27 | -2.65 | 0.27 | -2.65 | -2.07 | -2.56 |
| 2016 | 0.10 | 0.36 | -2.11 | 0.36 | -2.11 | 0.94 | 0.45 |
| 2017 | 0.08 | 0.98 | -1.68 | 0.98 | -1.68 | 1.10 | 0.57 |
| 2018 | -0.63 | -1.35 | -4.36 | -1.35 | -4.36 | -0.59 | -1.10 |
| 2019 | -0.11 | -0.29 | -2.90 | -0.29 | -2.90 | 0.44 | 0.03 |
| 2020 | 0.14 | 2.58 | 1.52 | 2.58 | 1.52 | 0.87 | 0.66 |
| 2021 | 0.05 | 1.40 | -0.54 | 1.40 | -0.54 | 0.06 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.74% against 1.75%).
- Against the market: long side 1.27% a year (Sharpe 0.68), short side 0.49% (Sharpe 0.28; positive = its names lagged the market); long share 72%. Raw: long 9.15%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.45% | 0.45 | 0.29 |
| mid | 7% | 0.13% | 0.13 | 0.33 |
| high | 67% | 1.17% | 0.99 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.074% | 4.2% | 648 |
| TEX@2004-01-02 | TEX | 0.067% | 3.8% | 2220 |
| PVAC@2016-12-28 | PVAC | 0.064% | 3.6% | 144 |
| WGO@2004-01-02 | WGO | 0.061% | 3.5% | 889 |
| PBYI@2012-10-19 | PBYI | -0.059% | -3.3% | 659 |
| CNK@2007-04-24 | CNK | 0.052% | 3.0% | 559 |
| BC@2004-01-02 | BC | 0.051% | 2.9% | 1727 |
| BCEI@2011-12-15 | BCEI | -0.049% | -2.8% | 1193 |
| GVA@2004-01-02 | GVA | 0.049% | 2.8% | 1078 |
| CLR@2007-05-15 | CLR | -0.048% | -2.7% | 2455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00589 | 146.0% | 0.8602% | 4.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00643 | 124.5% | 0.8010% | 4.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00346 | 119.6% | 0.4136% | 2.4% |  |
| 2020-03-24 | WHR@2004-01-02 | WHR | 0.01018 | 29.6% | 0.3011% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2899% | -1.7% |  |
| 2020-03-24 | GPS@2004-01-02 | GPS | 0.00909 | 29.5% | 0.2678% | 1.5% |  |
| 2020-03-25 | NNBR@2004-02-06 | NNBR | 0.01384 | 19.0% | 0.2630% | 1.5% |  |
| 2020-04-06 | PRLB@2012-02-24 | PRLB | 0.01704 | 15.2% | 0.2596% | 1.5% |  |
| 2020-03-24 | SUM@2015-03-12 | SUM | 0.00677 | 37.7% | 0.2556% | 1.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00271 | 92.6% | -0.2514% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.08 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **68,091**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
