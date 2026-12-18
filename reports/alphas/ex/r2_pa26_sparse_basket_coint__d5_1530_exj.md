# r2_pa26_sparse_basket_coint__d5_1530_exj

__d5_1530 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.67** |
| Sharpe, gross, unsmoothed | 1.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.58 / 1.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.76 / 1.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.54 |
| IC t-stat (Newey-West, 10 lags) | 3.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.84 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 13.0% |
| cost-model cost a year | 3.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 0.86% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.67 | 1.54 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.67 | 1.54 |
| residual Sharpe after momentum and reversal | 1.58 | 1.51 |
| Sharpe, gross, returns clipped at ±30% | 1.76 | 1.63 |
| rank IC x 100 | 0.33 | 0.33 |
| IC t-stat | 3.75 | 3.63 |
| P&L t-stat, gross, unsmoothed | 4.25 | 4.02 |
| Sharpe, gross, best-net half-life | 1.08 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.50 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.67 | **1.58** | 0.01 | 0.45 | 0.51 |
| unsmoothed (h0) | 1.67 | 1.58 | 0.01 | 0.45 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.31 | -0.03 | -0.11 | 0.09 | 0.23 | -0.37 | -0.47 | -0.08 | -0.33 | 0.16 | 0.25 | 0.17 | 0.18 | -0.06 | 0.50 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.84 | 1.67 | -4.28% | 7.93% | 62.9% |
| 2 | -0.60 | 1.50 | -1.31% | 4.36% | 34.6% |
| 5 | -0.16 | 1.43 | -0.33% | 3.08% | 24.4% |
| 10 | 0.07 | 1.31 | 0.15% | 2.27% | 18.0% |
| 20 | 0.15 | 1.08 | 0.30% | 1.64% | 13.0% |
| 40 | 0.09 | 0.77 | 0.20% | 1.20% | 9.5% |
| 60 | 0.03 | 0.59 | 0.06% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | -0.01 | 0.02 | 0.04 | 0.02 | -0.01 | 0.00 | -0.00 | -0.01 | 0.02 | 0.03 | 0.03 | -0.01 | 0.02 | -0.00 | -0.04 | -0.03 | -0.14 | -0.18 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 3.61 | -3.05 | 3.61 | -3.05 | 3.29 | 2.09 |
| 2013 | 0.29 | 2.76 | -5.35 | 2.76 | -5.35 | 1.28 | -0.43 |
| 2014 | 0.46 | 2.44 | -3.46 | 2.44 | -3.46 | 0.40 | -0.78 |
| 2015 | 0.54 | 2.19 | -4.04 | 2.19 | -4.04 | -0.36 | -1.59 |
| 2016 | 0.31 | 2.31 | -3.34 | 2.31 | -3.34 | 2.43 | 1.15 |
| 2017 | 0.67 | 4.13 | -4.40 | 4.13 | -4.40 | 0.75 | -0.78 |
| 2018 | 0.21 | 2.64 | -3.44 | 2.64 | -3.44 | -0.21 | -1.54 |
| 2019 | -0.00 | 0.24 | -5.56 | 0.24 | -5.56 | 0.17 | -1.02 |
| 2020 | 0.40 | 1.92 | 0.51 | 1.92 | 0.51 | 1.44 | 1.00 |
| 2021 | 0.04 | 1.15 | -1.97 | 1.15 | -1.97 | 1.94 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.67

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.76 (return a year 3.82% against 3.90%).
- Against the market: long side 2.14% a year (Sharpe 1.43), short side 1.75% (Sharpe 1.61; positive = its names lagged the market); long share 55%. Raw: long 10.03%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.57% | 1.49 | 0.30 |
| mid | 26% | 1.03% | 1.00 | 0.34 |
| high | 33% | 1.29% | 1.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.048% | 1.2% | 1184 |
| ARWR@2004-09-03 | ARWR | -0.040% | -1.0% | 1144 |
| GIII@2004-01-02 | GIII | 0.039% | 1.0% | 2169 |
| CLF@2004-01-02 | CLF | -0.038% | -1.0% | 1675 |
| ICPT@2012-10-11 | ICPT | -0.035% | -0.9% | 1654 |
| PCG@2004-01-02 | PCG | -0.033% | -0.8% | 1738 |
| HOLI@2008-08-01 | HOLI | 0.031% | 0.8% | 1848 |
| INSM@2004-01-02 | INSM | 0.030% | 0.8% | 1819 |
| DENN@2005-05-10 | DENN | 0.030% | 0.8% | 1567 |
| WYNw@2006-07-19 | TNL | 0.029% | 0.8% | 2164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00136 | 230.9% | 0.3150% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2518% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00139 | 146.0% | 0.2027% | 0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00136 | 124.5% | 0.1691% | 0.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00145 | 95.9% | 0.1389% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00072 | 193.5% | 0.1387% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00113 | 119.6% | 0.1351% | 0.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00136 | 95.2% | -0.1294% | -0.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00109 | 112.4% | -0.1220% | -0.3% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00136 | 85.2% | 0.1159% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.13 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **61,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
