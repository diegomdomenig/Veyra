# r2_pa25_cluster_rel_rev__c4_exj

__c4 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.56** |
| Sharpe, gross, unsmoothed | 1.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.42 / 1.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.57 / 1.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.95 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.49 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 10.0% |
| cost-model cost a year | 2.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.97% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.56 | 1.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.56 | 1.17 |
| residual Sharpe after momentum and reversal | 1.42 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.57 | 1.17 |
| rank IC x 100 | 0.05 | 0.03 |
| IC t-stat | 0.84 | 0.46 |
| P&L t-stat, gross, unsmoothed | 3.95 | 3.32 |
| Sharpe, gross, best-net half-life | 1.26 | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.19 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.56 | **1.42** | -0.02 | 0.33 | 0.44 |
| unsmoothed (h0) | 1.56 | 1.42 | -0.02 | 0.33 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.28 | 0.03 | -0.08 | 0.03 | 0.22 | -0.24 | -0.32 | -0.04 | -0.28 | 0.14 | 0.22 | 0.13 | 0.13 | -0.02 | 0.28 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.49 | 1.56 | -2.80% | 5.48% | 43.5% |
| 2 | -0.19 | 1.45 | -0.34% | 2.62% | 20.8% |
| 5 | 0.15 | 1.41 | 0.24% | 1.75% | 13.9% |
| 10 | 0.25 | 1.26 | 0.37% | 1.26% | 10.0% |
| 20 | 0.19 | 0.98 | 0.28% | 0.90% | 7.1% |
| 40 | 0.12 | 0.72 | 0.18% | 0.66% | 5.3% |
| 60 | 0.05 | 0.57 | 0.08% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.02 | 0.03 | 0.03 | 0.01 | 0.10 | 0.05 | 0.05 | 0.06 | 0.08 | 0.03 | -0.03 | -0.03 | -0.04 | -0.04 | 0.02 | 0.03 | -0.00 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 2.89 | -1.45 | 2.89 | -1.45 | 1.31 | 0.14 |
| 2013 | -0.08 | 0.15 | -4.98 | 0.15 | -4.98 | 0.50 | -1.03 |
| 2014 | 0.05 | -0.04 | -4.24 | -0.04 | -4.24 | 0.29 | -0.95 |
| 2015 | 0.17 | 1.80 | -2.17 | 1.80 | -2.17 | 0.01 | -1.12 |
| 2016 | 0.03 | 0.68 | -3.19 | 0.68 | -3.19 | 1.74 | 0.57 |
| 2017 | 0.16 | 2.03 | -2.15 | 2.03 | -2.15 | 2.19 | 0.81 |
| 2018 | -0.19 | 0.28 | -4.15 | 0.28 | -4.15 | -0.72 | -2.00 |
| 2019 | 0.15 | 2.57 | -1.48 | 2.57 | -1.48 | 2.16 | 0.95 |
| 2020 | 0.26 | 2.79 | 1.30 | 2.79 | 1.30 | 2.47 | 1.92 |
| 2021 | -0.12 | 1.88 | -0.69 | 1.88 | -0.69 | 1.77 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.56

- Top 1% of name-days: 72% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.57 (return a year 2.90% against 2.94%).
- Against the market: long side 1.39% a year (Sharpe 1.06), short side 1.55% (Sharpe 1.12; positive = its names lagged the market); long share 47%. Raw: long 9.28%, short -6.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.73% | 0.78 | 0.29 |
| mid | 30% | 0.87% | 0.86 | 0.33 |
| high | 45% | 1.34% | 1.40 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | 0.052% | 1.8% | 1678 |
| UAUA@2006-02-02 | UAL | 0.047% | 1.6% | 1837 |
| MUR@2004-01-02 | MUR | 0.042% | 1.4% | 1261 |
| PHM@2004-01-02 | PHM | 0.042% | 1.4% | 1595 |
| HA@2004-01-02 | HA | -0.040% | -1.4% | 1502 |
| ARVN@2018-09-27 | ARVN | -0.039% | -1.3% | 52 |
| DATA@2013-05-17 | DATA | 0.038% | 1.3% | 763 |
| BANR@2004-01-02 | BANR | 0.037% | 1.3% | 1180 |
| SEDG@2015-03-26 | SEDG | 0.037% | 1.3% | 1015 |
| TEX@2004-01-02 | TEX | 0.036% | 1.2% | 1549 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00259 | 95.1% | -0.2464% | -0.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00195 | 114.4% | 0.2230% | 0.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00281 | 64.9% | 0.1825% | 0.6% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00220 | -81.4% | -0.1790% | -0.6% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00191 | 92.5% | 0.1767% | 0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00154 | 108.0% | -0.1665% | -0.6% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00225 | -73.9% | 0.1664% | 0.6% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00225 | 72.4% | -0.1625% | -0.6% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00320 | -49.4% | 0.1583% | 0.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00167 | -89.9% | 0.1505% | 0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.00 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **48,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
