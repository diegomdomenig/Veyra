# r2_an14_rc_valuation_vs_fundamental__f_up

Upgrades with a raised target (cell F, up leg) against every other universe name at 0 (ungated rank), DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 197% / 23% / 30% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -1.04 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0052 / 1.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.60 |
| residual Sharpe after momentum and reversal | 0.96 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.65 |
| rank IC x 100 | -0.14 | 0.09 |
| IC t-stat | -1.04 | 0.78 |
| P&L t-stat, gross, unsmoothed | 3.03 | 2.17 |
| Sharpe, gross, best-net half-life | 0.91 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.96** | 0.07 | -0.05 | 0.06 |
| unsmoothed (h0) | 0.91 | 0.96 | 0.07 | -0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.12 | 0.15 | -0.07 | 0.08 | 0.29 | -0.03 | -0.05 | 0.20 | -0.12 | -0.06 | -0.02 | -0.00 | 0.04 | 0.20 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.91 | 0.32% | 0.90% | 7.2% |
| 2 | 0.15 | 0.73 | 0.24% | 0.66% | 5.3% |
| 5 | 0.15 | 0.68 | 0.24% | 0.58% | 4.6% |
| 10 | 0.18 | 0.68 | 0.28% | 0.52% | 4.1% |
| 20 | 0.33 | 0.79 | 0.51% | 0.45% | 3.6% |
| 40 | 0.42 | 0.86 | 0.58% | 0.36% | 2.9% |
| 60 | 0.49 | 0.91 | 0.68% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.13 | -0.13 | -0.13 | -0.13 | -0.13 | -0.15 | -0.16 | -0.17 | -0.18 | -0.15 | -0.17 | -0.15 | -0.13 | -0.13 | -0.11 | -0.09 | -0.14 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.71 | -0.07 | 0.71 | -0.07 | 0.65 | 0.15 |
| 2013 | 0.15 | 2.22 | 1.25 | 2.22 | 1.25 | 1.62 | 1.07 |
| 2014 | -0.28 | 0.51 | -0.46 | 0.51 | -0.46 | 0.78 | 0.21 |
| 2015 | -0.05 | 1.88 | 1.11 | 1.88 | 1.11 | 0.21 | -0.29 |
| 2016 | 0.20 | -0.34 | -1.04 | -0.34 | -1.04 | -0.83 | -1.23 |
| 2017 | -0.74 | -0.93 | -1.58 | -0.93 | -1.58 | -0.45 | -0.87 |
| 2018 | -0.43 | 1.69 | 1.02 | 1.69 | 1.02 | 2.12 | 1.71 |
| 2019 | -0.32 | 1.27 | 0.55 | 1.27 | 0.55 | 1.51 | 1.10 |
| 2020 | -0.18 | 0.50 | -0.07 | 0.50 | -0.07 | 0.67 | 0.34 |
| 2021 | -0.21 | 1.73 | 1.07 | 1.73 | 1.07 | 2.75 | 2.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 197% of the gross P&L (23% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.48% against 1.45%).
- Against the market: long side 1.20% a year (Sharpe 0.59), short side 0.24% (Sharpe 0.21; positive = its names lagged the market); long share 84%. Raw: long 8.26%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.40% | 0.51 | 0.16 |
| mid | 36% | 0.53% | 0.54 | 0.28 |
| high | 36% | 0.52% | 0.42 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWTR@2013-11-07 | TWTR | 0.102% | 7.0% | 1650 |
| ARWR@2004-09-03 | ARWR | 0.080% | 5.5% | 1411 |
| AMD@2004-01-02 | AMD | 0.061% | 4.2% | 1379 |
| CD@2004-01-02 | CAR | 0.061% | 4.2% | 2364 |
| XENT@2014-07-24 | XENT | 0.060% | 4.1% | 1463 |
| NVAX@2004-01-02 | NVAX | 0.060% | 4.1% | 985 |
| VRX@2004-01-02 | BHC | 0.059% | 4.0% | 2364 |
| CVNA@2017-04-28 | CVNA | 0.054% | 3.7% | 903 |
| APA@2004-01-02 | APA | -0.053% | -3.6% | 2343 |
| BCRX@2004-01-02 | BCRX | -0.052% | -3.6% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-07 | MTSI@2012-03-15 | MTSI | 0.00981 | -36.7% | -0.3601% | -2.5% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00485 | -71.0% | -0.3445% | -2.4% |  |
| 2018-06-18 | ARWR@2004-09-03 | ARWR | 0.01411 | 24.0% | 0.3391% | 2.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00308 | 108.3% | 0.3337% | 2.3% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00378 | 62.5% | 0.2366% | 1.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00212 | 95.2% | 0.2021% | 1.4% |  |
| 2018-05-31 | GM@2010-11-18 | GM | 0.01568 | 12.9% | 0.2018% | 1.4% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.00472 | 42.6% | 0.2011% | 1.4% |  |
| 2018-06-21 | DRI@2004-01-02 | DRI | 0.01345 | 14.8% | 0.1988% | 1.4% |  |
| 2017-09-25 | FSLR@2006-11-17 | FSLR | 0.02230 | -8.8% | -0.1965% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.12 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **89,861**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
