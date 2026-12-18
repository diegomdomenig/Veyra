# r2_ps31_ats_signed_move__top

PS31 main within the more liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 379% / 12% / 77% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.34 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.45 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -1.43% |
| daily turnover | 10.5% |
| cost-model cost a year | 1.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.14 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.12 | 0.12 |
| residual Sharpe after momentum and reversal | 0.11 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.04 |
| rank IC x 100 | -0.06 | -0.09 |
| IC t-stat | -1.34 | -1.85 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.38 |
| Sharpe, gross, best-net half-life | 0.07 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.69 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.11** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.11 | 0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.41 | -0.04 | -0.08 | 0.23 | 0.44 | -0.06 | 0.17 | 0.08 | -0.23 | -0.16 | -0.28 | -0.19 | 0.24 | 0.39 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.45 | 0.12 | -10.82% | 10.75% | 85.3% |
| 2 | -4.17 | 0.06 | -6.33% | 6.17% | 49.0% |
| 5 | -2.77 | 0.09 | -4.37% | 4.26% | 33.8% |
| 10 | -1.94 | 0.09 | -3.20% | 3.10% | 24.6% |
| 20 | -1.35 | 0.04 | -2.40% | 2.22% | 17.6% |
| 40 | -0.89 | 0.05 | -1.74% | 1.59% | 12.6% |
| 60 | -0.69 | 0.07 | -1.43% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.10 | -0.05 | -0.07 | -0.03 | -0.03 | -0.04 | -0.03 | -0.03 | 0.00 | 0.02 | 0.08 | 0.01 | -0.02 | -0.05 | -0.01 | 0.02 | -0.00 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -1.56 | -10.69 | -1.56 | -10.69 | -0.78 | -1.67 |
| 2013 | -0.05 | -1.70 | -11.26 | -1.70 | -11.26 | -0.64 | -1.87 |
| 2014 | -0.05 | -0.44 | -8.80 | -0.44 | -8.80 | -0.97 | -1.93 |
| 2015 | -0.03 | 0.05 | -8.41 | 0.05 | -8.41 | -0.11 | -1.19 |
| 2016 | 0.09 | 0.97 | -7.46 | 0.97 | -7.46 | -1.10 | -2.03 |
| 2017 | 0.16 | 2.20 | -7.79 | 2.20 | -7.79 | 2.01 | 1.04 |
| 2018 | -0.07 | 0.29 | -9.08 | 0.29 | -9.08 | 0.77 | -0.11 |
| 2019 | -0.31 | -0.91 | -9.47 | -0.91 | -9.47 | -0.89 | -1.78 |
| 2020 | 0.14 | 1.00 | -3.77 | 1.00 | -3.77 | 0.64 | 0.15 |
| 2021 | -0.12 | 0.49 | -5.37 | 0.49 | -5.37 | 0.64 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: 379% of the gross P&L (12% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against 0.18%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 0.18% (Sharpe 0.10; positive = its names lagged the market); long share 1%. Raw: long 7.88%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -145% | -0.25% | -0.27 | 0.34 |
| high | 245% | 0.43% | 0.38 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.085% | 48.2% | 1275 |
| OSTK@2004-01-02 | OSTK | 0.055% | 31.5% | 885 |
| GME@2004-01-02 | GME | 0.048% | 27.0% | 2247 |
| RRC@2004-01-02 | RRC | -0.044% | -25.0% | 2328 |
| SEAS@2013-04-19 | SEAS | -0.043% | -24.4% | 1326 |
| NVAX@2004-01-02 | NVAX | -0.043% | -24.3% | 903 |
| NKTR@2004-01-02 | NKTR | 0.039% | 22.3% | 701 |
| BLUE@2013-06-19 | BLUE | 0.037% | 21.2% | 1628 |
| GMCR@2004-01-02 |  | 0.037% | 20.8% | 1049 |
| UNFI@2004-01-02 | UNFI | -0.037% | -20.8% | 1064 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00161 | 295.4% | 0.4743% | 26.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00177 | 134.8% | 0.2390% | 13.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00211 | 99.8% | -0.2102% | -11.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00131 | 140.1% | -0.1834% | -10.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00192 | -92.8% | 0.1784% | 10.1% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00212 | 74.6% | -0.1580% | -9.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00182 | -84.5% | -0.1543% | -8.8% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00173 | 85.8% | 0.1485% | 8.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00183 | 77.5% | -0.1420% | -8.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00192 | 72.9% | 0.1399% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.15 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **27,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
