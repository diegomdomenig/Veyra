# r2_sh12_supplied_rally_reversal__1530_win_a

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30: among the top fifth of z1530 only, score -a of d (not weighted by the size of the rise; gated).

Family SH, catalogue idea SH12; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 10% / 2% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.93 |
| Sharpe, net, traded one session later | -0.99 |
| Sharpe, net of the cost model ($100M) | -2.66 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 9.2% |
| cost-model cost a year | 3.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.29% / 0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.68 |
| residual Sharpe after momentum and reversal | 0.59 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.63 |
| rank IC x 100 | 0.12 | 0.09 |
| IC t-stat | 1.20 | 0.89 |
| P&L t-stat, gross, unsmoothed | 0.95 | 1.04 |
| Sharpe, gross, best-net half-life | 0.03 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.01 | -0.91 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.59** | 0.00 | 0.11 | 0.04 |
| unsmoothed (h0) | 0.62 | 0.59 | 0.00 | 0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | -0.03 | 0.02 | -0.07 | -0.10 | -0.05 | -0.06 | -0.13 | 0.19 | -0.08 | 0.12 | -0.02 | 0.08 | -0.13 | 0.12 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.93 | 0.62 | -21.25% | 22.48% | 178.4% |
| 2 | -5.53 | -0.39 | -8.21% | 7.37% | 58.5% |
| 5 | -3.56 | -0.54 | -4.84% | 3.85% | 30.6% |
| 10 | -2.45 | -0.42 | -3.24% | 2.43% | 19.3% |
| 20 | -1.64 | -0.16 | -2.12% | 1.66% | 13.2% |
| 40 | -1.25 | -0.08 | -1.64% | 1.28% | 10.2% |
| 60 | -1.01 | 0.03 | -1.38% | 1.16% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.01 | -0.14 | -0.21 | -0.07 | 0.10 | 0.05 | 0.04 | 0.11 | -0.02 | 0.04 | 0.11 | 0.10 | -0.05 | 0.11 | -0.07 | 0.05 | 0.15 | -0.19 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.22 | 1.36 | -7.95 | 1.36 | -7.95 | 0.67 | -0.40 |
| 2023 | 0.02 | -0.16 | -9.97 | -0.16 | -9.97 | -0.63 | -1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 41% of the gross P&L (10% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.21% against 1.47%).
- Against the market: long side 0.98% a year (Sharpe 0.25), short side 0.50% (Sharpe 0.12; positive = its names lagged the market); long share 66%. Raw: long 1.91%, short -0.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.35% | 0.21 | 0.32 |
| mid | 11% | 0.17% | 0.10 | 0.33 |
| high | 65% | 0.95% | 0.70 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COIN@2021-04-14 | COIN | 0.252% | 17.1% | 98 |
| SDGR@2020-02-06 | SDGR | -0.249% | -16.9% | 111 |
| SI@2019-11-07 | SI | 0.237% | 16.1% | 73 |
| NOVA@2019-07-25 | NOVA | -0.208% | -14.1% | 135 |
| PTON@2019-09-26 | PTON | 0.205% | 13.9% | 106 |
| CYTK@2004-04-29 | CYTK | -0.201% | -13.6% | 110 |
| CVNA@2017-04-28 | CVNA | -0.193% | -13.1% | 98 |
| ARCT@2017-11-16 | ARCT | 0.192% | 13.0% | 97 |
| RUN@2015-08-05 | RUN | -0.186% | -12.7% | 112 |
| VKTX@2015-04-29 | VKTX | 0.174% | 11.8% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00498 | 65.7% | 0.3274% | 11.2% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00407 | 69.7% | 0.2836% | 9.7% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.00325 | 82.5% | -0.2679% | -9.1% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00352 | 75.9% | -0.2673% | -9.1% |  |
| 2023-01-05 | SI@2019-11-07 | SI | -0.00606 | -42.7% | 0.2588% | 8.8% |  |
| 2023-03-28 | VKTX@2015-04-29 | VKTX | 0.00354 | 69.3% | 0.2452% | 8.4% |  |
| 2022-11-08 | UIS@2004-01-02 | UIS | -0.00503 | -48.3% | 0.2433% | 8.3% |  |
| 2022-10-27 | AIMC@2006-12-15 | AIMC | 0.00480 | 48.4% | 0.2323% | 7.9% |  |
| 2022-07-21 | ONEM@2020-01-31 | ONEM | -0.00316 | 69.4% | -0.2196% | -7.5% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00245 | 87.5% | 0.2145% | 7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.26 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **2,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
