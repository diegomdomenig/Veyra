# r2_nw78_same_article_laggard

Two-company articles (exactly two tickers, two universe companies; not LIST, analyst or m&a) in the close-to-close window of k: where |z_A - z_B| >= 1.5 and max |z| >= 1.5 (z: industry-adjusted move over sigma63), the laggard (smaller |z|) scores (z_lead - z_lag) / 2, the leader nothing; decayed over rows k+1 .. k+3; every other universe name 0 (variant a).

Family NW, catalogue idea NW78; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 288% / 34% / 109% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0447 / -1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.48% / 1.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.12 |
| residual Sharpe after momentum and reversal | 0.50 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.30 |
| rank IC x 100 | -0.10 | -0.06 |
| IC t-stat | -0.17 | -0.15 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.18 |
| Sharpe, gross, best-net half-life | 0.47 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.50** | -0.01 | -0.08 | 0.02 |
| unsmoothed (h0) | -0.12 | -0.12 | -0.04 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.06 | -0.11 | 0.14 | -0.09 | 0.01 | 0.11 | -0.06 | 0.01 | 0.10 | -0.00 | 0.02 | -0.04 | -0.08 | 0.06 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.65 | -0.12 | -11.30% | 10.22% | 81.1% |
| 2 | -1.47 | -0.49 | -8.02% | 5.10% | 40.5% |
| 5 | -0.71 | 0.07 | -2.95% | 2.99% | 23.8% |
| 10 | -0.43 | 0.16 | -1.57% | 1.92% | 15.2% |
| 20 | -0.27 | 0.20 | -0.87% | 1.24% | 9.9% |
| 40 | -0.03 | 0.36 | -0.08% | 0.86% | 6.8% |
| 60 | 0.11 | 0.47 | 0.31% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.65 | -0.33 | -0.89 | -0.32 | -0.87 | 0.04 | -0.19 | -0.03 | -0.69 | 0.34 | 0.36 | -0.01 | 0.35 | 0.34 | 0.31 | -0.40 | -0.92 | -0.62 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.17 | 1.35 | 1.01 | -0.35 | -1.67 | 1.35 | 1.01 |
| 2023 | 0.95 | -0.50 | -0.86 | 0.19 | -1.67 | -0.50 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 288% of the gross P&L (34% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.07% against 1.29%).
- Against the market: long side -0.48% a year (Sharpe -0.18), short side 1.92% (Sharpe 0.62; positive = its names lagged the market); long share -34%. Raw: long 0.34%, short 0.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.13% | 0.80 | 0.17 |
| mid | -31% | -0.40% | -0.28 | 0.22 |
| high | 43% | 0.56% | 0.23 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACTC@2020-11-25 | PTRA | 0.727% | 56.5% | 123 |
| MQ@2021-06-09 | MQ | 0.703% | 54.6% | 315 |
| DWAC@2021-09-30 | DWAC | -0.570% | -44.2% | 312 |
| PTGX@2016-08-11 | PTGX | 0.454% | 35.2% | 480 |
| TSLA@2010-06-29 | TSLA | -0.406% | -31.5% | 501 |
| MSFT@2004-01-02 | MSFT | 0.375% | 29.1% | 501 |
| INTC@2004-01-02 | INTC | 0.350% | 27.2% | 501 |
| NFLX@2004-01-02 | NFLX | 0.349% | 27.1% | 501 |
| NVDA@2004-01-02 | NVDA | -0.292% | -22.7% | 501 |
| GM@2010-11-18 | GM | -0.287% | -22.3% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-09 | MQ@2021-06-09 | MQ | -0.09370 | -13.9% | 1.3063% | 51.0% |  |
| 2022-06-13 | MQ@2021-06-09 | MQ | -0.07554 | -9.0% | 0.6774% | 26.5% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | -0.01216 | -49.9% | 0.6072% | 23.7% |  |
| 2022-03-14 | CHPT@2021-03-01 | CHPT | -0.06237 | -9.7% | 0.6064% | 23.7% |  |
| 2022-03-16 | CHPT@2021-03-01 | CHPT | -0.05365 | 10.4% | -0.5572% | -21.8% |  |
| 2022-01-28 | AFRM@2021-01-13 | AFRM | -0.03038 | 17.1% | -0.5181% | -20.2% |  |
| 2022-02-10 | AFRM@2021-01-13 | AFRM | -0.02133 | -21.4% | 0.4570% | 17.9% |  |
| 2023-06-27 | XPOF@2021-07-23 | XPOF | -0.01220 | -37.4% | 0.4562% | 17.8% |  |
| 2022-06-15 | MQ@2021-06-09 | MQ | -0.06334 | 7.1% | -0.4525% | -17.7% |  |
| 2023-02-10 | LGF@2004-01-02 | LGF.A | -0.01784 | 25.3% | -0.4521% | -17.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 646% of the gross P&L (51% of the absolute contributions); top 10 names: 648%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.82% against -0.84%).
- Against the market: long side -1.20% a year (Sharpe -0.22), short side 0.38% (Sharpe 0.07; positive = its names lagged the market); long share 146%. Raw: long 0.33%, short -1.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 510% | -4.30% | -1.33 | 0.22 |
| mid | -443% | 3.73% | 1.13 | 0.22 |
| high | 33% | -0.28% | -0.04 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMZN@2004-01-02 | AMZN | -1.762% | 209.2% | 489 |
| ACTC@2020-11-25 | PTRA | 1.514% | -179.8% | 123 |
| KCAC@2020-08-17 | QS | -1.335% | 158.5% | 489 |
| BYND@2019-05-02 | BYND | -1.230% | 146.1% | 489 |
| FB@2012-05-18 | META | -1.198% | 142.2% | 489 |
| UPST@2020-12-16 | UPST | -1.194% | 141.8% | 489 |
| AAPL@2004-01-02 | AAPL | -1.170% | 139.0% | 489 |
| GM@2010-11-18 | GM | -1.026% | 121.9% | 489 |
| DISCB@2005-07-21 | WBD | 1.026% | -121.8% | 387 |
| SI@2019-11-07 | SI | 0.916% | -108.7% | 304 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-04-26 | TSLA@2010-06-29 | TSLA | -0.28135 | -12.2% | 3.4280% | -204.8% |  |
| 2022-01-06 | BYND@2019-05-02 | BYND | -0.14725 | 14.7% | -2.1575% | 128.9% |  |
| 2022-07-12 | BA@2004-01-02 | BA | 0.25484 | 7.4% | 1.8900% | -112.9% |  |
| 2022-03-15 | RTP@2020-11-09 | JOBY | 0.12669 | 14.3% | 1.8142% | -108.4% |  |
| 2023-07-10 | UPST@2020-12-16 | UPST | -0.13640 | 12.4% | -1.6873% | 100.8% |  |
| 2022-02-03 | FB@2012-05-18 | FB | 0.06220 | -26.4% | -1.6414% | 98.0% |  |
| 2022-05-10 | MYOV@2016-10-27 | MYOV | 0.06445 | 24.0% | 1.5491% | -92.5% |  |
| 2022-06-10 | KCAC@2020-08-17 | QS | 0.19965 | -7.7% | -1.5427% | 92.2% |  |
| 2023-03-28 | AMC@2013-12-18 | AMC | 0.11659 | 13.2% | 1.5374% | -91.8% |  |
| 2022-11-16 | DWAC@2021-09-30 | DWAC | 0.09010 | -16.1% | -1.4489% | 86.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | -0.02 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **6,672**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
