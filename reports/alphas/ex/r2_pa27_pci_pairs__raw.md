# r2_pa27_pci_pairs__raw

Same pairs, the plain spread: minus the mean signed W(t-1) / sd(W), stopped above 4 (does trading only the AR state help?).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.11 / 1.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 11% / 16% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / -0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.79 |
| residual Sharpe after momentum and reversal | 1.11 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.77 |
| rank IC x 100 | -0.21 | -0.26 |
| IC t-stat | -1.64 | -1.75 |
| P&L t-stat, gross, unsmoothed | 2.19 | 2.31 |
| Sharpe, gross, best-net half-life | 0.27 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.23 |
| best-net half-life | 40 | 40 |
| style R² | 0.74 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **1.11** | -0.35 | 0.28 | 0.61 |
| unsmoothed (h0) | 0.78 | 1.11 | -0.35 | 0.28 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.19 | -0.17 | -0.01 | 0.04 | 0.04 | -0.81 | -0.01 | -0.34 | -0.24 | 0.33 | 0.34 | 0.25 | 0.26 | -0.29 | 0.74 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.78 | -0.98% | 2.64% | 20.9% |
| 2 | -0.03 | 0.61 | -0.08% | 1.33% | 10.5% |
| 5 | 0.00 | 0.50 | 0.00% | 0.98% | 7.8% |
| 10 | -0.00 | 0.41 | -0.00% | 0.79% | 6.3% |
| 20 | 0.00 | 0.32 | 0.00% | 0.60% | 4.7% |
| 40 | 0.02 | 0.27 | 0.04% | 0.46% | 3.7% |
| 60 | -0.02 | 0.21 | -0.05% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.23 | -0.24 | -0.28 | -0.27 | -0.26 | -0.27 | -0.29 | -0.31 | -0.30 | -0.27 | -0.31 | -0.30 | -0.32 | -0.33 | -0.30 | -0.32 | -0.30 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.65 | 0.34 | 1.65 | 0.34 | 0.83 | 0.58 |
| 2013 | -0.03 | 1.21 | -1.31 | 1.21 | -1.31 | 0.97 | 0.46 |
| 2014 | -0.19 | -0.28 | -2.70 | -0.28 | -2.70 | 0.34 | -0.14 |
| 2015 | -0.95 | -1.07 | -2.75 | -1.07 | -2.75 | -1.12 | -1.46 |
| 2016 | 0.18 | 1.54 | -0.00 | 1.54 | -0.00 | 1.26 | 0.94 |
| 2017 | 0.10 | 2.10 | -0.01 | 2.10 | -0.01 | 0.50 | 0.07 |
| 2018 | -0.99 | -1.69 | -3.62 | -1.69 | -3.62 | -1.04 | -1.44 |
| 2019 | -0.10 | 0.71 | -0.68 | 0.71 | -0.68 | 1.34 | 1.07 |
| 2020 | 0.04 | 1.79 | 1.21 | 1.79 | 1.21 | 0.28 | 0.14 |
| 2021 | -0.27 | 0.87 | -0.40 | 0.87 | -0.40 | -0.25 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 79% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.85% against 1.91%).
- Against the market: long side 1.53% a year (Sharpe 0.90), short side 0.38% (Sharpe 0.25; positive = its names lagged the market); long share 80%. Raw: long 9.42%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.87% | 0.96 | 0.29 |
| mid | 18% | 0.34% | 0.31 | 0.33 |
| high | 37% | 0.70% | 0.59 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.058% | 3.0% | 1260 |
| SAH@2004-01-02 | SAH | 0.039% | 2.0% | 2317 |
| TGI@2004-01-02 | TGI | 0.037% | 2.0% | 1375 |
| UAUA@2006-02-02 | UAL | 0.037% | 2.0% | 2420 |
| CENX@2004-01-02 | CENX | 0.037% | 1.9% | 1254 |
| PBF@2012-12-13 | PBF | 0.037% | 1.9% | 1580 |
| RRR@2016-04-27 | RRR | -0.036% | -1.9% | 959 |
| CLVS@2011-11-16 | CLVS | 0.034% | 1.8% | 912 |
| PVAC@2016-12-28 | PVAC | 0.034% | 1.8% | 374 |
| GIII@2004-01-02 | GIII | 0.033% | 1.7% | 1533 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00094 | 295.4% | 0.2780% | 1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00194 | 124.5% | 0.2417% | 1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00259 | 91.1% | -0.2362% | -1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00191 | 119.6% | 0.2288% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00146 | 146.0% | 0.2136% | 1.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00203 | -82.8% | 0.1681% | 0.9% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00161 | 92.6% | -0.1493% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00121 | 120.1% | -0.1458% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1287% | 0.7% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00178 | 72.0% | 0.1284% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.14 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **67,895**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
