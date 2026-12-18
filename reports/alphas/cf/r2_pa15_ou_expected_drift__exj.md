# r2_pa15_ou_expected_drift__exj

PA15, no position for 5 sessions after a JUMP day (gated).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.97 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 11% / -8% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.40 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.72 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.48 |
| residual Sharpe after momentum and reversal | 0.72 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.94 |
| rank IC x 100 | -0.06 | -0.04 |
| IC t-stat | -0.40 | -0.23 |
| P&L t-stat, gross, unsmoothed | 0.58 | 0.71 |
| Sharpe, gross, best-net half-life | 0.73 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.72** | -0.01 | 0.09 | 0.09 |
| unsmoothed (h0) | 0.40 | 0.30 | 0.08 | 0.22 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | 0.14 | 0.09 | -0.05 | 0.23 | -0.02 | -0.19 | 0.24 | -0.30 | -0.09 | -0.15 | -0.08 | -0.16 | 0.10 | 0.20 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.73 | 0.40 | -4.26% | 4.63% | 36.8% |
| 2 | -1.33 | 0.23 | -2.01% | 2.10% | 16.7% |
| 5 | -1.01 | 0.17 | -1.45% | 1.43% | 11.4% |
| 10 | -0.83 | 0.16 | -1.13% | 1.10% | 8.7% |
| 20 | -0.59 | 0.26 | -0.77% | 0.87% | 6.9% |
| 40 | -0.20 | 0.54 | -0.26% | 0.69% | 5.5% |
| 60 | 0.06 | 0.73 | 0.08% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.03 | -0.03 | 0.01 | 0.09 | 0.05 | -0.02 | 0.01 | -0.03 | 0.10 | 0.04 | 0.06 | 0.11 | 0.05 | 0.10 | 0.03 | -0.04 | 0.03 | 0.03 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.29 | 0.05 | -0.58 | -0.67 | -3.55 | 0.05 | -0.58 |
| 2023 | 0.17 | 1.58 | 0.84 | 1.75 | -1.75 | 1.58 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.18% against 0.94%).
- Against the market: long side 0.54% a year (Sharpe 0.73), short side 0.39% (Sharpe 0.50; positive = its names lagged the market); long share 58%. Raw: long 1.46%, short -0.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.83% | 1.13 | 0.33 |
| mid | -12% | -0.11% | -0.15 | 0.34 |
| high | 23% | 0.22% | 0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | -0.195% | -20.9% | 439 |
| FRC@2010-12-09 |  | 0.125% | 13.4% | 333 |
| VRM@2020-06-09 | VRM | 0.097% | 10.4% | 63 |
| XMTR@2021-06-30 | XMTR | -0.087% | -9.3% | 310 |
| APP@2021-04-15 | APP | -0.084% | -9.0% | 387 |
| BAND@2017-11-10 | BAND | 0.079% | 8.4% | 501 |
| W@2014-10-02 | W | -0.078% | -8.4% | 501 |
| ELF@2016-09-22 | ELF | 0.075% | 8.0% | 501 |
| FGEN@2014-11-14 | FGEN | -0.073% | -7.8% | 376 |
| ATRA@2014-10-16 | ATRA | 0.071% | 7.6% | 145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00126 | 198.9% | -0.2501% | -13.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00110 | 118.4% | -0.1303% | -7.0% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00111 | 109.2% | 0.1210% | 6.5% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00108 | 92.9% | -0.1007% | -5.4% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00157 | -56.9% | 0.0895% | 4.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00070 | 124.8% | -0.0870% | -4.7% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00157 | 54.0% | -0.0848% | -4.6% |  |
| 2022-03-01 | VRM@2020-06-09 | VRM | -0.00174 | -46.5% | 0.0812% | 4.4% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00092 | 87.5% | 0.0802% | 4.3% |  |
| 2023-10-23 | TGH@2007-10-10 | TGH | 0.00173 | 44.7% | 0.0774% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 40% of the gross P&L (10% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.56% against 0.63%).
- Against the market: long side 0.59% a year (Sharpe 0.67), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 93%. Raw: long 1.52%, short -0.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.48% | 0.56 | 0.33 |
| mid | 96% | 0.60% | 0.69 | 0.33 |
| high | -73% | -0.46% | -0.56 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNG@2013-09-27 | RNG | 0.110% | 17.5% | 463 |
| EBIX@2004-01-02 | EBIX | 0.109% | 17.4% | 431 |
| AI@2020-12-09 | AI | -0.092% | -14.7% | 436 |
| UPST@2020-12-16 | UPST | 0.089% | 14.2% | 434 |
| MSTR@2004-01-02 | MSTR | -0.088% | -14.1% | 465 |
| MARA@2014-07-28 | MARA | -0.088% | -14.0% | 353 |
| EYE@2017-10-26 | EYE | -0.079% | -12.7% | 463 |
| ALEC@2019-02-07 | ALEC | 0.077% | 12.3% | 460 |
| NGM@2019-04-04 | NGM | 0.075% | 12.1% | 280 |
| JELD@2017-01-27 | JELD | 0.074% | 11.8% | 470 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00082 | 109.2% | 0.0894% | 7.2% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00104 | -74.6% | 0.0778% | 6.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00061 | 124.8% | -0.0766% | -6.2% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00085 | 81.8% | -0.0698% | -5.6% |  |
| 2022-08-03 | PING@2019-09-19 | PING | 0.00108 | 60.7% | 0.0659% | 5.3% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00095 | -67.2% | 0.0638% | 5.1% |  |
| 2023-06-29 | BTAI@2018-03-08 | BTAI | 0.00096 | -63.8% | -0.0610% | -4.9% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | 0.00114 | 52.0% | 0.0593% | 4.8% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00077 | 75.9% | -0.0588% | -4.7% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00099 | 58.8% | -0.0584% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.15 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **2,024**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
