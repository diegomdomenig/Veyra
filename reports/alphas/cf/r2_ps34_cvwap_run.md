# r2_ps34_cvwap_run

Minus 2^(-j/3) over the 5 newest full days (close panel) of the industry-relative ln(close/VWAP) over sigma_id (catalogue main).

Family PS, catalogue idea PS34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 11% / -9% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0024 / -0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.69 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 8.7% |
| cost-model cost a year | 3.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / 0.89% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.61 |
| residual Sharpe after momentum and reversal | 0.61 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.57 |
| rank IC x 100 | -0.24 | -0.22 |
| IC t-stat | -0.96 | -0.54 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.96 |
| Sharpe, gross, best-net half-life | 0.25 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.61** | 0.03 | 0.49 | 0.56 |
| unsmoothed (h0) | 0.56 | 0.61 | 0.03 | 0.49 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.41 | 0.38 | -0.05 | 0.02 | -0.03 | 0.45 | -0.56 | -0.28 | -0.06 | -0.41 | 0.10 | 0.10 | -0.09 | 0.09 | -0.01 | 0.56 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.69 | 0.56 | -7.13% | 8.35% | 66.3% |
| 2 | -1.64 | 0.03 | -4.58% | 4.42% | 35.1% |
| 5 | -1.26 | -0.10 | -3.63% | 3.09% | 24.5% |
| 10 | -0.87 | 0.02 | -2.49% | 2.30% | 18.2% |
| 20 | -0.54 | 0.14 | -1.56% | 1.70% | 13.5% |
| 40 | -0.36 | 0.17 | -1.04% | 1.27% | 10.1% |
| 60 | -0.22 | 0.25 | -0.63% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.29 | -0.50 | -0.47 | -0.47 | -0.17 | -0.25 | -0.36 | -0.19 | -0.23 | -0.22 | -0.15 | -0.03 | 0.02 | 0.07 | 0.01 | -0.05 | -0.02 | 0.09 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.48 | 0.28 | -2.44 | 0.28 | -2.44 | 0.00 | -0.40 |
| 2023 | 0.01 | 1.03 | -3.27 | 1.03 | -3.27 | 0.65 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 101% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.24% against 1.47%).
- Against the market: long side 1.24% a year (Sharpe 0.81), short side 0.23% (Sharpe 0.17; positive = its names lagged the market); long share 84%. Raw: long 2.17%, short -0.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.37% | -0.31 | 0.34 |
| mid | 138% | 2.04% | 1.70 | 0.34 |
| high | -13% | -0.20% | -0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.167% | 11.3% | 436 |
| MARA@2014-07-28 | MARA | -0.130% | -8.8% | 481 |
| BBIO@2019-06-27 | BBIO | 0.104% | 7.1% | 501 |
| BBBY@2004-01-02 | BBBY | -0.095% | -6.4% | 190 |
| AMC@2013-12-18 | AMC | -0.092% | -6.3% | 417 |
| CYTK@2004-04-29 | CYTK | -0.085% | -5.7% | 500 |
| XP@2019-12-11 | XP | 0.084% | 5.7% | 501 |
| YMAB@2018-09-21 | YMAB | -0.080% | -5.5% | 210 |
| IPOE@2020-11-30 | SOFI | -0.080% | -5.4% | 439 |
| NVCR@2015-10-02 | NVCR | 0.078% | 5.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00101 | 198.9% | 0.2008% | 6.9% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00163 | 82.0% | 0.1334% | 4.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00097 | 135.8% | -0.1314% | -4.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00078 | 165.7% | -0.1298% | -4.4% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00119 | 82.5% | -0.0982% | -3.4% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00119 | 75.9% | 0.0900% | 3.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00064 | 124.8% | 0.0804% | 2.7% |  |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | 0.00108 | 68.5% | 0.0742% | 2.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00089 | 81.7% | 0.0731% | 2.5% |  |
| 2022-08-22 | AMC@2013-12-18 | AMC | 0.00173 | -42.0% | -0.0724% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.68 | 0.19 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **6,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
