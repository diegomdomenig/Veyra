# r2_pr20_semibeta_spread__mc_corr_n

ρN ⟂ ρ (semicorrelation), exact centring, monthly formation.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.26 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 12% / -14% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / 0.30% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.33 |
| residual Sharpe after momentum and reversal | -0.26 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.35 |
| rank IC x 100 | 0.25 | 0.45 |
| IC t-stat | 2.44 | 3.46 |
| P&L t-stat, gross, unsmoothed | 0.61 | 1.01 |
| Sharpe, gross, best-net half-life | 0.19 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.07 |
| best-net half-life | 60 | 5 |
| style R² | 0.37 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **-0.26** | 0.22 | 0.17 | 0.31 |
| unsmoothed (h0) | 0.20 | -0.26 | 0.22 | 0.17 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.08 | 0.25 | 0.14 | -0.14 | 0.09 | 0.43 | -0.15 | 0.38 | -0.04 | -0.25 | -0.17 | -0.23 | -0.12 | 0.34 | 0.37 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.20 | -0.31% | 0.47% | 3.7% |
| 2 | -0.15 | 0.17 | -0.31% | 0.41% | 3.2% |
| 5 | -0.15 | 0.17 | -0.29% | 0.37% | 3.0% |
| 10 | -0.15 | 0.16 | -0.29% | 0.34% | 2.7% |
| 20 | -0.15 | 0.15 | -0.28% | 0.31% | 2.5% |
| 40 | -0.12 | 0.18 | -0.21% | 0.29% | 2.3% |
| 60 | -0.10 | 0.19 | -0.19% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.22 | 0.22 | 0.21 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.17 | 0.17 | 0.17 | 0.16 | 0.15 | 0.16 | 0.15 | 0.16 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.13 | -0.34 | 0.13 | -0.34 | -0.45 | -0.80 |
| 2013 | 0.25 | 0.33 | -0.22 | 0.33 | -0.22 | 0.48 | 0.07 |
| 2014 | -0.20 | -0.85 | -1.32 | -0.85 | -1.32 | -0.71 | -1.09 |
| 2015 | -0.14 | -0.88 | -1.32 | -0.88 | -1.32 | -1.12 | -1.52 |
| 2016 | 0.04 | -1.01 | -1.34 | -1.01 | -1.34 | -1.64 | -1.91 |
| 2017 | 0.99 | 1.61 | 1.20 | 1.61 | 1.20 | 2.00 | 1.73 |
| 2018 | -0.51 | -1.94 | -2.46 | -1.94 | -2.46 | -1.22 | -1.61 |
| 2019 | 0.46 | 1.78 | 1.30 | 1.78 | 1.30 | 1.67 | 1.31 |
| 2020 | 0.72 | 1.26 | 1.04 | 1.26 | 1.04 | 1.16 | 0.89 |
| 2021 | 0.84 | 0.34 | 0.09 | 0.34 | 0.09 | 0.62 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: -27% of the gross P&L (12% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.38% against 0.41%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side 0.32% (Sharpe 0.32; positive = its names lagged the market); long share 18%. Raw: long 7.94%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -103% | -0.42% | -0.41 | 0.34 |
| mid | 125% | 0.51% | 0.50 | 0.34 |
| high | 78% | 0.32% | 0.35 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.032% | 7.7% | 2517 |
| STMP@2004-01-02 |  | -0.031% | -7.5% | 2475 |
| PI@2016-07-21 | PI | 0.030% | 7.4% | 1113 |
| AVII@2004-01-02 | SRPT | -0.030% | -7.3% | 2328 |
| RCII@2004-01-02 | RCII | -0.030% | -7.3% | 2517 |
| TDSC@2004-01-02 | DDD | -0.029% | -7.0% | 2434 |
| SHOP@2015-05-21 | SHOP | 0.028% | 6.8% | 1407 |
| STM@2004-01-02 | STM | 0.028% | 6.7% | 2517 |
| SSYS@2004-01-02 | SSYS | -0.027% | -6.6% | 2517 |
| INFN@2007-06-07 | INFN | -0.027% | -6.6% | 1909 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00076 | 281.1% | 0.2131% | 5.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00117 | 168.1% | 0.1959% | 4.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00104 | 171.6% | 0.1783% | 4.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1496% | -3.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00134 | 110.5% | 0.1485% | 3.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00115 | 121.7% | 0.1396% | 3.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00067 | 193.5% | 0.1302% | 3.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00131 | 98.0% | -0.1287% | -3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00052 | 230.9% | 0.1205% | 2.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00109 | 108.0% | 0.1179% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.32 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **10,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
