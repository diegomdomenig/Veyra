# r2_ow23_forced_vs_chosen_selling__mf_h42_cdown

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 42 sessions, chosen sales only of quarter losers.

Family OW, catalogue idea OW23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.03 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.07 / -0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -236% / 21% / 454% |
| rank IC (1 session ahead), mean | -0.0057 |
| IC information ratio, annualised | -1.22 |
| IC t-stat (Newey-West, 10 lags) | -1.66 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0057 / -1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.54 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / -0.11% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.48 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.38 | -0.15 |
| residual Sharpe after momentum and reversal | 0.03 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.48 |
| rank IC x 100 | -0.57 | -0.05 |
| IC t-stat | -1.66 | -0.17 |
| P&L t-stat, gross, unsmoothed | -0.54 | -0.23 |
| Sharpe, gross, best-net half-life | 0.12 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | 0.21 |
| best-net half-life | 10 | 20 |
| style R² | 0.20 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.12 | **0.03** | 0.18 | -0.01 | 0.18 |
| unsmoothed (h0) | -0.38 | -0.51 | 0.18 | 0.00 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.19 | -0.15 | 0.00 | -0.01 | -0.13 | 0.36 | 0.10 | 0.08 | 0.25 | -0.00 | 0.02 | 0.17 | 0.02 | 0.01 | 0.20 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | -0.38 | -3.23% | 2.07% | 16.4% |
| 2 | -0.81 | -0.14 | -1.87% | 1.29% | 10.2% |
| 5 | -0.46 | 0.07 | -1.03% | 0.93% | 7.4% |
| 10 | -0.32 | 0.12 | -0.70% | 0.71% | 5.6% |
| 20 | -0.40 | -0.02 | -0.84% | 0.55% | 4.4% |
| 40 | -0.57 | -0.22 | -1.14% | 0.45% | 3.6% |
| 60 | -0.54 | -0.21 | -1.08% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.57 | -0.48 | -0.36 | -0.39 | -0.29 | -0.32 | -0.36 | -0.46 | -0.37 | -0.05 | 0.20 | 0.23 | 0.10 | 0.02 | 0.24 | -0.12 | -0.07 | -0.49 | -0.59 | -0.67 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.69 | -0.58 | -1.03 | -0.74 | -1.70 | -0.58 | -1.03 |
| 2023 | -0.45 | 0.83 | 0.40 | -0.02 | -0.99 | 0.83 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.12

- Top 1% of name-days: -236% of the gross P&L (21% of the absolute contributions); top 10 names: 454%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.15% against 0.26%).
- Against the market: long side 0.32% a year (Sharpe 0.20), short side -0.11% (Sharpe -0.06; positive = its names lagged the market); long share 150%. Raw: long 1.27%, short -1.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 138% | 0.35% | 0.22 | 0.33 |
| mid | -353% | -0.91% | -0.60 | 0.34 |
| high | 315% | 0.81% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.380% | 147.8% | 314 |
| MOTV@2021-02-01 | FRGE | -0.288% | -112.2% | 64 |
| TMDX@2019-05-02 | TMDX | -0.239% | -92.9% | 501 |
| BBIO@2019-06-27 | BBIO | 0.226% | 88.0% | 501 |
| BYND@2019-05-02 | BYND | 0.196% | 76.5% | 501 |
| ADPT@2019-06-27 | ADPT | 0.189% | 73.5% | 461 |
| APPY@2007-08-28 | RIOT | 0.185% | 71.9% | 421 |
| CDNA@2014-07-17 | CDNA | 0.184% | 71.5% | 501 |
| SIVB@2004-01-02 |  | 0.173% | 67.5% | 314 |
| EGHT@2004-01-02 | EGHT | 0.162% | 62.9% | 145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00365 | 79.2% | -0.2892% | -56.6% |  |
| 2023-11-14 | IMMY@2013-02-08 | HROW | -0.00772 | -36.0% | 0.2780% | 54.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00255 | 109.2% | -0.2780% | -54.4% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00424 | -57.7% | 0.2449% | 48.0% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00438 | 52.2% | -0.2286% | -44.8% |  |
| 2022-11-02 | TUP@2004-01-02 | TUP | -0.00519 | -41.7% | 0.2164% | 42.4% |  |
| 2023-08-01 | ZI@2020-06-04 | ZI | -0.00739 | -27.0% | 0.1993% | 39.0% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00430 | -42.2% | 0.1813% | 35.5% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00283 | -60.4% | 0.1712% | 33.5% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00238 | 69.7% | 0.1657% | 32.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: -193% of the gross P&L (25% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -1.07% against -0.91%).
- Against the market: long side -1.21% a year (Sharpe -0.62), short side 0.23% (Sharpe 0.10; positive = its names lagged the market); long share 123%. Raw: long -0.26%, short -0.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -83% | 0.76% | 0.47 | 0.32 |
| mid | 170% | -1.55% | -0.99 | 0.33 |
| high | 13% | -0.12% | -0.06 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TMDX@2019-05-02 | TMDX | -0.311% | 34.1% | 501 |
| SI@2019-11-07 | SI | 0.264% | -28.9% | 314 |
| CDNA@2014-07-17 | CDNA | 0.239% | -26.2% | 501 |
| LESL@2020-10-29 | LESL | 0.219% | -24.0% | 461 |
| VCYT@2013-10-30 | VCYT | -0.208% | 22.7% | 501 |
| MOTV@2021-02-01 | FRGE | -0.205% | 22.4% | 64 |
| TEN@2004-01-02 |  | 0.187% | -20.5% | 231 |
| SQ@2015-11-19 | SQ | -0.185% | 20.2% | 501 |
| ELY@2004-01-02 | MODG | 0.184% | -20.1% | 501 |
| BBIO@2019-06-27 | BBIO | 0.174% | -19.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00685 | 51.2% | -0.3507% | 19.3% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00391 | 79.2% | -0.3095% | 17.0% |  |
| 2023-05-04 | FTN@2004-01-02 | FHN | -0.00821 | -33.2% | 0.2722% | -15.0% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00415 | -57.7% | 0.2395% | -13.2% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00441 | 52.2% | -0.2302% | 12.7% |  |
| 2022-11-04 | INCR@2014-11-07 | SYNH | -0.00475 | -46.2% | 0.2195% | -12.1% |  |
| 2022-11-02 | TUP@2004-01-02 | TUP | -0.00470 | -41.7% | 0.1959% | -10.8% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00435 | -42.2% | 0.1833% | -10.1% |  |
| 2023-11-14 | IMMY@2013-02-08 | HROW | -0.00507 | -36.0% | 0.1825% | -10.0% |  |
| 2023-11-10 | TMCI@2021-04-23 | TMCI | -0.00480 | -37.9% | 0.1821% | -10.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.94 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **1,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
