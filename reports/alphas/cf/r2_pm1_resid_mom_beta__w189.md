# r2_pm1_resid_mom_beta__w189

T-stat of the residual over 9-1 months (t-189..t-22).

Family PM, catalogue idea PM1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.57 / -1.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.03 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1419% / 12% / 384% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 1.48 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.48% / 0.69% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.16 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.18 | -0.04 |
| residual Sharpe after momentum and reversal | -0.57 | -0.42 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.15 |
| rank IC x 100 | 0.65 | 1.17 |
| IC t-stat | 1.48 | 2.04 |
| P&L t-stat, gross, unsmoothed | -0.27 | -0.06 |
| Sharpe, gross, best-net half-life | 0.04 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.08 |
| best-net half-life | 60 | 40 |
| style R² | 0.91 | 0.94 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.04 | **-0.57** | 0.90 | 0.05 | 0.90 |
| unsmoothed (h0) | -0.18 | -1.40 | 0.99 | -0.02 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.28 | -0.27 | 0.08 | 0.00 | -0.04 | -0.23 | 0.93 | 0.08 | 0.10 | 0.27 | -0.11 | -0.01 | 0.16 | 0.00 | 0.16 | 0.91 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.18 | -2.69% | 1.46% | 11.6% |
| 2 | -0.39 | -0.21 | -2.09% | 0.71% | 5.6% |
| 5 | -0.35 | -0.20 | -1.84% | 0.53% | 4.2% |
| 10 | -0.28 | -0.15 | -1.45% | 0.45% | 3.6% |
| 20 | -0.18 | -0.05 | -0.90% | 0.40% | 3.1% |
| 40 | -0.09 | 0.03 | -0.47% | 0.37% | 2.9% |
| 60 | -0.09 | 0.04 | -0.42% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.65 | 0.68 | 0.67 | 0.72 | 0.71 | 0.71 | 0.69 | 0.73 | 0.77 | 0.77 | 0.77 | 0.81 | 0.82 | 0.80 | 0.81 | 0.85 | 0.85 | 0.83 | 0.83 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.64 | 0.03 | -0.08 | -0.24 | -0.51 | 0.03 | -0.08 |
| 2023 | 0.66 | 0.05 | -0.10 | -0.11 | -0.51 | 0.05 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.04

- Top 1% of name-days: -1419% of the gross P&L (12% of the absolute contributions); top 10 names: 384%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.13% against 0.19%).
- Against the market: long side -0.48% a year (Sharpe -0.18), short side 0.69% (Sharpe 0.28; positive = its names lagged the market); long share -222%. Raw: long 0.34%, short -0.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 0.17% | 0.08 | 0.33 |
| mid | 198% | 0.37% | 0.20 | 0.34 |
| high | -186% | -0.35% | -0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.178% | 93.9% | 376 |
| PRVB@2018-07-24 |  | 0.147% | 77.7% | 81 |
| RXDX@2021-03-12 |  | 0.113% | 59.9% | 187 |
| NINE@2018-01-19 | NINE | -0.105% | -55.7% | 81 |
| HSAC@2019-06-21 | IMVT | 0.105% | 55.4% | 249 |
| MOTV@2004-06-25 | FRGE | -0.104% | -55.0% | 64 |
| WTW@2004-01-02 | WW | 0.100% | 52.7% | 335 |
| ELF@2016-09-22 | ELF | 0.098% | 52.1% | 501 |
| EHTH@2006-10-13 | EHTH | 0.098% | 51.7% | 189 |
| HYFM@2020-12-10 | HYFM | 0.097% | 51.5% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00126 | 259.7% | 0.3273% | 87.1% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00162 | 97.0% | 0.1572% | 41.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00093 | 165.7% | 0.1539% | 40.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00095 | 118.4% | -0.1124% | -29.9% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00202 | 50.6% | 0.1025% | 27.3% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00141 | 69.7% | 0.0985% | 26.2% |  |
| 2023-08-01 | TGTX@2013-05-30 | TGTX | 0.00178 | -49.3% | -0.0876% | -23.3% |  |
| 2023-05-05 | PACW@2008-05-14 | PACW | -0.00107 | 81.7% | -0.0872% | -23.2% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00105 | 82.8% | 0.0870% | 23.1% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | 0.00188 | -45.6% | -0.0860% | -22.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 366% of the gross P&L (11% of the absolute contributions); top 10 names: -90%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.29% against -0.98%).
- Against the market: long side -0.89% a year (Sharpe -0.32), short side -0.06% (Sharpe -0.02; positive = its names lagged the market); long share 94%. Raw: long -0.08%, short -0.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.01% | -0.01 | 0.32 |
| mid | 50% | -0.49% | -0.25 | 0.34 |
| high | 49% | -0.48% | -0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SMCI@2007-03-29 | SMCI | 0.138% | -14.1% | 376 |
| CVNA@2017-04-28 | CVNA | 0.123% | -12.6% | 481 |
| PRVB@2018-07-24 |  | 0.123% | -12.6% | 81 |
| EVA@2015-04-29 | EVA | 0.118% | -12.1% | 378 |
| FRC@2010-12-09 |  | 0.114% | -11.7% | 333 |
| NNOX@2020-08-21 | NNOX | -0.094% | 9.6% | 501 |
| ELF@2016-09-22 | ELF | 0.091% | -9.3% | 501 |
| RETA@2016-05-26 |  | 0.090% | -9.2% | 439 |
| CUTR@2004-03-31 | CUTR | 0.087% | -8.9% | 461 |
| HYFM@2020-12-10 | HYFM | 0.086% | -8.8% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00104 | 259.7% | 0.2699% | -13.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00066 | 198.9% | 0.1312% | -6.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00134 | -67.2% | 0.0900% | -4.6% |  |
| 2022-08-09 | VTNR@2013-02-13 | VTNR | 0.00201 | -44.2% | -0.0888% | 4.6% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00103 | 82.8% | 0.0849% | -4.4% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00156 | 50.6% | 0.0791% | -4.1% |  |
| 2022-11-02 | CDLX@2018-02-09 | CDLX | -0.00147 | -53.4% | 0.0783% | -4.0% |  |
| 2022-10-06 | GCP@2016-02-04 | AMV | 0.00079 | 95.5% | 0.0756% | -3.9% |  |
| 2022-03-18 | STNE@2018-10-25 | STNE | -0.00175 | 42.0% | -0.0737% | 3.8% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.00145 | -49.4% | 0.0716% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.44 | 0.90 |

## Trials

Trials in this window, every evaluation counted: **246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
