# r2_ps11_voltime_rev

Minus the industry-relative move over the last 5 ADV-days of traded volume (walk back until volume sums to 5x median ADV, at most 15 days) over sigma*sqrt 5: catalogue main.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.41 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 13.7% |
| cost-model cost a year | 4.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.75% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.70 |
| residual Sharpe after momentum and reversal | 0.50 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.71 |
| rank IC x 100 | 0.04 | 0.14 |
| IC t-stat | 0.26 | 0.72 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.94 |
| Sharpe, gross, best-net half-life | 0.54 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.50** | 0.00 | 0.85 | 0.91 |
| unsmoothed (h0) | 0.87 | 0.50 | 0.00 | 0.85 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.37 | 0.05 | -0.13 | 0.06 | 0.23 | -0.47 | -0.50 | -0.17 | -0.30 | 0.20 | 0.31 | 0.21 | 0.09 | -0.11 | 0.61 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.87 | -4.68% | 7.33% | 58.2% |
| 2 | -0.48 | 0.81 | -1.69% | 4.27% | 33.9% |
| 5 | -0.17 | 0.76 | -0.60% | 3.08% | 24.4% |
| 10 | 0.02 | 0.72 | 0.07% | 2.32% | 18.4% |
| 20 | 0.02 | 0.54 | 0.08% | 1.73% | 13.7% |
| 40 | -0.09 | 0.29 | -0.36% | 1.29% | 10.3% |
| 60 | -0.17 | 0.15 | -0.72% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | -0.03 | -0.15 | -0.12 | -0.08 | -0.12 | -0.07 | -0.05 | 0.07 | 0.11 | 0.03 | -0.07 | -0.14 | -0.07 | -0.02 | -0.05 | -0.03 | -0.09 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.40 | -2.47 | 2.40 | -2.47 | 1.68 | 0.88 |
| 2013 | 0.30 | 2.36 | -3.39 | 2.36 | -3.39 | 0.02 | -0.97 |
| 2014 | -0.29 | -0.56 | -4.39 | -0.56 | -4.39 | -0.70 | -1.36 |
| 2015 | -0.11 | 0.74 | -2.49 | 0.74 | -2.49 | -0.88 | -1.41 |
| 2016 | -0.39 | -0.42 | -3.75 | -0.42 | -3.75 | 1.37 | 0.64 |
| 2017 | 0.22 | 0.68 | -3.44 | 0.68 | -3.44 | 0.76 | -0.08 |
| 2018 | 0.25 | 1.20 | -2.62 | 1.20 | -2.62 | -0.19 | -0.91 |
| 2019 | -0.53 | -0.49 | -3.93 | -0.49 | -3.93 | 1.99 | 1.29 |
| 2020 | 0.74 | 2.22 | 1.23 | 2.22 | 1.23 | 0.79 | 0.55 |
| 2021 | -0.03 | 0.57 | -1.27 | 0.57 | -1.27 | 1.11 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.84% against 2.90%).
- Against the market: long side 1.64% a year (Sharpe 0.89), short side 1.26% (Sharpe 0.79; positive = its names lagged the market); long share 56%. Raw: long 9.49%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.61% | 0.48 | 0.33 |
| mid | 40% | 1.17% | 0.87 | 0.34 |
| high | 38% | 1.11% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.042% | -1.5% | 2285 |
| VRX@2004-01-02 | BHC | 0.035% | 1.2% | 2517 |
| GCO@2004-01-02 | GCO | 0.033% | 1.2% | 2517 |
| CVI@2007-10-23 | CVI | -0.031% | -1.1% | 2517 |
| CWEI@2004-01-02 |  | -0.030% | -1.0% | 1337 |
| ICPT@2004-01-02 | ICPT | -0.029% | -1.0% | 2013 |
| SLCA@2012-02-01 | SLCA | 0.027% | 0.9% | 1740 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.9% | 1702 |
| CENX@2004-01-02 | CENX | 0.027% | 0.9% | 2078 |
| NAHC@2005-04-21 | HOLI | 0.027% | 0.9% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1776% | 0.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00057 | 281.1% | -0.1592% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1303% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00066 | 193.5% | 0.1284% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00109 | 108.0% | -0.1182% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1142% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00101 | 109.7% | 0.1107% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00050 | 199.7% | -0.0996% | -0.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00184 | -51.9% | 0.0955% | 0.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00092 | 103.9% | -0.0953% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.04 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **3,796**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
