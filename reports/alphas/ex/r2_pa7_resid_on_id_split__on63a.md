# r2_pa7_resid_on_id_split__on63a

The overnight leg alone over 63 sessions (follow: overnight momentum at a quarter).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.08 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -530% / 11% / 200% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 3.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / -0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.07 | -0.02 |
| residual Sharpe after momentum and reversal | -0.08 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.01 |
| rank IC x 100 | 0.26 | 0.27 |
| IC t-stat | 3.39 | 3.18 |
| P&L t-stat, gross, unsmoothed | 0.20 | -0.06 |
| Sharpe, gross, best-net half-life | -0.09 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.39 |
| best-net half-life | 40 | 40 |
| style R² | 0.51 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.07 | **-0.08** | 0.19 | -0.04 | 0.35 |
| unsmoothed (h0) | 0.07 | -0.08 | 0.19 | -0.04 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | 0.14 | -0.02 | 0.00 | 0.00 | 0.67 | -0.08 | 0.25 | 0.22 | -0.23 | -0.22 | -0.15 | -0.17 | 0.22 | 0.51 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.07 | -1.66% | 1.50% | 11.9% |
| 2 | -0.67 | 0.01 | -1.02% | 0.78% | 6.2% |
| 5 | -0.59 | -0.05 | -0.93% | 0.59% | 4.7% |
| 10 | -0.54 | -0.07 | -0.87% | 0.50% | 4.0% |
| 20 | -0.49 | -0.08 | -0.81% | 0.43% | 3.4% |
| 40 | -0.44 | -0.09 | -0.77% | 0.37% | 2.9% |
| 60 | -0.46 | -0.12 | -0.81% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.27 | 0.26 | 0.26 | 0.26 | 0.24 | 0.23 | 0.22 | 0.21 | 0.22 | 0.21 | 0.20 | 0.21 | 0.22 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.35 | -1.84 | -0.35 | -1.84 | -0.52 | -1.00 |
| 2013 | 0.52 | 2.03 | 0.49 | 2.03 | 0.49 | 0.66 | 0.17 |
| 2014 | 0.32 | -0.33 | -1.91 | -0.33 | -1.91 | -1.42 | -1.90 |
| 2015 | 0.56 | 0.57 | -0.83 | 0.57 | -0.83 | -0.40 | -0.84 |
| 2016 | 0.12 | -1.20 | -2.51 | -1.20 | -2.51 | -2.12 | -2.52 |
| 2017 | 0.52 | 1.19 | -0.16 | 1.19 | -0.16 | 1.39 | 1.00 |
| 2018 | -0.21 | -1.54 | -2.87 | -1.54 | -2.87 | -1.16 | -1.58 |
| 2019 | -0.35 | -0.95 | -2.11 | -0.95 | -2.11 | -1.39 | -1.75 |
| 2020 | 0.21 | -0.26 | -1.05 | -0.26 | -1.05 | 0.56 | 0.31 |
| 2021 | 0.80 | 1.78 | 0.67 | 1.78 | 0.67 | 2.01 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.07

- Top 1% of name-days: -530% of the gross P&L (11% of the absolute contributions); top 10 names: 200%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.13% against 0.10%).
- Against the market: long side 0.04% a year (Sharpe 0.05), short side 0.05% (Sharpe 0.06; positive = its names lagged the market); long share 44%. Raw: long 7.93%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 331% | 0.32% | 0.42 | 0.34 |
| mid | -53% | -0.05% | -0.07 | 0.33 |
| high | -177% | -0.17% | -0.20 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.043% | -44.3% | 1887 |
| CLB@2004-01-02 | CLB | 0.031% | 31.7% | 2517 |
| HIBB@2004-01-02 | HIBB | 0.031% | 31.5% | 2517 |
| TDSC@2004-01-02 | DDD | 0.027% | 27.6% | 2367 |
| CHUY@2012-07-24 | CHUY | 0.027% | 27.4% | 2055 |
| BWS@2004-01-02 | CAL | 0.025% | 25.7% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.025% | 25.3% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.025% | 25.2% | 2517 |
| GME@2004-01-02 | GME | 0.024% | 25.0% | 2153 |
| SKYW@2004-01-02 | SKYW | 0.024% | 24.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00103 | 295.4% | -0.3039% | -31.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00115 | 172.2% | 0.1976% | 20.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00100 | 193.5% | 0.1927% | 19.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00127 | 146.0% | 0.1860% | 19.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1404% | 14.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1394% | 14.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1223% | 12.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00067 | 168.1% | -0.1127% | -11.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00089 | 121.7% | 0.1087% | 11.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00093 | 112.2% | -0.1038% | -10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.37 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **21,058**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
