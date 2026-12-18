# r2_pa27_pci_pairs__blend_1530

Equal blend of the ranks of __band_lr_1530 (the AR state on partial pairs) and __dm5_1530 (the change of M^ on the main's pairs), names with either (union).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.71** |
| Sharpe, gross, unsmoothed | 1.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.69 / 1.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.75 / 1.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.37 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.60 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 14.3% |
| cost-model cost a year | 4.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 0.78% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.71 | 1.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.71 | 1.58 |
| residual Sharpe after momentum and reversal | 1.69 | 1.62 |
| Sharpe, gross, returns clipped at ±30% | 1.75 | 1.62 |
| rank IC x 100 | 0.44 | 0.44 |
| IC t-stat | 3.89 | 3.65 |
| P&L t-stat, gross, unsmoothed | 4.37 | 4.18 |
| Sharpe, gross, best-net half-life | 1.12 | 1.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.42 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.71 | **1.69** | 0.01 | 0.47 | 0.56 |
| unsmoothed (h0) | 1.71 | 1.69 | 0.01 | 0.47 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.30 | -0.03 | -0.07 | 0.06 | 0.20 | -0.35 | -0.43 | -0.08 | -0.29 | 0.18 | 0.26 | 0.17 | 0.20 | -0.07 | 0.42 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | 1.71 | -3.73% | 7.46% | 59.2% |
| 2 | -0.48 | 1.59 | -1.03% | 4.21% | 33.4% |
| 5 | -0.10 | 1.54 | -0.21% | 3.08% | 24.4% |
| 10 | 0.06 | 1.40 | 0.13% | 2.41% | 19.1% |
| 20 | 0.12 | 1.12 | 0.25% | 1.81% | 14.3% |
| 40 | -0.00 | 0.73 | -0.01% | 1.36% | 10.8% |
| 60 | -0.01 | 0.61 | -0.03% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.11 | 0.12 | 0.07 | 0.04 | -0.03 | -0.04 | 0.02 | 0.03 | 0.02 | 0.04 | 0.03 | 0.03 | 0.01 | 0.03 | 0.06 | 0.06 | 0.01 | -0.07 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 3.31 | -2.33 | 3.31 | -2.33 | 2.78 | 1.85 |
| 2013 | 0.56 | 3.04 | -4.86 | 3.04 | -4.86 | 1.29 | -0.44 |
| 2014 | 0.21 | 0.08 | -6.09 | 0.08 | -6.09 | -1.19 | -2.53 |
| 2015 | 0.66 | 3.58 | -2.58 | 3.58 | -2.58 | -0.39 | -1.87 |
| 2016 | 0.30 | 1.87 | -3.14 | 1.87 | -3.14 | 2.43 | 1.06 |
| 2017 | 0.71 | 3.69 | -2.77 | 3.69 | -2.77 | 0.79 | -0.77 |
| 2018 | 0.00 | 1.09 | -5.27 | 1.09 | -5.27 | -1.15 | -2.74 |
| 2019 | -0.04 | 0.08 | -5.15 | 0.08 | -5.15 | 0.80 | -0.62 |
| 2020 | 1.06 | 2.71 | 1.38 | 2.71 | 1.38 | 2.51 | 2.06 |
| 2021 | 0.29 | 1.24 | -1.47 | 1.24 | -1.47 | 1.63 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.71

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.75 (return a year 3.92% against 3.99%).
- Against the market: long side 2.44% a year (Sharpe 1.45), short side 1.55% (Sharpe 1.02; positive = its names lagged the market); long share 61%. Raw: long 10.32%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.67% | 1.69 | 0.28 |
| mid | 26% | 1.06% | 0.91 | 0.33 |
| high | 32% | 1.26% | 1.24 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.082% | -2.1% | 1105 |
| SAH@2004-01-02 | SAH | 0.052% | 1.3% | 2349 |
| CENX@2004-01-02 | CENX | 0.050% | 1.3% | 1254 |
| GCO@2004-01-02 | GCO | 0.040% | 1.0% | 2265 |
| TSRO@2012-06-28 | TSRO | 0.040% | 1.0% | 763 |
| MTW@2004-01-02 | MTW | 0.039% | 1.0% | 2366 |
| GES@2004-01-02 | GES | 0.035% | 0.9% | 1572 |
| PBCT@2007-05-14 | PBCT | 0.035% | 0.9% | 2517 |
| SSP@2004-01-02 | SSP | 0.034% | 0.8% | 1383 |
| FOE@2004-01-02 | FOE | 0.033% | 0.8% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00211 | 119.6% | 0.2529% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00172 | 121.7% | 0.2089% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00138 | 124.5% | 0.1722% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1583% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00145 | 108.0% | 0.1566% | 0.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00230 | -64.1% | -0.1473% | -0.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00196 | 74.1% | 0.1455% | 0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00182 | 74.6% | -0.1360% | -0.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00128 | 106.0% | 0.1359% | 0.3% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00265 | 51.2% | -0.1357% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.26 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **69,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
