# dx_weekday_seasonality

Mean industry-relative return on the coming session's weekday over the past Y years (skip 20 sessions; capped at 4 years: Y = 4, the base dx_weekday_seasonality, holds 989 sessions, it held 1,008 before the cap) [years=4, rank].

Family D, catalogue idea C1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.58** |
| Sharpe, gross, unsmoothed | 1.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.63 / 1.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.66 / 1.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 2.66 |
| IC t-stat (Newey-West, 10 lags) | 8.66 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0078 / 8.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.55 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.58 | **1.63** | 0.24 | 0.02 | 0.32 |
| unsmoothed (h0) | 1.58 | 1.63 | 0.24 | 0.02 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | 0.19 | 0.07 | -0.07 | 0.02 | 0.74 | -0.03 | 0.66 | 0.07 | -0.40 | -0.46 | -0.26 | -0.38 | 0.39 | 0.82 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.55 | 1.58 | -14.39% | 17.16% | 136.2% |
| 2 | -2.27 | 0.60 | -7.43% | 9.16% | 72.7% |
| 5 | -0.83 | 0.44 | -3.00% | 4.34% | 34.4% |
| 10 | -0.29 | 0.41 | -1.07% | 2.31% | 18.3% |
| 20 | -0.01 | 0.41 | -0.04% | 1.26% | 10.0% |
| 40 | 0.14 | 0.42 | 0.48% | 0.75% | 5.9% |
| 60 | 0.18 | 0.43 | 0.62% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.19 | 0.06 | 0.22 | 0.59 | 0.69 | 0.11 | 0.03 | 0.35 | 0.68 | 0.57 | 0.14 | 0.10 | 0.31 | 0.68 | 0.47 | 0.09 | 0.18 | 0.40 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 1.16 | -12.67 | 1.16 | -12.67 | 0.82 | 0.44 |
| 2013 | 0.64 | 1.85 | -13.77 | 1.85 | -13.77 | -0.10 | -0.56 |
| 2014 | 0.86 | 1.64 | -12.18 | 1.64 | -12.18 | -0.46 | -0.91 |
| 2015 | 1.19 | 2.57 | -6.89 | 2.57 | -6.89 | 1.98 | 1.72 |
| 2016 | 0.50 | 1.00 | -8.12 | 1.00 | -8.12 | -1.27 | -1.52 |
| 2017 | 0.59 | 1.52 | -9.57 | 1.52 | -9.57 | 1.24 | 0.88 |
| 2018 | 1.07 | 3.26 | -7.44 | 3.26 | -7.44 | 0.35 | 0.07 |
| 2019 | 0.62 | 0.68 | -9.22 | 0.68 | -9.22 | 0.65 | 0.39 |
| 2020 | 0.99 | 1.88 | -3.57 | 1.88 | -3.57 | 1.10 | 0.95 |
| 2021 | 0.77 | 1.23 | -5.53 | 1.23 | -5.53 | -0.20 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.58

- Top 1% of name-days: -0% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.66 (return a year 3.09% against 3.02%).
- Against the market: long side 1.99% a year (Sharpe 1.89), short side 1.02% (Sharpe 0.84; positive = its names lagged the market); long share 66%. Raw: long 9.86%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.22% | 0.24 | 0.33 |
| mid | 57% | 1.71% | 1.72 | 0.33 |
| high | 36% | 1.09% | 1.04 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -2.3% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.052% | 1.7% | 2229 |
| PETS@2004-01-23 | PETS | 0.043% | 1.4% | 2517 |
| SGY@2004-01-02 | SGY | 0.041% | 1.4% | 1027 |
| WTW@2004-01-02 | WW | 0.040% | 1.3% | 2411 |
| ITMN@2004-01-02 |  | -0.039% | -1.3% | 691 |
| WRLD@2004-01-02 | WRLD | 0.037% | 1.2% | 2517 |
| TDSC@2004-01-02 | DDD | 0.037% | 1.2% | 2191 |
| TRGP@2010-12-07 | TRGP | -0.037% | -1.2% | 2125 |
| GKOS@2015-06-25 | GKOS | 0.036% | 1.2% | 930 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00159 | 170.8% | -0.2722% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00146 | 145.0% | 0.2118% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00152 | 134.8% | -0.2055% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00102 | 171.6% | 0.1752% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 130.4% | -0.1749% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1562% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00142 | 108.0% | -0.1533% | -0.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00133 | 114.4% | 0.1517% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00113 | 130.0% | -0.1473% | -0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00101 | 146.0% | 0.1468% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.86 | 0.98 |

## Trials

Trials in this window, every evaluation counted: **72,781**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
