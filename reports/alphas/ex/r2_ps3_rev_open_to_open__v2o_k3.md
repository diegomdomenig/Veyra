# r2_ps3_rev_open_to_open__v2o_k3

__v2o plus __k3 (both in sigma units): fresh pressure and the 3-day open-to-open move.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.75 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.10 / 1.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.69 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.62 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 18.1% |
| cost-model cost a year | 5.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 1.00% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.82 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.05 | 0.64 |
| residual Sharpe after momentum and reversal | 0.75 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.86 |
| rank IC x 100 | 0.30 | 0.38 |
| IC t-stat | 2.10 | 2.11 |
| P&L t-stat, gross, unsmoothed | 2.69 | 2.06 |
| Sharpe, gross, best-net half-life | 0.60 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.67 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.75** | -0.01 | 0.68 | 0.63 |
| unsmoothed (h0) | 1.05 | 0.75 | -0.01 | 0.68 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.02 | -0.10 | 0.06 | 0.21 | -0.49 | -0.55 | -0.17 | -0.30 | 0.20 | 0.32 | 0.24 | 0.10 | -0.12 | 0.67 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.62 | 1.05 | -8.44% | 11.58% | 91.9% |
| 2 | -0.70 | 1.04 | -2.63% | 6.24% | 49.6% |
| 5 | -0.23 | 0.94 | -0.89% | 4.29% | 34.1% |
| 10 | -0.02 | 0.83 | -0.08% | 3.14% | 25.0% |
| 20 | -0.01 | 0.60 | -0.04% | 2.29% | 18.1% |
| 40 | -0.12 | 0.31 | -0.55% | 1.68% | 13.4% |
| 60 | -0.20 | 0.16 | -0.94% | 1.43% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.14 | 0.05 | -0.06 | -0.10 | 0.04 | -0.21 | -0.13 | -0.10 | 0.06 | 0.12 | 0.10 | -0.00 | -0.04 | -0.14 | -0.00 | -0.06 | 0.05 | -0.13 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 2.61 | -4.76 | 2.61 | -4.76 | 2.03 | 1.08 |
| 2013 | 0.31 | 1.59 | -7.82 | 1.59 | -7.82 | -0.00 | -1.17 |
| 2014 | 0.25 | 0.07 | -5.46 | 0.07 | -5.46 | -0.57 | -1.35 |
| 2015 | 0.68 | 1.37 | -3.87 | 1.37 | -3.87 | -0.85 | -1.46 |
| 2016 | -0.02 | 0.91 | -4.37 | 0.91 | -4.37 | 1.26 | 0.35 |
| 2017 | 0.63 | 1.54 | -4.96 | 1.54 | -4.96 | 0.62 | -0.30 |
| 2018 | 0.37 | 1.73 | -4.02 | 1.73 | -4.02 | 0.14 | -0.72 |
| 2019 | -0.61 | -1.09 | -6.67 | -1.09 | -6.67 | 1.71 | 0.85 |
| 2020 | 1.07 | 2.41 | 0.79 | 2.41 | 0.79 | 1.07 | 0.78 |
| 2021 | -0.28 | 0.12 | -2.84 | 0.12 | -2.84 | 0.93 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 3.39% against 3.39%).
- Against the market: long side 1.71% a year (Sharpe 0.99), short side 1.69% (Sharpe 1.06; positive = its names lagged the market); long share 50%. Raw: long 9.56%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.06% | 0.87 | 0.34 |
| mid | 44% | 1.49% | 1.10 | 0.34 |
| high | 25% | 0.83% | 0.61 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -1.5% | 2285 |
| WATT@2014-03-28 | WATT | 0.032% | 0.9% | 669 |
| OMER@2009-10-08 | OMER | -0.029% | -0.9% | 1742 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1337 |
| GIII@2004-01-02 | GIII | 0.029% | 0.9% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.028% | 0.8% | 1971 |
| CENX@2004-01-02 | CENX | 0.027% | 0.8% | 2078 |
| BAS@2005-12-09 | BAS | 0.026% | 0.8% | 1383 |
| SLCA@2012-02-01 | SLCA | 0.025% | 0.8% | 1740 |
| GCO@2004-01-02 | GCO | 0.025% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00092 | 295.4% | 0.2707% | 0.8% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00096 | 281.1% | -0.2700% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00199 | 95.2% | -0.1891% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00136 | 134.8% | -0.1840% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00084 | 193.5% | 0.1631% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00095 | 168.1% | 0.1594% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1566% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1418% | 0.4% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00074 | 188.8% | 0.1401% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1363% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.32 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **1,108**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
