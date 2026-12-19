# r2_fc82_early_reporter_nowcast__big_mkt

__big (larger half by market cap); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.05 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.06 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 20% / 11% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.94 |
| IC t-stat (Newey-West, 10 lags) | 1.93 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0175 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 2.59% |
| daily turnover | 11.6% |
| cost-model cost a year | 3.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.76% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.71.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.90 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.18 | 0.61 |
| residual Sharpe after momentum and reversal | 1.05 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.94 |
| rank IC x 100 | 0.40 | 0.33 |
| IC t-stat | 1.93 | 1.31 |
| P&L t-stat, gross, unsmoothed | 0.29 | 0.99 |
| Sharpe, gross, best-net half-life | 1.01 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.62 |
| best-net half-life | 10 | 2 |
| style R² | 0.17 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.01 | **1.05** | -0.06 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.18 | 0.17 | 0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.06 | 0.13 | 0.17 | 0.02 | 0.09 | -0.11 | 0.09 | -0.08 | -0.07 | -0.21 | -0.30 | -0.12 | -0.23 | 0.16 | 0.17 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.18 | -1.99% | 3.02% | 24.0% |
| 2 | 0.30 | 0.68 | 1.71% | 1.98% | 15.7% |
| 5 | 0.35 | 0.73 | 1.65% | 1.60% | 12.7% |
| 10 | 0.61 | 1.01 | 2.59% | 1.46% | 11.6% |
| 20 | 0.07 | 0.26 | 0.27% | 0.51% | 4.0% |
| 40 | 0.10 | 0.27 | 0.38% | 0.40% | 3.2% |
| 60 | 0.15 | 0.31 | 0.59% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.22 | 0.27 | 0.23 | 0.19 | 0.34 | 0.47 | 0.30 | 0.28 | 0.27 | 0.28 | 0.30 | 0.32 | 0.33 | 0.42 | 0.32 | 0.27 | 0.21 | 0.02 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.06 | 0.79 | 0.40 | -1.29 | -1.79 | 0.79 | 0.40 |
| 2023 | 0.84 | 1.23 | 0.84 | 1.68 | 1.19 | 1.23 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.01

- Top 1% of name-days: 41% of the gross P&L (20% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 4.43% against 4.26%).
- Against the market: long side 4.76% a year (Sharpe 1.22), short side -0.48% (Sharpe -0.15; positive = its names lagged the market); long share 111%. Raw: long 3.46%, short 0.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.24% | -0.69 | 0.02 |
| mid | -1% | -0.06% | -0.04 | 0.24 |
| high | 107% | 4.56% | 1.26 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.946% | -22.2% | 104 |
| AFRM@2021-01-13 | AFRM | 0.599% | 14.1% | 220 |
| SIVB@2004-01-02 |  | 0.491% | 11.5% | 254 |
| CRWD@2019-06-12 | CRWD | 0.346% | 8.1% | 335 |
| HPQ@2004-01-02 | HPQ | 0.337% | 7.9% | 365 |
| AVGO@2009-08-06 | AVGO | -0.335% | -7.9% | 353 |
| NVDA@2004-01-02 | NVDA | -0.305% | -7.2% | 361 |
| RCL@2004-01-02 | RCL | 0.297% | 7.0% | 404 |
| FIZ@2004-01-02 | FIZZ | -0.288% | -6.8% | 260 |
| RH@2012-11-02 | RH | 0.280% | 6.6% | 325 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-01-21 | NFLX@2004-01-02 | NFLX | 0.04094 | -21.8% | -0.8921% | -10.5% |  |
| 2022-04-20 | NFLX@2004-01-02 | NFLX | 0.02488 | -35.1% | -0.8736% | -10.3% |  |
| 2022-08-26 | AFRM@2021-01-13 | AFRM | -0.02213 | -21.3% | 0.4718% | 5.6% |  |
| 2022-01-21 | SIVB@2004-01-02 | SIVB | -0.04476 | -10.2% | 0.4572% | 5.4% |  |
| 2022-09-01 | OKTA@2017-04-07 | OKTA | 0.01174 | -33.7% | -0.3957% | -4.7% |  |
| 2023-06-01 | CHWY@2019-06-14 | CHWY | -0.01747 | 21.6% | -0.3768% | -4.5% |  |
| 2022-04-20 | DAR@2004-01-02 | DAR | -0.07976 | 4.1% | -0.3270% | -3.9% |  |
| 2023-06-08 | GME@2004-01-02 | GME | -0.01782 | -17.9% | 0.3187% | 3.8% |  |
| 2022-06-02 | CHWY@2019-06-14 | CHWY | -0.01288 | 24.2% | -0.3120% | -3.7% |  |
| 2022-08-18 | CREE@2004-01-02 | WOLF | -0.00970 | 31.9% | -0.3092% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -272% of the gross P&L (19% of the absolute contributions); top 10 names: -133%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.53% against 1.16%).
- Against the market: long side 4.67% a year (Sharpe 0.88), short side -3.52% (Sharpe -0.72; positive = its names lagged the market); long share 405%. Raw: long 8.07%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | -0.78% | -0.57 | 0.01 |
| mid | 9% | 0.10% | 0.05 | 0.14 |
| high | 159% | 1.84% | 0.33 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESTC@2018-10-05 | ESTC | 1.200% | 103.6% | 163 |
| AFRM@2021-01-13 | AFRM | 1.082% | 93.4% | 54 |
| GME@2004-01-02 | GME | -1.055% | -91.1% | 186 |
| CHWY@2019-06-14 | CHWY | -0.957% | -82.6% | 161 |
| CXM@2021-06-23 | CXM | -0.899% | -77.6% | 1 |
| FIVE@2012-07-19 | FIVE | -0.767% | -66.2% | 159 |
| BURL@2013-10-02 | BURL | -0.721% | -62.3% | 89 |
| CRWD@2019-06-12 | CRWD | 0.619% | 53.4% | 168 |
| LULU@2007-07-30 | LULU | -0.608% | -52.5% | 208 |
| AAP@2004-01-02 | AAP | 0.570% | 49.2% | 97 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-07 | CXM@2021-06-23 | CXM | 0.05339 | -33.5% | -1.7871% | -77.6% |  |
| 2022-06-02 | CHWY@2019-06-14 | CHWY | -0.07289 | 24.2% | -1.7655% | -76.7% |  |
| 2022-08-26 | AFRM@2021-01-13 | AFRM | -0.06609 | -21.3% | 1.4095% | 61.2% |  |
| 2022-09-01 | OKTA@2017-04-07 | OKTA | 0.04053 | -33.7% | -1.3659% | -59.3% |  |
| 2023-06-01 | CHWY@2019-06-14 | CHWY | -0.06330 | 21.6% | -1.3653% | -59.3% |  |
| 2022-08-18 | CREE@2004-01-02 | WOLF | -0.02956 | 31.9% | -0.9419% | -40.9% |  |
| 2022-06-02 | PSTG@2015-10-07 | PSTG | -0.04937 | 18.2% | -0.8965% | -38.9% |  |
| 2022-01-21 | NFLX@2004-01-02 | NFLX | 0.04063 | -21.8% | -0.8853% | -38.4% |  |
| 2023-06-02 | MDB@2017-10-19 | MDB | 0.02992 | 28.0% | 0.8380% | 36.4% |  |
| 2022-03-01 | AMBA@2012-10-10 | AMBA | -0.02547 | -31.3% | 0.7974% | 34.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.15 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **7,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
