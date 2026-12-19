# r2_fc32_cash_confirmation__conf_mid

Doubt test: e alone, held 60 sessions from the 10-Q, on the middle third of conf; other names neutral.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.07 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.07 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -511% / 22% / 52% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.19 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.07 | 0.13 |
| residual Sharpe after momentum and reversal | -0.07 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.20 |
| rank IC x 100 | 0.25 | 0.32 |
| IC t-stat | 4.64 | 5.22 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.42 |
| Sharpe, gross, best-net half-life | 0.10 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.14 |
| best-net half-life | 10 | 10 |
| style R² | 0.24 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.11 | **-0.07** | 0.22 | -0.00 | 0.22 |
| unsmoothed (h0) | 0.07 | -0.10 | 0.22 | -0.00 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.13 | -0.04 | 0.03 | -0.02 | -0.03 | 0.42 | 0.01 | 0.07 | 0.17 | -0.14 | -0.18 | 0.02 | -0.05 | 0.14 | 0.24 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.07 | -1.29% | 1.20% | 9.5% |
| 2 | -0.41 | 0.08 | -0.89% | 0.82% | 6.5% |
| 5 | -0.31 | 0.11 | -0.65% | 0.64% | 5.1% |
| 10 | -0.29 | 0.10 | -0.59% | 0.54% | 4.3% |
| 20 | -0.32 | 0.04 | -0.62% | 0.45% | 3.6% |
| 40 | -0.37 | -0.02 | -0.66% | 0.38% | 3.0% |
| 60 | -0.38 | -0.04 | -0.65% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.22 | 0.24 | 0.23 | 0.22 | 0.21 | 0.22 | 0.21 | 0.21 | 0.21 | 0.22 | 0.21 | 0.20 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.15 | -0.18 | -0.29 | -0.80 | 0.20 | -0.11 |
| 2013 | 0.07 | -1.34 | -1.95 | -1.57 | -2.52 | -1.28 | -1.83 |
| 2014 | 0.38 | -0.46 | -1.08 | -0.39 | -1.33 | -0.67 | -1.24 |
| 2015 | 0.55 | 0.77 | 0.35 | 1.24 | 0.58 | 0.70 | 0.31 |
| 2016 | 0.37 | -0.83 | -1.31 | -0.59 | -1.34 | -0.78 | -1.21 |
| 2017 | 0.49 | 0.41 | -0.13 | 0.65 | -0.17 | 0.06 | -0.43 |
| 2018 | 0.15 | 0.14 | -0.29 | -0.07 | -0.76 | 0.14 | -0.26 |
| 2019 | -0.21 | -1.74 | -2.23 | -1.51 | -2.22 | -1.51 | -1.96 |
| 2020 | 0.12 | 0.38 | 0.08 | -0.02 | -0.45 | 0.50 | 0.22 |
| 2021 | 0.38 | 2.45 | 2.04 | 2.45 | 1.85 | 2.24 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.11

- Top 1% of name-days: -511% of the gross P&L (22% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.15% against 0.24%).
- Against the market: long side 0.64% a year (Sharpe 0.39), short side -0.40% (Sharpe -0.25; positive = its names lagged the market); long share 262%. Raw: long 8.50%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.16% | 0.14 | 0.29 |
| mid | -68% | -0.16% | -0.13 | 0.32 |
| high | 101% | 0.24% | 0.20 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | 0.090% | 37.4% | 1073 |
| COTY@2013-06-13 | COTY | -0.079% | -32.8% | 968 |
| MW@2004-01-02 | TLRD | -0.062% | -25.7% | 1846 |
| BBBY@2004-01-02 | BBBY | 0.061% | 25.1% | 2493 |
| NOI@2004-01-02 | NOV | 0.057% | 23.8% | 2517 |
| OIS@2004-01-02 | OIS | 0.056% | 23.1% | 1863 |
| ARIA@2004-01-02 |  | 0.053% | 22.1% | 701 |
| FLXN@2014-02-12 |  | 0.052% | 21.4% | 1237 |
| ARRY@2004-01-02 |  | -0.052% | -21.4% | 795 |
| WRLD@2004-01-02 | WRLD | -0.051% | -21.3% | 2116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00897 | 51.7% | -0.4634% | -19.2% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.02396 | 18.8% | -0.4502% | -18.7% |  |
| 2012-01-03 | WMB@2004-01-02 | WMB | 0.02293 | -18.8% | -0.4305% | -17.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00167 | 230.9% | 0.3856% | 16.0% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.01741 | -19.7% | 0.3432% | 14.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00373 | 91.1% | 0.3394% | 14.1% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00578 | 58.7% | 0.3387% | 14.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00110 | 295.4% | -0.3262% | -13.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00360 | 83.0% | -0.2991% | -12.4% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00393 | 72.9% | -0.2863% | -11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -603% of the gross P&L (12% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against 0.16%).
- Against the market: long side 0.67% a year (Sharpe 0.39), short side -0.51% (Sharpe -0.30; positive = its names lagged the market); long share 411%. Raw: long 8.51%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 0.26% | 0.20 | 0.29 |
| mid | -298% | -0.47% | -0.36 | 0.32 |
| high | 237% | 0.38% | 0.28 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | 0.098% | 61.6% | 306 |
| COTY@2013-06-13 | COTY | -0.095% | -59.9% | 744 |
| CHS@2004-01-02 | CHS | -0.078% | -49.2% | 710 |
| BBBY@2004-01-02 | BBBY | 0.067% | 42.3% | 462 |
| MW@2004-01-02 | TLRD | -0.066% | -41.6% | 683 |
| TACX@2004-01-27 | HMNY | 0.060% | 38.0% | 60 |
| MET@2004-01-02 | MET | 0.055% | 34.7% | 1018 |
| SOLR@2008-07-24 |  | 0.055% | 34.6% | 180 |
| OIS@2004-01-02 | OIS | 0.055% | 34.5% | 493 |
| QCOM@2004-01-02 | QCOM | -0.055% | -34.4% | 886 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-22 | CHS@2004-01-02 | CHS | -0.04493 | 16.6% | -0.7470% | -47.0% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.01513 | -32.0% | 0.4848% | 30.5% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.02577 | 18.8% | -0.4841% | -30.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00498 | 91.1% | 0.4539% | 28.6% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.00848 | 51.7% | -0.4381% | -27.6% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | -0.00919 | 47.5% | -0.4367% | -27.5% |  |
| 2012-01-03 | WMB@2004-01-02 | WMB | 0.02282 | -18.8% | -0.4286% | -27.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00177 | 230.9% | 0.4088% | 25.7% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00772 | -49.4% | 0.3815% | 24.0% |  |
| 2012-02-23 | KSS@2004-01-02 | KSS | 0.06457 | -5.9% | -0.3811% | -24.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.24 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **77,891**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
