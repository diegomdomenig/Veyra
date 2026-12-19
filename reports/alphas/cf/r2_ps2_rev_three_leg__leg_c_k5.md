# r2_ps2_rev_three_leg__leg_c_k5

Minus the VWAP -> close leg, 2^(-j/2) over the 5 newest full days (close panel).

Family PS, catalogue idea PS2; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 11% / -7% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.50 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.91 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 9.1% |
| cost-model cost a year | 3.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / 0.97% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.83 |
| residual Sharpe after momentum and reversal | 0.77 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.79 |
| rank IC x 100 | -0.18 | -0.04 |
| IC t-stat | -0.72 | -0.09 |
| P&L t-stat, gross, unsmoothed | 0.91 | 1.26 |
| Sharpe, gross, best-net half-life | 0.29 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.77** | 0.03 | 0.47 | 0.52 |
| unsmoothed (h0) | 0.68 | 0.77 | 0.03 | 0.47 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.41 | 0.38 | -0.05 | 0.03 | -0.03 | 0.45 | -0.56 | -0.29 | -0.07 | -0.41 | 0.10 | 0.10 | -0.10 | 0.09 | -0.01 | 0.56 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.91 | 0.68 | -7.68% | 9.21% | 73.1% |
| 2 | -1.65 | 0.13 | -4.64% | 4.77% | 37.8% |
| 5 | -1.26 | -0.04 | -3.65% | 3.29% | 26.1% |
| 10 | -0.86 | 0.07 | -2.47% | 2.43% | 19.3% |
| 20 | -0.52 | 0.19 | -1.50% | 1.79% | 14.2% |
| 40 | -0.34 | 0.21 | -0.98% | 1.34% | 10.6% |
| 60 | -0.21 | 0.29 | -0.58% | 1.15% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.24 | -0.50 | -0.46 | -0.47 | -0.14 | -0.24 | -0.35 | -0.18 | -0.20 | -0.22 | -0.16 | -0.05 | -0.01 | 0.10 | 0.03 | -0.05 | -0.04 | 0.07 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.39 | 0.49 | -2.52 | 0.49 | -2.52 | 0.02 | -0.40 |
| 2023 | 0.02 | 1.01 | -3.71 | 1.01 | -3.71 | 0.72 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 83% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.54% against 1.78%).
- Against the market: long side 1.36% a year (Sharpe 0.89), short side 0.42% (Sharpe 0.31; positive = its names lagged the market); long share 77%. Raw: long 2.29%, short -0.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.21% | -0.18 | 0.34 |
| mid | 117% | 2.09% | 1.75 | 0.34 |
| high | -5% | -0.09% | -0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.169% | 9.5% | 436 |
| MARA@2014-07-28 | MARA | -0.128% | -7.2% | 481 |
| BBIO@2019-06-27 | BBIO | 0.104% | 5.8% | 501 |
| AMC@2013-12-18 | AMC | -0.095% | -5.3% | 417 |
| BBBY@2004-01-02 | BBBY | -0.094% | -5.2% | 190 |
| XP@2019-12-11 | XP | 0.091% | 5.1% | 501 |
| CYTK@2004-04-29 | CYTK | -0.088% | -5.0% | 500 |
| EBIX@2004-01-02 | EBIX | -0.084% | -4.7% | 482 |
| CLB@2004-01-02 | CLB | 0.080% | 4.5% | 501 |
| IPOE@2020-11-30 | SOFI | -0.078% | -4.4% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00108 | 198.9% | 0.2158% | 6.1% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00163 | 82.0% | 0.1334% | 3.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00077 | 165.7% | -0.1270% | -3.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00082 | 135.8% | -0.1116% | -3.1% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00116 | 82.5% | -0.0955% | -2.7% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00118 | 75.9% | 0.0893% | 2.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00067 | 124.8% | 0.0831% | 2.3% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00111 | 67.7% | 0.0753% | 2.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00029 | 259.7% | 0.0744% | 2.1% |  |
| 2023-10-10 | AKRO@2019-06-20 | AKRO | -0.00119 | -62.6% | 0.0744% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.62 | 0.21 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **5,734**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
