# r2_fq86_fscore__cont_lvl_noiss

__cont_lvl without the issuance quantity: mean rank of NI / A_lag, CFO / A_lag and (CFO - NI) / A_lag.

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 2.86 |
| IC t-stat (Newey-West, 10 lags) | 8.22 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 8.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.32 |
| residual Sharpe after momentum and reversal | 0.94 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.46 |
| rank IC x 100 | 0.83 | 1.05 |
| IC t-stat | 8.22 | 6.56 |
| P&L t-stat, gross, unsmoothed | 2.71 | 0.91 |
| Sharpe, gross, best-net half-life | 0.94 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.14 |
| best-net half-life | 0 | 0 |
| style R² | 0.33 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.94** | 0.07 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.94 | 0.94 | 0.07 | -0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | -0.30 | 0.08 | 0.02 | -0.18 | 0.11 | 0.06 | -0.02 | 0.19 | 0.02 | -0.07 | 0.43 | -0.03 | -0.01 | 0.33 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.62 | 0.94 | 1.19% | 0.37% | 2.9% |
| 2 | 0.53 | 0.83 | 1.02% | 0.32% | 2.5% |
| 5 | 0.48 | 0.77 | 0.92% | 0.30% | 2.4% |
| 10 | 0.45 | 0.73 | 0.85% | 0.29% | 2.3% |
| 20 | 0.39 | 0.67 | 0.74% | 0.28% | 2.2% |
| 40 | 0.38 | 0.66 | 0.72% | 0.26% | 2.1% |
| 60 | 0.36 | 0.63 | 0.67% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.80 | 0.77 | 0.76 | 0.76 | 0.75 | 0.74 | 0.73 | 0.72 | 0.71 | 0.71 | 0.71 | 0.70 | 0.70 | 0.70 | 0.69 | 0.69 | 0.68 | 0.67 | 0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | -0.65 | -1.09 | -0.65 | -1.09 | -0.65 | -1.09 |
| 2013 | 0.41 | -0.38 | -0.85 | -0.38 | -0.85 | -0.38 | -0.85 |
| 2014 | 0.94 | 0.19 | -0.19 | 0.19 | -0.19 | 0.19 | -0.19 |
| 2015 | 0.95 | 1.87 | 1.49 | 1.87 | 1.49 | 1.87 | 1.49 |
| 2016 | 0.73 | 2.41 | 2.02 | 2.41 | 2.02 | 2.41 | 2.02 |
| 2017 | 1.29 | 1.08 | 0.71 | 1.08 | 0.71 | 1.08 | 0.71 |
| 2018 | 1.44 | 2.21 | 1.90 | 2.21 | 1.90 | 2.21 | 1.90 |
| 2019 | 0.03 | -1.60 | -1.98 | -1.60 | -1.98 | -1.60 | -1.98 |
| 2020 | 0.12 | -0.38 | -0.64 | -0.38 | -0.64 | -0.38 | -0.64 |
| 2021 | 2.04 | 3.45 | 3.22 | 3.45 | 3.22 | 3.45 | 3.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: -54% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 2.08% against 1.81%).
- Against the market: long side 1.10% a year (Sharpe 0.79), short side 0.69% (Sharpe 0.45; positive = its names lagged the market); long share 61%. Raw: long 8.97%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.77% | 0.79 | 0.32 |
| mid | 25% | 0.46% | 0.46 | 0.34 |
| high | 32% | 0.58% | 0.60 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.058% | 3.2% | 147 |
| NFLX@2004-01-02 | NFLX | -0.058% | -3.2% | 2517 |
| AVII@2004-01-02 | SRPT | -0.054% | -3.0% | 2328 |
| ALGN@2004-01-02 | ALGN | 0.054% | 3.0% | 2517 |
| MED@2004-01-02 | MED | 0.053% | 2.9% | 2402 |
| DPZ@2004-07-13 | DPZ | 0.049% | 2.7% | 2477 |
| ABMD@2004-01-02 | ABMD | 0.048% | 2.7% | 2410 |
| SEDG@2015-03-26 | SEDG | 0.048% | 2.7% | 1421 |
| UBNT@2011-10-14 | UI | 0.048% | 2.6% | 2307 |
| ALNY@2004-05-28 | ALNY | -0.044% | -2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00162 | 199.7% | -0.3245% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00084 | 295.4% | -0.2474% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00140 | 146.0% | 0.2037% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1764% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00090 | 170.8% | -0.1533% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00091 | 168.1% | -0.1527% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1400% | -0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00134 | 97.6% | -0.1305% | -0.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00136 | -92.8% | 0.1262% | 0.7% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00065 | 193.5% | -0.1259% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.88 | 0.71 | 0.90 |

## Trials

Trials in this window, every evaluation counted: **84,373**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
