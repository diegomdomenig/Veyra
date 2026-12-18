# r2_ea24_surp_carry_next_window__pre

EA24: the latest release's SZ (own scale) held from X - 10 to X - 2 only (X: the next fiscal quarter's release date a year earlier + 364 days), ended by any release: the run-up before the expected date, mostly without the reaction session; ranked.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 14% / -17% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0024 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.86 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.86 |
| residual Sharpe after momentum and reversal | 0.46 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.82 |
| rank IC x 100 | 0.09 | 0.17 |
| IC t-stat | 1.61 | 2.92 |
| P&L t-stat, gross, unsmoothed | 0.87 | 2.74 |
| Sharpe, gross, best-net half-life | 0.47 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.46** | 0.12 | -0.05 | 0.13 |
| unsmoothed (h0) | 0.26 | 0.24 | 0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | -0.13 | 0.07 | -0.01 | -0.07 | 0.30 | 0.12 | 0.11 | 0.10 | -0.17 | -0.15 | 0.01 | -0.08 | 0.10 | 0.16 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.26 | -3.96% | 4.99% | 39.6% |
| 2 | -0.48 | 0.06 | -2.57% | 2.69% | 21.3% |
| 5 | -0.69 | -0.08 | -1.82% | 1.40% | 11.1% |
| 10 | -0.47 | 0.16 | -0.79% | 0.86% | 6.8% |
| 20 | -0.23 | 0.31 | -0.35% | 0.61% | 4.8% |
| 40 | -0.02 | 0.43 | -0.03% | 0.46% | 3.6% |
| 60 | 0.07 | 0.47 | 0.11% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.12 | 0.09 | 0.02 | 0.04 | -0.01 | 0.03 | -0.01 | -0.00 | -0.00 | 0.08 | 0.09 | 0.11 | 0.09 | 0.12 | 0.14 | 0.20 | 0.17 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.04 | -1.09 | -1.30 | 0.51 | -0.22 | -1.09 | -1.30 |
| 2014 | 0.16 | 1.53 | 0.91 | 1.17 | -0.23 | 1.53 | 0.91 |
| 2015 | 0.14 | 1.59 | 1.10 | -0.18 | -1.43 | 1.59 | 1.10 |
| 2016 | 0.07 | -1.48 | -1.92 | -0.26 | -1.65 | -1.48 | -1.92 |
| 2017 | 0.29 | 0.97 | 0.50 | 0.48 | -1.08 | 0.97 | 0.50 |
| 2018 | -0.12 | 1.29 | 0.79 | 0.56 | -0.63 | 1.29 | 0.79 |
| 2019 | -0.25 | -0.72 | -1.25 | -0.59 | -1.84 | -0.72 | -1.25 |
| 2020 | 0.11 | 0.73 | 0.30 | 0.60 | -0.35 | 0.73 | 0.30 |
| 2021 | 0.30 | 2.38 | 2.00 | 0.36 | -0.68 | 2.38 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: -69% of the gross P&L (14% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.65% against 0.72%).
- Against the market: long side 0.82% a year (Sharpe 0.79), short side -0.11% (Sharpe -0.11; positive = its names lagged the market); long share 115%. Raw: long 6.71%, short -5.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.55% | 0.64 | 0.27 |
| mid | 48% | 0.34% | 0.37 | 0.28 |
| high | -24% | -0.18% | -0.20 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RHAT@2004-01-02 |  | -0.181% | -25.1% | 1481 |
| GPN@2004-01-02 | GPN | -0.095% | -13.1% | 2091 |
| TIBX@2004-01-02 |  | 0.078% | 10.9% | 329 |
| STMP@2004-01-02 |  | 0.064% | 8.9% | 2029 |
| CPE@2004-01-02 | CPE | 0.045% | 6.2% | 1405 |
| AGEN@2004-01-02 | AGEN | 0.042% | 5.8% | 74 |
| WAL@2005-06-30 | WAL | 0.040% | 5.6% | 2076 |
| PDC@2004-01-05 | PES | -0.040% | -5.6% | 181 |
| LPSN@2004-01-02 | LPSN | -0.040% | -5.5% | 2063 |
| CRC@2014-12-01 | CRC | -0.036% | -5.0% | 742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-24 | RHAT@2004-01-02 | RHT | 0.13903 | -11.7% | -1.6285% | -22.6% |  |
| 2013-09-18 | PKE@2004-01-02 | PKE | -0.13666 | 5.2% | -0.7128% | -9.9% |  |
| 2013-10-02 | GPN@2004-01-02 | GPN | -0.05894 | 11.4% | -0.6731% | -9.3% |  |
| 2013-10-01 | TIBX@2004-01-02 | TIBX | 0.09966 | 3.8% | 0.3778% | 5.2% |  |
| 2013-09-25 | CMTL@2004-01-02 | CMTL | 0.13843 | 2.4% | 0.3289% | 4.6% |  |
| 2013-09-26 | TIBX@2004-01-02 | TIBX | 0.12411 | 2.6% | 0.3192% | 4.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00164 | 193.5% | 0.3171% | 4.4% |  |
| 2013-09-19 | CAG@2004-01-02 | CAG | 0.06771 | -4.0% | -0.2681% | -3.7% |  |
| 2013-09-20 | PKE@2004-01-02 | PKE | -0.13836 | 1.9% | -0.2609% | -3.6% |  |
| 2013-09-18 | ADBE@2004-01-02 | ADBE | 0.02718 | 9.2% | 0.2507% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: 13% of the gross P&L (30% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.00% against 1.22%).
- Against the market: long side 0.68% a year (Sharpe 0.17), short side 0.58% (Sharpe 0.13; positive = its names lagged the market); long share 54%. Raw: long 5.22%, short -3.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.34% | 0.10 | 0.24 |
| mid | 108% | 1.32% | 0.39 | 0.23 |
| high | -36% | -0.44% | -0.16 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | 0.391% | 32.0% | 82 |
| CONN@2004-01-02 | CONN | -0.365% | -29.9% | 202 |
| SCS@2004-01-02 | SCS | -0.361% | -29.5% | 163 |
| MLHR@2004-01-02 | MLKN | 0.355% | 29.0% | 149 |
| HOME@2016-08-04 | HOME | -0.340% | -27.8% | 78 |
| ZQK@2004-01-02 | ZQK | 0.336% | 27.5% | 15 |
| REVG@2017-01-27 | REVG | 0.329% | 26.9% | 52 |
| CMN@2004-01-02 | CMD | 0.316% | 25.8% | 192 |
| SAIC@2013-09-30 | SAIC | -0.307% | -25.1% | 215 |
| HIBB@2004-01-02 | HIBB | -0.301% | -24.6% | 269 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.07295 | -41.1% | 2.9988% | 24.6% |  |
| 2018-05-31 | CMN@2004-01-02 | CMD | -0.15232 | -15.9% | 2.4283% | 19.9% |  |
| 2020-03-24 | SAIC@2013-09-30 | SAIC | -0.12428 | 18.7% | -2.3290% | -19.1% |  |
| 2015-09-29 | CMTL@2004-01-02 | CMTL | 0.11306 | -18.8% | -2.1215% | -17.4% |  |
| 2015-09-30 | CUDA@2013-11-06 | CUDA | -0.05618 | -33.8% | 1.9012% | 15.6% |  |
| 2020-03-18 | HIBB@2004-01-02 | HIBB | 0.06123 | -29.7% | -1.8169% | -14.9% |  |
| 2020-09-23 | SFIX@2017-11-17 | SFIX | -0.10815 | -15.5% | 1.6784% | 13.7% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | -0.04416 | 37.8% | -1.6710% | -13.7% |  |
| 2021-03-04 | GPAC@2015-10-29 | PRPL | -0.04935 | -32.6% | 1.6081% | 13.2% |  |
| 2020-03-25 | SAIC@2013-09-30 | SAIC | -0.16408 | 9.2% | -1.5091% | -12.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **61,630**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
