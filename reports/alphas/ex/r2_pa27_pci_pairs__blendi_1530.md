# r2_pa27_pci_pairs__blendi_1530

__blend_1530 on names with both readings only.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.90** |
| Sharpe, gross, unsmoothed | 1.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.82 / 1.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.90 / 1.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 14% / 23% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 3.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 4.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.77 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -2.04 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 21.3% |
| cost-model cost a year | 7.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.52% / 0.92% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 19% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.90 | 1.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.90 | 1.76 |
| residual Sharpe after momentum and reversal | 1.82 | 1.69 |
| Sharpe, gross, returns clipped at ±30% | 1.90 | 1.75 |
| rank IC x 100 | 0.56 | 0.54 |
| IC t-stat | 3.90 | 3.50 |
| P&L t-stat, gross, unsmoothed | 4.77 | 4.48 |
| Sharpe, gross, best-net half-life | 1.52 | 1.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.26 |
| best-net half-life | 5 | 5 |
| style R² | 0.23 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.90 | **1.82** | -0.05 | 0.37 | 0.31 |
| unsmoothed (h0) | 1.90 | 1.82 | -0.05 | 0.37 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.22 | -0.02 | -0.04 | 0.03 | 0.15 | -0.18 | -0.36 | -0.02 | -0.23 | 0.13 | 0.17 | 0.10 | 0.14 | -0.07 | 0.23 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 1.90 | -2.66% | 7.14% | 56.6% |
| 2 | 0.02 | 1.75 | 0.05% | 3.75% | 29.8% |
| 5 | 0.22 | 1.52 | 0.51% | 2.68% | 21.3% |
| 10 | 0.10 | 1.19 | 0.22% | 2.11% | 16.7% |
| 20 | 0.16 | 0.95 | 0.34% | 1.48% | 11.7% |
| 40 | 0.08 | 0.66 | 0.18% | 1.04% | 8.2% |
| 60 | -0.04 | 0.44 | -0.08% | 0.85% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.34 | 0.18 | 0.02 | 0.02 | 0.02 | -0.05 | -0.05 | 0.02 | -0.01 | -0.03 | -0.06 | 0.08 | -0.07 | 0.04 | 0.04 | 0.08 | 0.01 | -0.00 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.04 | 4.76 | 0.11 | 4.76 | 0.11 | 3.78 | 2.06 |
| 2013 | 0.70 | 2.73 | -1.91 | 2.73 | -1.91 | 2.54 | 0.33 |
| 2014 | 1.09 | 1.36 | -2.45 | 1.36 | -2.45 | 0.27 | -1.49 |
| 2015 | 0.16 | 0.99 | -2.54 | 0.99 | -2.54 | 0.59 | -0.74 |
| 2016 | 0.01 | 0.90 | -2.36 | 0.90 | -2.36 | 0.78 | -0.56 |
| 2017 | 1.03 | 2.12 | -1.66 | 2.12 | -1.66 | 2.33 | 0.74 |
| 2018 | 0.08 | 0.98 | -2.73 | 0.98 | -2.73 | 0.51 | -1.06 |
| 2019 | -0.03 | -0.10 | -3.62 | -0.10 | -3.62 | -0.08 | -1.50 |
| 2020 | 1.42 | 4.36 | 2.73 | 4.36 | 2.73 | 3.18 | 2.45 |
| 2021 | 0.10 | 0.85 | -1.64 | 0.85 | -1.64 | 1.43 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.90

- Top 1% of name-days: 41% of the gross P&L (14% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 1.90 (return a year 4.63% against 4.73%).
- Against the market: long side 2.89% a year (Sharpe 1.09), short side 1.84% (Sharpe 0.66; positive = its names lagged the market); long share 61%. Raw: long 10.77%, short -6.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.58% | 1.06 | 0.29 |
| mid | 24% | 1.14% | 0.70 | 0.32 |
| high | 43% | 2.01% | 1.40 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | 0.140% | 2.9% | 1452 |
| RHI@2004-01-02 | RHI | 0.129% | 2.7% | 1107 |
| TKR@2004-01-02 | TKR | 0.113% | 2.4% | 939 |
| TNC@2004-01-02 | TNC | 0.113% | 2.4% | 834 |
| ITW@2004-01-02 | ITW | 0.105% | 2.2% | 1099 |
| ATU@2004-01-02 | EPAC | 0.105% | 2.2% | 776 |
| SLAB@2004-01-02 | SLAB | 0.099% | 2.1% | 1346 |
| WERN@2004-01-02 | WERN | 0.096% | 2.0% | 1121 |
| CHCO@2004-01-02 | CHCO | 0.095% | 2.0% | 1852 |
| OAS@2010-06-17 | OAS | 0.092% | 1.9% | 876 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-26 | SANM@2004-01-02 | SANM | -0.08715 | 10.2% | -0.8859% | -1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00687 | 119.6% | 0.8214% | 1.7% |  |
| 2020-03-24 | ICHR@2016-12-09 | ICHR | 0.05534 | 11.7% | 0.6496% | 1.4% |  |
| 2020-04-06 | QRVO@2015-01-02 | QRVO | 0.05110 | 12.5% | 0.6380% | 1.4% |  |
| 2020-03-24 | ONNN@2004-01-02 | ON | -0.03032 | 20.5% | -0.6229% | -1.3% |  |
| 2020-04-06 | CRUS@2004-01-02 | CRUS | -0.05604 | 11.1% | -0.6209% | -1.3% |  |
| 2020-04-06 | PCTY@2014-03-19 | PCTY | 0.05458 | 11.3% | 0.6157% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00552 | 108.0% | 0.5957% | 1.3% |  |
| 2020-03-24 | RHI@2004-01-02 | RHI | 0.04029 | 14.7% | 0.5908% | 1.3% |  |
| 2020-03-27 | SANM@2004-01-02 | SANM | -0.06456 | -9.1% | 0.5865% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.29 | 1.01 |

## Trials

Trials in this window, every evaluation counted: **69,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
