# r2_fq4_sbc_burden

Stock-pay burden: -(TTM stock pay / TTM gross profit), 0.4 x revenue where gross profit is missing, clipped at -2; stock pay 0 where untagged with CFO; ex-financials.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.37 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.43 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 12% / -16% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 1.27 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0043 / 1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.37 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.37 | 0.36 |
| residual Sharpe after momentum and reversal | 0.37 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.42 |
| rank IC x 100 | 0.53 | 1.35 |
| IC t-stat | 1.27 | 2.05 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.57 |
| Sharpe, gross, best-net half-life | 0.39 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.30 |
| best-net half-life | 5 | 5 |
| style R² | 0.77 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.39 | **0.37** | 0.06 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.37 | 0.35 | 0.06 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.24 | -0.45 | -0.20 | -0.21 | -0.18 | 0.10 | -0.04 | -0.03 | 0.25 | 0.42 | 0.62 | 0.64 | 0.64 | -0.21 | 0.77 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.37 | 0.89% | 0.40% | 3.2% |
| 2 | 0.24 | 0.39 | 1.01% | 0.34% | 2.7% |
| 5 | 0.25 | 0.39 | 1.02% | 0.33% | 2.6% |
| 10 | 0.23 | 0.37 | 0.94% | 0.32% | 2.6% |
| 20 | 0.19 | 0.33 | 0.76% | 0.32% | 2.5% |
| 40 | 0.15 | 0.29 | 0.62% | 0.32% | 2.6% |
| 60 | 0.14 | 0.28 | 0.54% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.48 | 0.43 | 0.42 | 0.41 | 0.44 | 0.45 | 0.42 | 0.37 | 0.39 | 0.36 | 0.36 | 0.37 | 0.36 | 0.36 | 0.34 | 0.34 | 0.31 | 0.36 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.95 | 0.83 | 0.70 | 0.81 | 0.67 | 0.83 | 0.70 |
| 2023 | 0.11 | -0.22 | -0.38 | -0.23 | -0.42 | -0.22 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.39

- Top 1% of name-days: -62% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.74% against 1.60%).
- Against the market: long side 1.20% a year (Sharpe 0.54), short side 0.36% (Sharpe 0.15; positive = its names lagged the market); long share 77%. Raw: long 2.10%, short -0.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.21% | 0.13 | 0.32 |
| mid | 49% | 0.78% | 0.46 | 0.34 |
| high | 38% | 0.61% | 0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.205% | 12.8% | 378 |
| BLNK@2018-02-14 | BLNK | -0.194% | -12.1% | 419 |
| MAXR@2017-10-10 |  | 0.169% | 10.5% | 355 |
| EBIX@2004-01-02 | EBIX | -0.163% | -10.2% | 482 |
| RETA@2016-05-26 |  | -0.159% | -9.9% | 439 |
| FTI@2004-01-02 | FTI | 0.151% | 9.4% | 501 |
| CENX@2004-01-02 | CENX | 0.141% | 8.8% | 480 |
| RXDX@2021-03-12 |  | -0.140% | -8.8% | 187 |
| CYH@2004-01-02 | CYH | -0.134% | -8.3% | 125 |
| DISH@2004-01-02 | DISH | -0.128% | -8.0% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00280 | 124.8% | 0.3489% | 11.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00095 | 259.7% | -0.2476% | -7.8% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00376 | 57.7% | 0.2168% | 6.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00129 | 165.7% | -0.2130% | -6.7% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00203 | 93.9% | 0.1910% | 6.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00095 | 198.9% | -0.1888% | -5.9% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00229 | -56.7% | -0.1296% | -4.1% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00135 | 92.9% | 0.1256% | 3.9% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00228 | 54.1% | -0.1235% | -3.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00108 | 109.2% | -0.1174% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -67% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.66% against 1.54%).
- Against the market: long side 1.16% a year (Sharpe 0.52), short side 0.33% (Sharpe 0.14; positive = its names lagged the market); long share 78%. Raw: long 2.06%, short -0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.23% | 0.14 | 0.32 |
| mid | 48% | 0.74% | 0.44 | 0.34 |
| high | 37% | 0.56% | 0.32 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.203% | 13.2% | 378 |
| BLNK@2018-02-14 | BLNK | -0.195% | -12.7% | 419 |
| MAXR@2017-10-10 |  | 0.169% | 11.0% | 355 |
| EBIX@2004-01-02 | EBIX | -0.168% | -10.9% | 482 |
| FTI@2004-01-02 | FTI | 0.150% | 9.8% | 501 |
| RETA@2016-05-26 |  | -0.145% | -9.4% | 439 |
| RXDX@2021-03-12 |  | -0.138% | -9.0% | 187 |
| CYH@2004-01-02 | CYH | -0.132% | -8.6% | 125 |
| DISH@2004-01-02 | DISH | -0.129% | -8.4% | 461 |
| GSAH@2018-07-30 | VRT | 0.125% | 8.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00279 | 124.8% | 0.3479% | 11.4% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00095 | 259.7% | -0.2458% | -8.1% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00370 | 57.7% | 0.2131% | 7.0% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00127 | 165.7% | -0.2106% | -6.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00215 | 93.9% | 0.2022% | 6.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00075 | 198.9% | -0.1483% | -4.9% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00228 | -56.7% | -0.1295% | -4.2% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00134 | 92.9% | 0.1248% | 4.1% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00228 | 54.1% | -0.1236% | -4.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00108 | 109.2% | -0.1183% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.91 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **1,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
