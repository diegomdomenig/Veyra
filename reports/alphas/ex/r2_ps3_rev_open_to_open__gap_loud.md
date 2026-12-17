# r2_ps3_rev_open_to_open__gap_loud

Minus z_on(t) where 09:30-15:30 dollar volume of t is at or above the median of its own norm (mirror of __gap_quiet).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 4.09 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.53 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 10.2% |
| cost-model cost a year | 2.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.20 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.18 |
| residual Sharpe after momentum and reversal | 0.38 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.25 |
| rank IC x 100 | 0.32 | 0.35 |
| IC t-stat | 4.09 | 3.31 |
| P&L t-stat, gross, unsmoothed | 1.21 | 0.66 |
| Sharpe, gross, best-net half-life | 0.06 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.38** | -0.03 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.38 | -0.03 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.15 | -0.20 | 0.02 | 0.01 | -0.09 | -0.74 | -0.07 | -0.36 | -0.16 | 0.26 | 0.33 | 0.29 | 0.19 | -0.31 | 0.63 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.53 | 0.42 | -18.39% | 19.16% | 152.1% |
| 2 | -4.10 | 0.28 | -8.50% | 8.82% | 70.0% |
| 5 | -2.67 | 0.14 | -5.33% | 5.36% | 42.5% |
| 10 | -1.75 | 0.14 | -3.56% | 3.60% | 28.5% |
| 20 | -1.08 | 0.12 | -2.39% | 2.40% | 19.0% |
| 40 | -0.68 | 0.08 | -1.65% | 1.60% | 12.7% |
| 60 | -0.54 | 0.06 | -1.37% | 1.28% | 10.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.05 | 0.03 | 0.01 | -0.12 | -0.09 | -0.16 | -0.05 | -0.01 | 0.05 | -0.08 | -0.09 | 0.13 | 0.10 | -0.14 | -0.10 | -0.11 | 0.01 | 0.09 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -1.41 | -13.88 | -1.41 | -13.88 | 0.84 | -0.19 |
| 2013 | 0.19 | -1.47 | -14.73 | -1.47 | -14.73 | -0.25 | -1.30 |
| 2014 | 0.70 | 0.39 | -10.81 | 0.39 | -10.81 | 0.57 | -0.22 |
| 2015 | 0.45 | -0.18 | -8.82 | -0.18 | -8.82 | -0.99 | -1.47 |
| 2016 | 0.48 | 1.66 | -6.40 | 1.66 | -6.40 | 2.00 | 1.28 |
| 2017 | 0.33 | 0.70 | -9.84 | 0.70 | -9.84 | -0.42 | -1.18 |
| 2018 | 0.45 | 1.28 | -9.02 | 1.28 | -9.02 | 1.93 | 1.02 |
| 2019 | 0.05 | 0.41 | -9.25 | 0.41 | -9.25 | 0.62 | -0.19 |
| 2020 | 0.51 | 0.80 | -3.55 | 0.80 | -3.55 | -0.47 | -0.82 |
| 2021 | 0.19 | 0.64 | -5.50 | 0.64 | -5.50 | -1.06 | -1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: -57% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.15% against 1.02%).
- Against the market: long side 0.28% a year (Sharpe 0.17), short side 0.74% (Sharpe 0.41; positive = its names lagged the market); long share 27%. Raw: long 8.13%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.17% | -0.14 | 0.33 |
| mid | 78% | 0.80% | 0.61 | 0.33 |
| high | 38% | 0.39% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.057% | 5.6% | 241 |
| GME@2004-01-02 | GME | 0.056% | 5.5% | 1010 |
| LCC@2005-09-27 | AAL | -0.048% | -4.7% | 1288 |
| AMC@2013-12-18 | AMC | -0.048% | -4.7% | 706 |
| NVAX@2004-01-02 | NVAX | 0.047% | 4.6% | 489 |
| JBLU@2004-01-02 | JBLU | -0.046% | -4.5% | 1214 |
| ITCI@2014-01-31 | ITCI | -0.043% | -4.2% | 706 |
| IMMU@2004-01-02 |  | 0.040% | 3.9% | 447 |
| SKYW@2004-01-02 | SKYW | 0.040% | 3.9% | 1298 |
| Z@2011-07-20 | Z | -0.040% | -3.9% | 1203 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00202 | 193.5% | -0.3917% | -3.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00410 | 95.2% | -0.3900% | -3.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00271 | 134.8% | -0.3659% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00182 | 170.8% | -0.3116% | -3.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00248 | 99.8% | 0.2470% | 2.4% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00425 | 57.0% | 0.2422% | 2.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00390 | 55.7% | -0.2170% | -2.1% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00296 | 69.1% | -0.2044% | -2.0% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00277 | 72.4% | -0.2008% | -2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00119 | 168.1% | 0.1996% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.27 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **1,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
