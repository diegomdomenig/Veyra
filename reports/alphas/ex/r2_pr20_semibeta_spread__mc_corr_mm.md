# r2_pr20_semibeta_spread__mc_corr_mm

Minus ρM⁻ ⟂ ρ (semicorrelation), exact centring, monthly formation.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 12% / 12% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / 0.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.28 |
| residual Sharpe after momentum and reversal | 0.64 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.22 |
| rank IC x 100 | 0.02 | -0.16 |
| IC t-stat | 0.33 | -1.82 |
| P&L t-stat, gross, unsmoothed | 1.55 | 0.89 |
| Sharpe, gross, best-net half-life | 0.45 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.17 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.64** | -0.06 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.49 | 0.64 | -0.06 | -0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.15 | -0.09 | 0.00 | 0.04 | 0.08 | -0.19 | 0.08 | 0.13 | 0.03 | -0.00 | -0.09 | 0.02 | -0.10 | -0.02 | 0.17 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.49 | 0.00% | 0.45% | 3.5% |
| 2 | 0.01 | 0.46 | 0.01% | 0.39% | 3.1% |
| 5 | 0.02 | 0.45 | 0.03% | 0.36% | 2.9% |
| 10 | 0.04 | 0.45 | 0.06% | 0.33% | 2.6% |
| 20 | 0.03 | 0.42 | 0.04% | 0.31% | 2.4% |
| 40 | -0.06 | 0.31 | -0.09% | 0.29% | 2.3% |
| 60 | -0.14 | 0.22 | -0.21% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.01 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.63 | 0.11 | 0.63 | 0.11 | 0.57 | 0.12 |
| 2013 | 0.14 | 0.14 | -0.39 | 0.14 | -0.39 | 0.09 | -0.36 |
| 2014 | 0.08 | 1.04 | 0.53 | 1.04 | 0.53 | 0.89 | 0.44 |
| 2015 | 0.32 | 2.51 | 1.99 | 2.51 | 1.99 | 2.39 | 1.95 |
| 2016 | -0.05 | 0.51 | 0.04 | 0.51 | 0.04 | 0.57 | 0.17 |
| 2017 | -0.05 | -0.45 | -0.99 | -0.45 | -0.99 | -0.48 | -0.93 |
| 2018 | 0.13 | 0.97 | 0.40 | 0.97 | 0.40 | 1.01 | 0.53 |
| 2019 | -0.40 | -1.47 | -2.06 | -1.47 | -2.06 | -1.24 | -1.71 |
| 2020 | 0.08 | 0.99 | 0.61 | 0.99 | 0.61 | 0.98 | 0.66 |
| 2021 | -0.32 | -0.25 | -0.70 | -0.25 | -0.70 | -0.42 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: 68% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.67% against 0.70%).
- Against the market: long side 0.28% a year (Sharpe 0.30), short side 0.45% (Sharpe 0.44; positive = its names lagged the market); long share 39%. Raw: long 8.12%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.39% | 0.44 | 0.34 |
| mid | 1% | 0.01% | 0.01 | 0.34 |
| high | 42% | 0.30% | 0.41 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.047% | 6.8% | 2475 |
| NVAX@2004-01-02 | NVAX | -0.044% | -6.3% | 985 |
| SPWRA@2008-09-30 | SPWR | 0.039% | 5.6% | 2331 |
| NFLX@2004-01-02 | NFLX | 0.038% | 5.5% | 2517 |
| AKN@2004-11-24 | AKRX | -0.034% | -4.8% | 1761 |
| DVAX@2004-02-19 | DVAX | 0.033% | 4.8% | 1029 |
| TDOC@2015-07-01 | TDOC | -0.031% | -4.5% | 1342 |
| ACAD@2004-05-27 | ACAD | 0.031% | 4.4% | 2245 |
| ESPR@2013-06-26 | ESPR | 0.030% | 4.4% | 1762 |
| KRA@2009-12-17 | KRA | -0.029% | -4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00152 | 168.1% | -0.2551% | -3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00127 | 199.7% | -0.2532% | -3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00085 | 281.1% | -0.2400% | -3.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2394% | 3.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00121 | 193.5% | -0.2350% | -3.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1938% | -2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00136 | 130.0% | -0.1763% | -2.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00138 | 103.9% | -0.1432% | -2.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00125 | 110.5% | -0.1384% | -2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1321% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.05 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **10,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
