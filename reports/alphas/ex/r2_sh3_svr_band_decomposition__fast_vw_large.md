# r2_sh3_svr_band_decomposition__fast_vw_large

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; volume-weighted fast band, more liquid half only.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.55** |
| Sharpe, gross, unsmoothed | 1.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.42 / 1.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.57 / 1.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.14 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 3.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.55 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 8.8% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.55 | 1.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.55 | 1.47 |
| residual Sharpe after momentum and reversal | 1.42 | 1.40 |
| Sharpe, gross, returns clipped at ±30% | 1.57 | 1.50 |
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 3.14 | 3.31 |
| P&L t-stat, gross, unsmoothed | 4.93 | 4.87 |
| Sharpe, gross, best-net half-life | 0.64 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.55 | **1.42** | 0.01 | 0.06 | 0.03 |
| unsmoothed (h0) | 1.55 | 1.42 | 0.01 | 0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.10 | -0.05 | 0.04 | 0.11 | 0.13 | -0.11 | -0.04 | 0.03 | -0.08 | -0.03 | -0.11 | -0.03 | 0.04 | 0.08 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.55 | 1.55 | -4.33% | 5.97% | 47.4% |
| 2 | -1.93 | 0.91 | -2.39% | 3.27% | 25.9% |
| 5 | -1.32 | 0.76 | -1.69% | 2.41% | 19.1% |
| 10 | -0.85 | 0.77 | -1.14% | 1.93% | 15.3% |
| 20 | -0.48 | 0.76 | -0.70% | 1.55% | 12.3% |
| 40 | -0.25 | 0.68 | -0.41% | 1.25% | 10.0% |
| 60 | -0.13 | 0.64 | -0.23% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.04 | -0.02 | -0.06 | 0.00 | -0.01 | -0.02 | -0.04 | 0.01 | 0.03 | 0.01 | -0.03 | -0.03 | -0.00 | 0.05 | 0.02 | 0.00 | 0.01 | 0.00 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.35 | -5.29 | 0.35 | -5.29 | 0.87 | 0.21 |
| 2013 | 0.44 | 3.02 | -3.64 | 3.02 | -3.64 | 2.92 | 1.70 |
| 2014 | 0.44 | 2.78 | -3.07 | 2.78 | -3.07 | 0.78 | -0.10 |
| 2015 | 0.38 | 2.48 | -3.33 | 2.48 | -3.33 | 0.66 | -0.43 |
| 2016 | -0.03 | 2.40 | -2.83 | 2.40 | -2.83 | -0.53 | -1.47 |
| 2017 | 0.29 | 2.17 | -4.02 | 2.17 | -4.02 | 0.86 | -0.14 |
| 2018 | -0.24 | 0.16 | -5.00 | 0.16 | -5.00 | 1.23 | 0.31 |
| 2019 | 0.00 | -0.12 | -5.43 | -0.12 | -5.43 | 0.25 | -0.67 |
| 2020 | 0.04 | 1.93 | -1.53 | 1.93 | -1.53 | -0.39 | -0.94 |
| 2021 | 0.04 | 0.92 | -3.24 | 0.92 | -3.24 | 0.98 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.55

- Top 1% of name-days: 45% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.57 (return a year 1.87% against 1.89%).
- Against the market: long side 1.23% a year (Sharpe 0.69), short side 0.64% (Sharpe 0.37; positive = its names lagged the market); long share 66%. Raw: long 9.09%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.37 | 0.00 |
| mid | 42% | 0.79% | 0.92 | 0.36 |
| high | 58% | 1.10% | 1.13 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HP@2004-01-02 | HP | 0.054% | 2.8% | 2226 |
| TCK@2006-06-29 | TECK | 0.052% | 2.7% | 2432 |
| CNQ@2004-01-02 | CNQ | 0.051% | 2.7% | 2517 |
| XEC@2004-01-02 |  | 0.043% | 2.3% | 2465 |
| TLRY@2018-07-19 | TLRY | -0.043% | -2.3% | 586 |
| SEE@2004-01-02 | SEE | -0.038% | -2.0% | 2517 |
| THO@2004-01-02 | THO | 0.037% | 2.0% | 1723 |
| IPOA@2017-09-29 | SPCE | -0.037% | -1.9% | 518 |
| MUR@2004-01-02 | MUR | 0.035% | 1.9% | 2517 |
| SPN@2004-01-02 | SPN | 0.035% | 1.8% | 1586 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00213 | 140.1% | 0.2979% | 1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00138 | 199.7% | -0.2763% | -1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00162 | 108.0% | 0.1747% | 0.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00224 | 76.2% | -0.1708% | -0.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00183 | -92.8% | 0.1699% | 0.9% | yes |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00164 | 92.7% | 0.1519% | 0.8% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00180 | 81.6% | -0.1472% | -0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00147 | 99.8% | 0.1469% | 0.8% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00201 | 68.7% | -0.1384% | -0.7% |  |
| 2019-12-05 | SAGE@2014-07-18 | SAGE | -0.00211 | -59.7% | 0.1261% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.12 | 0.19 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **26,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
