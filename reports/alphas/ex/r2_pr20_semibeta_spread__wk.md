# r2_pr20_semibeta_spread__wk

As the main one on overlapping 5-session returns over 504 sessions.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.15 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.00 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2027% / 13% / -208% |
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -1.21 |
| IC t-stat (Newey-West, 10 lags) | -3.55 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0059 / -3.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.12% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.00 |
| residual Sharpe after momentum and reversal | 0.15 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | -0.04 |
| rank IC x 100 | -0.59 | -0.65 |
| IC t-stat | -3.55 | -3.60 |
| P&L t-stat, gross, unsmoothed | 0.10 | 0.01 |
| Sharpe, gross, best-net half-life | 0.04 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.20 |
| best-net half-life | 0 | 0 |
| style R² | 0.69 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **0.15** | -0.53 | 0.25 | 0.65 |
| unsmoothed (h0) | 0.04 | 0.15 | -0.53 | 0.25 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.25 | -0.08 | -0.02 | 0.03 | 0.18 | -0.73 | -0.29 | -0.31 | -0.19 | 0.26 | 0.35 | 0.22 | 0.31 | -0.14 | 0.69 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.04 | -0.64% | 0.51% | 4.0% |
| 2 | -0.24 | -0.03 | -0.75% | 0.40% | 3.2% |
| 5 | -0.27 | -0.08 | -0.84% | 0.35% | 2.8% |
| 10 | -0.31 | -0.12 | -0.94% | 0.32% | 2.5% |
| 20 | -0.33 | -0.15 | -1.01% | 0.30% | 2.4% |
| 40 | -0.36 | -0.18 | -1.07% | 0.28% | 2.3% |
| 60 | -0.40 | -0.22 | -1.17% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.61 | -0.62 | -0.62 | -0.62 | -0.63 | -0.64 | -0.64 | -0.64 | -0.65 | -0.65 | -0.65 | -0.66 | -0.65 | -0.65 | -0.66 | -0.67 | -0.67 | -0.67 | -0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.70 | -0.10 | -0.39 | -0.10 | -0.39 | -0.10 | -0.39 |
| 2013 | -0.60 | -0.66 | -1.03 | -0.66 | -1.03 | -0.66 | -1.03 |
| 2014 | -0.33 | 0.05 | -0.31 | 0.05 | -0.31 | 0.05 | -0.31 |
| 2015 | -2.07 | -1.56 | -1.76 | -1.56 | -1.76 | -1.56 | -1.76 |
| 2016 | 0.28 | 1.98 | 1.67 | 1.98 | 1.67 | 1.98 | 1.67 |
| 2017 | -0.34 | -0.28 | -0.59 | -0.28 | -0.59 | -0.28 | -0.59 |
| 2018 | -0.76 | -0.04 | -0.35 | -0.04 | -0.35 | -0.04 | -0.35 |
| 2019 | -0.12 | 0.46 | 0.26 | 0.46 | 0.26 | 0.46 | 0.26 |
| 2020 | -0.72 | 0.78 | 0.62 | 0.78 | 0.62 | 0.78 | 0.62 |
| 2021 | -0.55 | -0.74 | -0.97 | -0.74 | -0.97 | -0.74 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: 2027% of the gross P&L (13% of the absolute contributions); top 10 names: -208%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.12%).
- Against the market: long side 0.24% a year (Sharpe 0.13), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 206%. Raw: long 8.10%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.00% | -0.00 | 0.35 |
| mid | 53% | 0.06% | 0.05 | 0.34 |
| high | 49% | 0.06% | 0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.053% | -46.1% | 985 |
| IMMU@2004-01-02 |  | -0.045% | -39.1% | 926 |
| DY@2004-01-02 | DY | -0.043% | -37.0% | 2517 |
| GME@2004-01-02 | GME | -0.038% | -32.7% | 2285 |
| PENN@2004-01-02 | PENN | 0.037% | 32.3% | 2517 |
| SIG@2004-11-16 | SIG | 0.035% | 30.5% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.034% | -29.3% | 1824 |
| TGH@2007-10-10 | TGH | -0.034% | -29.3% | 2517 |
| TSE@2014-06-12 | TSE | -0.033% | -28.6% | 1471 |
| AXSM@2015-11-19 | AXSM | -0.033% | -28.5% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00109 | 230.9% | 0.2527% | 22.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00146 | 170.8% | 0.2496% | 21.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00150 | 140.1% | -0.2103% | -18.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00110 | 145.0% | -0.1600% | -13.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1589% | 13.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1498% | 13.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00117 | 121.7% | 0.1422% | 12.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1361% | -11.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1356% | 11.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00103 | 130.0% | 0.1337% | 11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.60 | -0.60 | -0.66 |

## Trials

Trials in this window, every evaluation counted: **5,126**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
