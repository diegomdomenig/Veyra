# r2_pr2_lowrisk_short_leg_kink__half_s

Main score in the less liquid half only (ranks 1,001-2,000).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.87 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0051 / 4.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.33% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.27 |
| residual Sharpe after momentum and reversal | 0.41 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.39 |
| rank IC x 100 | 0.42 | 0.59 |
| IC t-stat | 4.87 | 5.27 |
| P&L t-stat, gross, unsmoothed | 1.88 | 0.82 |
| Sharpe, gross, best-net half-life | 0.48 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.01 |
| best-net half-life | 20 | 60 |
| style R² | 0.40 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.41** | -0.04 | 0.22 | 0.16 |
| unsmoothed (h0) | 0.64 | 0.41 | -0.04 | 0.22 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.11 | -0.32 | -0.07 | 0.15 | -0.41 | -0.25 | -0.12 | -0.06 | -0.07 | 0.12 | 0.21 | 0.30 | 0.08 | -0.20 | 0.40 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.64 | -1.57% | 2.69% | 21.3% |
| 2 | -0.22 | 0.60 | -0.46% | 1.48% | 11.7% |
| 5 | -0.02 | 0.61 | -0.04% | 1.08% | 8.6% |
| 10 | 0.08 | 0.58 | 0.16% | 0.84% | 6.7% |
| 20 | 0.08 | 0.48 | 0.18% | 0.65% | 5.2% |
| 40 | 0.04 | 0.36 | 0.11% | 0.51% | 4.1% |
| 60 | 0.04 | 0.32 | 0.09% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.39 | 0.38 | 0.36 | 0.34 | 0.37 | 0.34 | 0.33 | 0.33 | 0.30 | 0.28 | 0.27 | 0.25 | 0.25 | 0.22 | 0.26 | 0.24 | 0.24 | 0.24 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.74 | 2.70 | 0.79 | 2.70 | 0.79 | 1.65 | 1.14 |
| 2013 | 0.45 | -0.86 | -2.84 | -0.86 | -2.84 | 0.16 | -0.34 |
| 2014 | 0.05 | 0.15 | -1.79 | 0.15 | -1.79 | -0.17 | -0.65 |
| 2015 | 0.28 | 0.38 | -1.23 | 0.38 | -1.23 | 0.39 | -0.06 |
| 2016 | 0.56 | 0.26 | -1.27 | 0.26 | -1.27 | 0.76 | 0.34 |
| 2017 | 0.29 | -0.27 | -1.85 | -0.27 | -1.85 | 0.07 | -0.36 |
| 2018 | 0.19 | 0.89 | -0.68 | 0.89 | -0.68 | 1.20 | 0.75 |
| 2019 | 0.60 | 1.63 | 0.14 | 1.63 | 0.14 | 0.68 | 0.28 |
| 2020 | 0.28 | 0.39 | -0.40 | 0.39 | -0.40 | -0.60 | -0.88 |
| 2021 | 0.77 | 1.50 | 0.26 | 1.50 | 0.26 | 1.35 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -53% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.52% against 1.37%).
- Against the market: long side 0.93% a year (Sharpe 0.41), short side 0.43% (Sharpe 0.22; positive = its names lagged the market); long share 68%. Raw: long 8.78%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | 1.65% | 0.80 | 0.65 |
| mid | -21% | -0.28% | -0.20 | 0.35 |
| high | -0% | -0.00% | -0.08 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VECO@2004-01-02 | VECO | 0.055% | 4.0% | 2170 |
| BOOT@2014-10-30 | BOOT | -0.052% | -3.8% | 1369 |
| UCO@2004-01-02 | AROC | -0.052% | -3.8% | 1747 |
| SCS@2004-01-02 | SCS | 0.052% | 3.8% | 2517 |
| UNT@2004-01-02 | UNT | -0.049% | -3.6% | 1929 |
| RRR@2016-04-27 | RRR | -0.049% | -3.5% | 1111 |
| AEL@2004-01-02 | AEL | 0.048% | 3.5% | 2452 |
| BKE@2004-01-02 | BKE | 0.045% | 3.3% | 2430 |
| TITN@2007-12-06 | TITN | 0.044% | 3.2% | 1152 |
| BCEI@2011-12-15 |  | 0.043% | 3.1% | 1103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00713 | 57.0% | 0.4063% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00177 | 193.5% | -0.3430% | -2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00160 | 168.1% | -0.2697% | -2.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00223 | 112.4% | -0.2509% | -1.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00272 | 89.7% | 0.2443% | 1.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00271 | -81.4% | -0.2203% | -1.6% | yes |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00246 | 83.9% | 0.2061% | 1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00175 | 99.8% | 0.1748% | 1.3% |  |
| 2021-06-02 | CNST@2018-07-19 | CNST | 0.00259 | 65.9% | 0.1705% | 1.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00204 | 83.4% | 0.1703% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.41 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **2,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
