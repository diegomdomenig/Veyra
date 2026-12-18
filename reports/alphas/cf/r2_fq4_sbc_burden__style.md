# r2_fq4_sbc_burden__style

Rank of the main score residualised each session on the ranks of book, sales and earnings to price, sales growth and 12-1 momentum (burden among firms of the same valuation, growth and trend).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.07 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | -0.18 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -285% / 11% / -46% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / -1.24% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.44.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | 0.16 |
| best-gross half-life | 2 | 40 |
| Sharpe, gross, unsmoothed | -0.17 | 0.13 |
| residual Sharpe after momentum and reversal | -0.07 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | 0.16 |
| rank IC x 100 | -0.00 | 0.50 |
| IC t-stat | -0.00 | 1.65 |
| P&L t-stat, gross, unsmoothed | -0.26 | 0.21 |
| Sharpe, gross, best-net half-life | -0.20 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.01 |
| best-net half-life | 10 | 60 |
| style R² | 0.35 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | -0.16 | **-0.07** | -0.17 | 0.02 | 0.22 |
| unsmoothed (h0) | -0.17 | -0.08 | -0.17 | 0.02 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.08 | -0.19 | -0.06 | -0.21 | -0.01 | -0.43 | -0.08 | 0.14 | -0.04 | 0.14 | 0.17 | 0.08 | 0.23 | -0.07 | 0.35 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.17 | -1.19% | 0.62% | 5.0% |
| 2 | -0.50 | -0.16 | -0.96% | 0.39% | 3.1% |
| 5 | -0.51 | -0.20 | -0.97% | 0.34% | 2.7% |
| 10 | -0.50 | -0.20 | -0.95% | 0.32% | 2.5% |
| 20 | -0.54 | -0.25 | -1.02% | 0.31% | 2.4% |
| 40 | -0.58 | -0.29 | -1.09% | 0.30% | 2.4% |
| 60 | -0.61 | -0.31 | -1.13% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.01 | -0.02 | -0.02 | -0.04 | -0.01 | -0.01 | -0.02 | -0.04 | -0.02 | -0.03 | -0.04 | -0.05 | -0.05 | -0.05 | -0.03 | -0.02 | -0.02 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.03 | 0.14 | -0.20 | 0.14 | -0.32 | 0.05 | -0.26 |
| 2023 | -0.03 | -0.50 | -0.84 | -0.51 | -0.97 | -0.47 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe -0.16

- Top 1% of name-days: -285% of the gross P&L (11% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.32% against -0.31%).
- Against the market: long side 0.89% a year (Sharpe 0.66), short side -1.18% (Sharpe -0.87; positive = its names lagged the market); long share -305%. Raw: long 1.80%, short -2.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -151% | 0.47% | 0.43 | 0.33 |
| mid | 151% | -0.47% | -0.50 | 0.33 |
| high | 100% | -0.31% | -0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.184% | 59.3% | 419 |
| SMCI@2007-03-29 | SMCI | -0.180% | 57.9% | 376 |
| MAXR@2017-10-10 |  | 0.140% | -45.1% | 340 |
| CENX@2004-01-02 | CENX | 0.139% | -44.8% | 480 |
| FTI@2004-01-02 | FTI | 0.126% | -40.4% | 501 |
| RXDX@2021-03-12 |  | -0.114% | 36.7% | 182 |
| FTAI@2015-05-15 | FTAI | 0.110% | -35.4% | 501 |
| RAD@2004-01-02 | RAD | -0.108% | 34.8% | 231 |
| SPR@2006-11-21 | SPR | 0.107% | -34.5% | 288 |
| GSAH@2018-07-30 | VRT | 0.106% | -34.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00231 | 124.8% | 0.2888% | -46.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00089 | 198.9% | -0.1773% | 28.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00103 | 165.7% | -0.1711% | 27.7% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00170 | 92.9% | 0.1578% | -25.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00112 | 109.2% | -0.1221% | 19.7% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00134 | 87.8% | 0.1177% | -19.0% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00124 | 93.9% | 0.1160% | -18.8% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00208 | 54.1% | -0.1128% | 18.2% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00183 | 57.7% | 0.1058% | -17.1% |  |
| 2023-08-21 | NSSC@2004-02-24 | NSSC | 0.00225 | -45.0% | -0.1012% | 16.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: -259% of the gross P&L (11% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.34% against -0.32%).
- Against the market: long side 0.85% a year (Sharpe 0.64), short side -1.17% (Sharpe -0.85; positive = its names lagged the market); long share -266%. Raw: long 1.77%, short -2.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -175% | 0.56% | 0.51 | 0.33 |
| mid | 160% | -0.51% | -0.55 | 0.33 |
| high | 115% | -0.37% | -0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.184% | 58.0% | 419 |
| SMCI@2007-03-29 | SMCI | -0.180% | 56.8% | 376 |
| MAXR@2017-10-10 |  | 0.141% | -44.5% | 336 |
| FTI@2004-01-02 | FTI | 0.125% | -39.6% | 501 |
| CENX@2004-01-02 | CENX | 0.113% | -35.7% | 480 |
| RXDX@2021-03-12 |  | -0.111% | 34.9% | 178 |
| FTAI@2015-05-15 | FTAI | 0.110% | -34.7% | 501 |
| RAD@2004-01-02 | RAD | -0.108% | 33.9% | 231 |
| SPR@2006-11-21 | SPR | 0.107% | -33.8% | 288 |
| GSAH@2018-07-30 | VRT | 0.105% | -33.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00233 | 124.8% | 0.2905% | -46.1% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00100 | 165.7% | -0.1655% | 26.2% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00169 | 92.9% | 0.1571% | -24.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00078 | 198.9% | -0.1545% | 24.5% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00147 | 93.9% | 0.1385% | -22.0% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00112 | 109.2% | -0.1220% | 19.3% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00133 | 87.8% | 0.1172% | -18.6% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00212 | 54.1% | -0.1150% | 18.2% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00155 | 68.5% | -0.1059% | 16.8% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00183 | 57.7% | 0.1058% | -16.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.15 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **1,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
