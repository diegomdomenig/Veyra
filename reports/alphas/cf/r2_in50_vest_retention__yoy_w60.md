# r2_in50_vest_retention__yoy_w60

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last H sessions minus the same measure 252 sessions earlier; W = 60, H = 63.

Family IN, catalogue idea IN50; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.62** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.92 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 11% / -37% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 40% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.37% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.27 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.05 | -0.12 |
| residual Sharpe after momentum and reversal | 0.92 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.27 |
| rank IC x 100 | -0.12 | -0.22 |
| IC t-stat | -0.67 | -0.99 |
| P&L t-stat, gross, unsmoothed | -0.08 | -0.19 |
| Sharpe, gross, best-net half-life | 0.62 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.05 |
| best-net half-life | 40 | 40 |
| style R² | 0.33 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.62 | **0.92** | -0.18 | -0.02 | 0.32 |
| unsmoothed (h0) | -0.05 | 0.07 | -0.18 | 0.01 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.10 | -0.16 | 0.06 | 0.01 | 0.09 | -0.54 | -0.02 | 0.09 | -0.10 | 0.02 | -0.01 | -0.01 | -0.04 | -0.03 | 0.33 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.05 | -1.46% | 1.12% | 8.9% |
| 2 | -0.58 | 0.05 | -1.03% | 0.86% | 6.8% |
| 5 | -0.55 | 0.03 | -0.96% | 0.77% | 6.1% |
| 10 | -0.27 | 0.27 | -0.48% | 0.70% | 5.5% |
| 20 | -0.08 | 0.43 | -0.13% | 0.61% | 4.8% |
| 40 | 0.15 | 0.62 | 0.23% | 0.50% | 4.0% |
| 60 | 0.13 | 0.60 | 0.19% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.08 | -0.08 | -0.06 | -0.03 | 0.03 | 0.04 | -0.02 | -0.01 | 0.07 | 0.11 | 0.07 | 0.04 | -0.01 | 0.05 | 0.04 | 0.00 | 0.06 | 0.10 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.05 | 0.11 | -0.37 | 0.92 | 0.18 | 0.11 | -0.37 |
| 2023 | -0.18 | 1.17 | 0.69 | -1.06 | -1.83 | 1.17 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.62

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.97% against 0.98%).
- Against the market: long side 0.62% a year (Sharpe 0.46), short side 0.37% (Sharpe 0.24; positive = its names lagged the market); long share 63%. Raw: long 1.53%, short -0.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.57% | 0.67 | 0.28 |
| mid | 6% | 0.06% | 0.06 | 0.31 |
| high | 36% | 0.35% | 0.37 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.328% | -33.5% | 501 |
| COIN@2021-04-14 | COIN | -0.235% | -24.0% | 358 |
| FB@2012-05-18 | META | -0.172% | -17.5% | 501 |
| ENTA@2013-03-21 | ENTA | 0.166% | 16.9% | 337 |
| RDFN@2017-07-28 | RDFN | -0.164% | -16.7% | 381 |
| APAT@2004-01-02 | CLFD | 0.149% | 15.1% | 248 |
| NSTG@2013-06-26 | NSTG | -0.132% | -13.4% | 207 |
| ALGN@2004-01-02 | ALGN | 0.120% | 12.2% | 495 |
| CARG@2017-10-12 | CARG | 0.119% | 12.1% | 501 |
| RVNC@2014-02-06 | RVNC | 0.118% | 12.1% | 493 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00208 | 75.9% | -0.1575% | -8.1% |  |
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00297 | 52.0% | -0.1543% | -7.9% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00215 | 60.7% | -0.1304% | -6.7% |  |
| 2023-12-01 | WOR@2004-01-02 | WOR | -0.00335 | -36.5% | 0.1220% | 6.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00167 | 68.4% | -0.1142% | -5.9% |  |
| 2023-03-21 | HAQ.U@2005-07-29 | ALT | -0.00196 | -54.7% | 0.1074% | 5.5% |  |
| 2023-02-02 | COIN@2021-04-14 | COIN | -0.00437 | 24.0% | -0.1047% | -5.4% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00112 | 92.9% | 0.1041% | 5.3% |  |
| 2022-03-28 | AMC@2013-12-18 | AMC | -0.00224 | 44.9% | -0.1004% | -5.1% |  |
| 2023-02-24 | UPLD@2014-11-06 | UPLD | -0.00301 | -31.0% | 0.0936% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: -846% of the gross P&L (11% of the absolute contributions); top 10 names: 1280%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against -0.09%).
- Against the market: long side -0.03% a year (Sharpe -0.02), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 49%. Raw: long 0.85%, short -0.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -0.03% | -0.03 | 0.24 |
| mid | 670% | -0.62% | -0.54 | 0.31 |
| high | -606% | 0.56% | 0.46 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBIO@2019-06-27 | BBIO | -0.477% | 517.3% | 497 |
| FB@2012-05-18 | META | -0.249% | 270.2% | 494 |
| COIN@2021-04-14 | COIN | -0.247% | 268.1% | 353 |
| AAOI@2013-09-26 | AAOI | -0.238% | 258.0% | 79 |
| APPY@2007-08-28 | RIOT | 0.219% | -238.3% | 340 |
| NVAX@2004-01-02 | NVAX | -0.202% | 218.7% | 301 |
| CARG@2017-10-12 | CARG | 0.185% | -200.6% | 497 |
| OMCL@2004-01-02 | OMCL | -0.171% | 185.9% | 387 |
| ZI@2020-06-04 | ZI | -0.154% | 166.9% | 450 |
| TWOU@2014-03-28 | TWOU | 0.154% | -166.8% | 350 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-06 | BBIO@2019-06-27 | BBIO | -0.00561 | 52.0% | -0.2914% | 159.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00157 | 124.8% | -0.1957% | 106.8% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | -0.00331 | -47.9% | 0.1586% | -86.6% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00256 | 60.7% | -0.1554% | 84.9% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00197 | 75.9% | -0.1493% | 81.5% |  |
| 2022-12-16 | GH@2018-10-04 | GH | -0.00544 | -27.1% | 0.1476% | -80.6% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | 0.00256 | -56.9% | -0.1457% | 79.6% |  |
| 2023-02-02 | COIN@2021-04-14 | COIN | -0.00606 | 24.0% | -0.1454% | 79.4% |  |
| 2023-11-02 | RELY@2021-09-23 | RELY | 0.00455 | -31.9% | -0.1450% | 79.2% |  |
| 2022-10-12 | OMI@2004-01-02 | OMI | -0.00412 | -35.0% | 0.1441% | -78.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.17 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **6,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
