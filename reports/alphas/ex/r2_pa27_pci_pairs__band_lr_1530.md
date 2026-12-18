# r2_pa27_pci_pairs__band_lr_1530

__band_lr with M^ after a provisional update at 15:30 of t.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.75** |
| Sharpe, gross, unsmoothed | 1.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.66 / 1.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.73 / 1.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.56 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 16.4% |
| cost-model cost a year | 5.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.96% / 0.75% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.75 | 1.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.75 | 1.59 |
| residual Sharpe after momentum and reversal | 1.66 | 1.51 |
| Sharpe, gross, returns clipped at ±30% | 1.73 | 1.57 |
| rank IC x 100 | 0.36 | 0.32 |
| IC t-stat | 2.64 | 2.19 |
| P&L t-stat, gross, unsmoothed | 4.56 | 4.21 |
| Sharpe, gross, best-net half-life | 1.25 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.23 |
| best-net half-life | 5 | 20 |
| style R² | 0.21 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.75 | **1.66** | -0.08 | 0.30 | 0.26 |
| unsmoothed (h0) | 1.75 | 1.66 | -0.08 | 0.30 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.21 | -0.04 | -0.04 | 0.03 | 0.14 | -0.24 | -0.26 | -0.06 | -0.23 | 0.15 | 0.19 | 0.12 | 0.16 | -0.09 | 0.21 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 1.75 | -1.81% | 5.63% | 44.7% |
| 2 | 0.17 | 1.54 | 0.39% | 2.81% | 22.3% |
| 5 | 0.18 | 1.25 | 0.40% | 2.07% | 16.4% |
| 10 | 0.02 | 0.93 | 0.05% | 1.67% | 13.3% |
| 20 | 0.11 | 0.78 | 0.24% | 1.18% | 9.3% |
| 40 | 0.05 | 0.54 | 0.11% | 0.82% | 6.5% |
| 60 | -0.12 | 0.29 | -0.28% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.24 | 0.08 | -0.01 | 0.01 | -0.00 | -0.04 | -0.11 | -0.04 | -0.06 | 0.00 | -0.03 | 0.03 | -0.09 | -0.12 | -0.09 | -0.08 | -0.04 | 0.03 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 4.47 | 0.66 | 4.47 | 0.66 | 3.44 | 2.12 |
| 2013 | 0.36 | 1.75 | -2.36 | 1.75 | -2.36 | 1.41 | -0.32 |
| 2014 | 0.86 | 1.13 | -2.10 | 1.13 | -2.10 | -0.15 | -1.59 |
| 2015 | -0.07 | 1.15 | -1.84 | 1.15 | -1.84 | 0.07 | -1.08 |
| 2016 | 0.18 | 1.65 | -1.00 | 1.65 | -1.00 | 1.22 | 0.11 |
| 2017 | 0.81 | 1.91 | -1.05 | 1.91 | -1.05 | 1.88 | 0.63 |
| 2018 | -0.26 | 0.44 | -2.76 | 0.44 | -2.76 | 0.28 | -1.03 |
| 2019 | -0.22 | -0.36 | -3.27 | -0.36 | -3.27 | 0.03 | -1.09 |
| 2020 | 1.00 | 4.06 | 2.63 | 4.06 | 2.63 | 2.79 | 2.19 |
| 2021 | 0.12 | 0.78 | -1.38 | 0.78 | -1.38 | 1.07 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.75

- Top 1% of name-days: 51% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.73 (return a year 3.93% against 4.08%).
- Against the market: long side 2.38% a year (Sharpe 0.92), short side 1.70% (Sharpe 0.65; positive = its names lagged the market); long share 58%. Raw: long 10.26%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.45% | 1.04 | 0.28 |
| mid | 30% | 1.23% | 0.78 | 0.32 |
| high | 34% | 1.40% | 1.03 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TKR@2004-01-02 | TKR | 0.152% | 3.7% | 939 |
| MPWR@2004-11-19 | MPWR | 0.137% | 3.4% | 1452 |
| INSM@2004-01-02 | INSM | 0.119% | 2.9% | 669 |
| CRC@2014-12-01 | CRC | 0.109% | 2.7% | 201 |
| SLAB@2004-01-02 | SLAB | 0.106% | 2.6% | 1346 |
| CHCO@2004-01-02 | CHCO | 0.105% | 2.6% | 1852 |
| BAS@2005-12-09 | BAS | 0.103% | 2.5% | 517 |
| ONNN@2004-01-02 | ON | -0.101% | -2.5% | 1206 |
| WERN@2004-01-02 | WERN | 0.097% | 2.4% | 1121 |
| FCNCA@2004-01-02 | FCNCA | -0.093% | -2.3% | 1477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00828 | 119.6% | 0.9905% | 2.4% |  |
| 2020-03-26 | SLAB@2004-01-02 | SLAB | 0.06035 | 11.3% | 0.6833% | 1.7% |  |
| 2020-03-24 | NDSN@2004-01-02 | NDSN | 0.03465 | 19.7% | 0.6826% | 1.7% |  |
| 2020-03-24 | ONNN@2004-01-02 | ON | -0.03231 | 20.5% | -0.6636% | -1.6% |  |
| 2020-03-24 | ICHR@2016-12-09 | ICHR | 0.05605 | 11.7% | 0.6579% | 1.6% |  |
| 2020-03-24 | VAR@2004-01-02 | VAR | -0.04688 | 13.9% | -0.6531% | -1.6% |  |
| 2020-03-26 | SANM@2004-01-02 | SANM | -0.06360 | 10.2% | -0.6466% | -1.6% |  |
| 2020-04-06 | PCTY@2014-03-19 | PCTY | 0.05682 | 11.3% | 0.6410% | 1.6% |  |
| 2020-03-24 | RHI@2004-01-02 | RHI | 0.04213 | 14.7% | 0.6176% | 1.5% |  |
| 2020-04-06 | WFC@2004-01-02 | WFC | 0.06361 | 9.1% | 0.5820% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.13 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **69,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
