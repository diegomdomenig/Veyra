# r2_nw71_busy_day_distraction

Hard news on a busy day: z[k] (industry-adjusted move over sigma63) of a session k with a focused hard corporate article (HARDF), not earnings (ERNX), |z| >= 0.5, times B[k], the percentile of the number of universe names with a NARROW earnings article that session among the trailing 252 sessions; decayed over rows k+1 .. k+10 (variant a).

Family NW, catalogue idea NW71; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.52** |
| Sharpe, gross, unsmoothed | -0.88 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.64 / -0.87 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.25 / -0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 22% / 65% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.32 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.15 |
| Sharpe, net, traded one session later | 1.24 |
| Sharpe, net of the cost model ($100M) | 0.58 |
| annual return, net of 5 bps | 2.94% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 3.08% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.52 | 1.17 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.88 | -1.18 |
| residual Sharpe after momentum and reversal | 1.64 | 1.45 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 0.93 |
| rank IC x 100 | -0.00 | -0.10 |
| IC t-stat | -0.03 | -0.96 |
| P&L t-stat, gross, unsmoothed | -1.32 | -1.83 |
| Sharpe, gross, best-net half-life | 1.52 | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.15 | 0.87 |
| best-net half-life | 40 | 40 |
| style R² | 0.29 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.52 | **1.64** | 0.21 | -0.09 | 0.21 |
| unsmoothed (h0) | -0.88 | -0.87 | 0.06 | -0.37 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.34 | -0.33 | -0.08 | 0.01 | -0.06 | -0.30 | 0.41 | 0.15 | 0.06 | 0.28 | -0.03 | -0.01 | 0.22 | 0.01 | 0.01 | 0.29 | 1.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | -0.88 | -12.40% | 5.94% | 47.1% |
| 2 | -1.59 | -0.84 | -7.65% | 3.33% | 26.4% |
| 5 | -0.92 | -0.27 | -3.44% | 2.17% | 17.2% |
| 10 | -0.03 | 0.52 | -0.08% | 1.45% | 11.5% |
| 20 | 0.68 | 1.12 | 1.86% | 0.96% | 7.6% |
| 40 | 1.15 | 1.52 | 2.94% | 0.69% | 5.5% |
| 60 | 1.15 | 1.49 | 2.93% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.09 | -0.05 | -0.17 | -0.13 | -0.09 | -0.07 | -0.10 | -0.04 | 0.09 | 0.03 | 0.12 | 0.06 | 0.19 | 0.21 | 0.08 | 0.05 | 0.12 | 0.13 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.03 | 1.53 | 1.16 | -0.48 | -1.55 | 1.53 | 1.16 |
| 2023 | 0.02 | 1.51 | 1.14 | -1.18 | -1.93 | 1.51 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.52

- Top 1% of name-days: 72% of the gross P&L (22% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 3.04% against 3.89%).
- Against the market: long side 0.85% a year (Sharpe 0.47), short side 3.08% (Sharpe 1.37; positive = its names lagged the market); long share 22%. Raw: long 1.70%, short 2.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.26% | 0.90 | 0.28 |
| mid | 93% | 3.60% | 2.10 | 0.33 |
| high | -25% | -0.97% | -0.71 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.711% | 18.3% | 20 |
| TGTX@2013-05-30 | TGTX | 0.430% | 11.1% | 355 |
| SI@2019-11-07 | SI | 0.348% | 9.0% | 314 |
| PTIE@2004-01-02 | SAVA | -0.282% | -7.2% | 501 |
| TPIC@2016-07-22 | TPIC | 0.244% | 6.3% | 439 |
| APRN@2017-06-29 | APRN | 0.234% | 6.0% | 21 |
| ZGNX@2010-11-23 |  | 0.226% | 5.8% | 63 |
| RYTM@2017-10-05 | RYTM | 0.222% | 5.7% | 437 |
| TPTX@2019-04-17 |  | 0.209% | 5.4% | 168 |
| VRX@2004-01-02 | BHC | 0.203% | 5.2% | 478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00745 | 66.5% | 0.4954% | 6.4% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.01426 | 32.0% | -0.4557% | -5.9% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | 0.00687 | 65.7% | 0.4518% | 5.8% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | -0.01881 | -23.7% | 0.4462% | 5.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00359 | 118.4% | 0.4244% | 5.5% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00137 | 268.1% | 0.3661% | 4.7% |  |
| 2022-10-13 | APRN@2017-06-29 | APRN | -0.03551 | 9.8% | -0.3485% | -4.5% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | -0.01864 | -18.5% | 0.3455% | 4.5% |  |
| 2022-08-05 | SIGA@2004-01-02 | SIGA | -0.01703 | 19.7% | -0.3349% | -4.3% |  |
| 2022-10-18 | APRN@2017-06-29 | APRN | -0.03358 | 9.9% | -0.3327% | -4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.88

- Top 1% of name-days: 70% of the gross P&L (15% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -3.52% against -6.22%).
- Against the market: long side -3.34% a year (Sharpe -0.85), short side -3.03% (Sharpe -0.47; positive = its names lagged the market); long share 52%. Raw: long -2.38%, short -3.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -2.26% | -0.63 | 0.26 |
| mid | 34% | -2.10% | -0.38 | 0.32 |
| high | 30% | -1.86% | -0.59 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -3.004% | 48.3% | 50 |
| CHRS@2014-11-06 | CHRS | -1.283% | 20.6% | 96 |
| PTIE@2004-01-02 | SAVA | -0.880% | 14.2% | 78 |
| SWTX@2019-09-13 | SWTX | 0.565% | -9.1% | 80 |
| EBS@2006-11-15 | EBS | -0.558% | 9.0% | 67 |
| DWAC@2021-09-30 | DWAC | -0.558% | 9.0% | 155 |
| SILK@2019-04-04 | SILK | -0.552% | 8.9% | 31 |
| PSAC@2020-09-02 | FFIE | 0.532% | -8.6% | 11 |
| AMC@2013-12-18 | AMC | -0.522% | 8.4% | 79 |
| RIVN@2021-11-10 | RIVN | -0.516% | 8.3% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.03137 | 198.9% | -6.2401% | 50.5% |  |
| 2022-06-21 | ACAD@2004-05-27 | ACAD | 0.03161 | -33.3% | -1.0532% | 8.5% |  |
| 2023-03-20 | FRC@2010-12-09 | FRC | 0.01776 | -47.1% | -0.8365% | 6.8% |  |
| 2022-04-25 | AXSM@2015-11-19 | AXSM | 0.03676 | -22.0% | -0.8085% | 6.5% |  |
| 2023-05-22 | ICPT@2012-10-11 | ICPT | -0.02511 | -29.7% | 0.7463% | -6.0% |  |
| 2023-01-04 | CHRS@2014-11-06 | CHRS | -0.04625 | 16.0% | -0.7391% | 6.0% |  |
| 2022-05-27 | SWTX@2019-09-13 | SWTX | -0.01806 | -40.4% | 0.7304% | -5.9% |  |
| 2022-10-20 | NGM@2019-04-04 | NGM | -0.03212 | 21.7% | -0.6964% | 5.6% |  |
| 2022-11-15 | SI@2019-11-07 | SI | -0.03889 | -17.3% | 0.6717% | -5.4% |  |
| 2022-12-30 | TGTX@2013-05-30 | TGTX | 0.04882 | 13.8% | 0.6712% | -5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.02 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **6,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
