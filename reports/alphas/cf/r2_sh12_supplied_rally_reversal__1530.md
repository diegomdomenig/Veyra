# r2_sh12_supplied_rally_reversal__1530

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30 form: up = max(industry-relative return from the close of t-1 to 15:30 of t / sigma (through t-1), 0); A = a of d = t-1 (the latest FINRA file).

Family SH, catalogue idea SH12; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 19% / -43% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.16 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.91 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 10.3% |
| cost-model cost a year | 3.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.55 |
| residual Sharpe after momentum and reversal | 0.74 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.35 |
| rank IC x 100 | 0.11 | 0.09 |
| IC t-stat | 0.66 | 0.62 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.88 |
| Sharpe, gross, best-net half-life | 0.58 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.74** | 0.01 | 0.08 | 0.04 |
| unsmoothed (h0) | 0.77 | 0.74 | 0.01 | 0.08 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | -0.10 | 0.02 | -0.08 | -0.07 | -0.07 | -0.07 | -0.15 | 0.20 | -0.06 | 0.12 | -0.04 | 0.09 | -0.15 | 0.15 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.16 | 0.77 | -18.17% | 19.29% | 153.1% |
| 2 | -4.98 | -0.04 | -7.31% | 7.00% | 55.6% |
| 5 | -3.11 | -0.27 | -4.44% | 3.80% | 30.2% |
| 10 | -2.05 | -0.11 | -2.88% | 2.48% | 19.7% |
| 20 | -1.16 | 0.29 | -1.62% | 1.77% | 14.1% |
| 40 | -0.74 | 0.40 | -1.09% | 1.42% | 11.2% |
| 60 | -0.40 | 0.58 | -0.63% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.01 | -0.16 | -0.16 | -0.08 | -0.08 | -0.19 | -0.13 | -0.10 | 0.00 | -0.00 | -0.15 | 0.13 | 0.01 | 0.00 | 0.25 | -0.04 | -0.07 | 0.03 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.03 | 1.01 | -10.03 | 1.01 | -10.03 | 1.38 | 0.33 |
| 2023 | 0.24 | 0.54 | -10.27 | 0.54 | -10.27 | -0.16 | -1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 45% of the gross P&L (19% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.91% against 1.38%).
- Against the market: long side 1.46% a year (Sharpe 0.54), short side -0.08% (Sharpe -0.03; positive = its names lagged the market); long share 106%. Raw: long 2.39%, short -1.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.52% | 0.42 | 0.33 |
| mid | -11% | -0.15% | -0.14 | 0.34 |
| high | 73% | 1.01% | 0.98 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SDGR@2020-02-06 | SDGR | -0.157% | -11.4% | 501 |
| BBBY@2004-01-02 | BBBY | -0.150% | -10.9% | 190 |
| NOVA@2019-07-25 | NOVA | -0.150% | -10.9% | 501 |
| NTLA@2016-05-06 | NTLA | -0.126% | -9.2% | 501 |
| ARCT@2017-11-16 | ARCT | 0.125% | 9.1% | 501 |
| CYTK@2004-04-29 | CYTK | -0.125% | -9.0% | 499 |
| TWST@2018-10-31 | TWST | -0.124% | -9.0% | 501 |
| COIN@2021-04-14 | COIN | 0.120% | 8.7% | 438 |
| PRTA@2012-12-21 | PRTA | 0.116% | 8.4% | 501 |
| GSAH@2018-07-30 | VRT | -0.115% | -8.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00278 | 87.5% | 0.2435% | 8.9% |  |
| 2022-10-27 | AIMC@2006-12-15 | AIMC | 0.00356 | 48.4% | 0.1722% | 6.3% |  |
| 2022-11-08 | UIS@2004-01-02 | UIS | -0.00326 | -48.3% | 0.1577% | 5.8% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00230 | 67.7% | 0.1555% | 5.7% |  |
| 2023-01-09 | DCT@2020-08-14 | DCT | -0.00329 | 46.5% | -0.1531% | -5.6% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | 0.00290 | 50.6% | 0.1470% | 5.4% |  |
| 2023-07-27 | TPIC@2016-07-22 | TPIC | -0.00373 | -38.1% | 0.1421% | 5.2% |  |
| 2023-01-05 | SI@2019-11-07 | SI | -0.00326 | -42.7% | 0.1393% | 5.1% |  |
| 2022-04-08 | BCRX@2004-01-02 | BCRX | -0.00356 | -37.8% | 0.1348% | 4.9% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00169 | 75.9% | -0.1279% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.25 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **2,486**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
