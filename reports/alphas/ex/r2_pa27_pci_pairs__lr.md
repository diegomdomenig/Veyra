# r2_pa27_pci_pairs__lr

PA27 with pairs also passing the likelihood-ratio test against a pure random walk (5% value simulated under the same pipeline).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 13% / 18% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / -0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.09 |
| residual Sharpe after momentum and reversal | 1.17 | 1.14 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 1.13 |
| rank IC x 100 | 0.05 | 0.02 |
| IC t-stat | 0.42 | 0.12 |
| P&L t-stat, gross, unsmoothed | 3.18 | 3.17 |
| Sharpe, gross, best-net half-life | 0.36 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.17** | -0.20 | 0.24 | 0.35 |
| unsmoothed (h0) | 1.11 | 1.17 | -0.20 | 0.24 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.18 | -0.17 | -0.03 | 0.04 | 0.05 | -0.72 | -0.02 | -0.32 | -0.20 | 0.32 | 0.34 | 0.26 | 0.26 | -0.29 | 0.61 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 1.11 | -2.09% | 4.28% | 33.9% |
| 2 | -0.21 | 0.91 | -0.45% | 2.15% | 17.0% |
| 5 | -0.19 | 0.66 | -0.41% | 1.59% | 12.6% |
| 10 | -0.21 | 0.49 | -0.46% | 1.28% | 10.2% |
| 20 | -0.13 | 0.37 | -0.30% | 0.91% | 7.2% |
| 40 | -0.03 | 0.35 | -0.06% | 0.66% | 5.2% |
| 60 | 0.03 | 0.36 | 0.08% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.01 | -0.07 | -0.10 | -0.09 | -0.13 | -0.14 | -0.12 | -0.18 | -0.15 | -0.12 | -0.18 | -0.12 | -0.18 | -0.21 | -0.18 | -0.13 | -0.16 | -0.23 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 3.22 | 0.60 | 3.22 | 0.60 | 1.48 | 1.11 |
| 2013 | 0.18 | 2.50 | -1.52 | 2.50 | -1.52 | 0.70 | 0.18 |
| 2014 | 0.36 | 0.93 | -2.55 | 0.93 | -2.55 | -0.89 | -1.45 |
| 2015 | -0.71 | -1.04 | -3.73 | -1.04 | -3.73 | -1.08 | -1.52 |
| 2016 | 0.02 | 0.90 | -1.70 | 0.90 | -1.70 | 1.51 | 1.07 |
| 2017 | 0.44 | 1.45 | -1.50 | 1.45 | -1.50 | 0.46 | -0.06 |
| 2018 | -0.50 | -0.24 | -3.15 | -0.24 | -3.15 | -0.51 | -0.98 |
| 2019 | -0.13 | -0.22 | -2.77 | -0.22 | -2.77 | 0.72 | 0.37 |
| 2020 | 0.47 | 2.42 | 1.42 | 2.42 | 1.42 | 0.87 | 0.69 |
| 2021 | -0.12 | 1.01 | -1.19 | 1.01 | -1.19 | -0.05 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 53% of the gross P&L (13% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 2.52% against 2.43%).
- Against the market: long side 1.50% a year (Sharpe 0.66), short side 0.94% (Sharpe 0.45; positive = its names lagged the market); long share 62%. Raw: long 9.38%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.21% | 1.00 | 0.29 |
| mid | 21% | 0.50% | 0.43 | 0.32 |
| high | 30% | 0.73% | 0.60 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICHR@2016-12-09 | ICHR | 0.119% | 4.9% | 801 |
| AZPN@2004-01-02 | AZPN | 0.075% | 3.1% | 1522 |
| INSM@2004-01-02 | INSM | 0.069% | 2.8% | 901 |
| GPN@2004-01-02 | GPN | 0.064% | 2.6% | 1439 |
| HTI@2004-11-01 | HALO | 0.060% | 2.5% | 994 |
| MRTN@2004-01-02 | MRTN | 0.060% | 2.4% | 1086 |
| SSP@2004-01-02 | SSP | 0.059% | 2.4% | 506 |
| ITT@2004-01-02 | ITT | 0.058% | 2.4% | 1991 |
| BCEI@2011-12-15 | BCEI | -0.057% | -2.3% | 695 |
| NFX@2004-01-02 |  | -0.057% | -2.3% | 1273 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | SSP@2004-01-02 | SSP | 0.02469 | 35.1% | 0.8676% | 3.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00533 | 119.6% | 0.6373% | 2.6% |  |
| 2020-04-06 | ICHR@2016-12-09 | ICHR | 0.01802 | 29.7% | 0.5357% | 2.2% |  |
| 2020-03-19 | ESGR@2004-01-02 | ESGR | -0.01138 | 31.7% | -0.3610% | -1.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00462 | 76.2% | -0.3517% | -1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00284 | 120.1% | -0.3409% | -1.4% |  |
| 2020-04-03 | SSP@2004-01-02 | SSP | 0.02201 | -15.2% | -0.3348% | -1.4% |  |
| 2020-04-06 | GTN@2004-01-02 | GTN | -0.02469 | 13.0% | -0.3200% | -1.3% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00382 | 80.4% | -0.3071% | -1.3% |  |
| 2020-04-06 | IBP@2014-02-13 | IBP | 0.01395 | 21.2% | 0.2954% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | 0.13 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **67,615**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
