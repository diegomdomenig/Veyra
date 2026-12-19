# r2_nw73_stale_news_fade__struct_spread

Post-hoc: structural contrast: -z[k] where at least half the day's articles are structurally stale, +z[k] where none is.

Family NW, catalogue idea NW73; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.76 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.03 / -0.74 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.08 / -0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 213% / 16% / 1431% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.63 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 9.6% |
| cost-model cost a year | 2.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.04% / 1.09% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.20 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | -0.76 | -1.27 |
| residual Sharpe after momentum and reversal | -0.03 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.27 |
| rank IC x 100 | 0.07 | 0.00 |
| IC t-stat | 0.68 | 0.00 |
| P&L t-stat, gross, unsmoothed | -1.06 | -1.81 |
| Sharpe, gross, best-net half-life | 0.02 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 | -0.48 |
| best-net half-life | 20 | 20 |
| style R² | 0.29 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.02 | **-0.03** | 0.15 | -0.12 | 0.24 |
| unsmoothed (h0) | -0.76 | -0.74 | 0.01 | -0.27 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.38 | -0.34 | -0.00 | -0.11 | 0.02 | -0.29 | 0.40 | 0.20 | -0.09 | 0.28 | -0.04 | 0.01 | 0.03 | 0.04 | -0.01 | 0.29 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.06 | -0.76 | -12.82% | 9.38% | 74.5% |
| 2 | -2.16 | -0.49 | -6.25% | 4.58% | 36.3% |
| 5 | -1.63 | -0.29 | -3.68% | 2.77% | 22.0% |
| 10 | -1.08 | -0.04 | -2.14% | 1.81% | 14.4% |
| 20 | -0.74 | 0.02 | -1.42% | 1.21% | 9.6% |
| 40 | -0.83 | -0.24 | -1.59% | 0.88% | 7.0% |
| 60 | -0.80 | -0.30 | -1.63% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.03 | 0.14 | 0.12 | -0.08 | -0.04 | -0.07 | -0.00 | 0.05 | 0.05 | 0.00 | 0.01 | 0.01 | 0.08 | 0.01 | 0.07 | -0.13 | -0.11 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.13 | 0.97 | 0.25 | 0.16 | -2.40 | 0.97 | 0.25 |
| 2023 | 0.01 | -1.05 | -1.86 | -1.53 | -3.64 | -1.05 | -1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.02

- Top 1% of name-days: 213% of the gross P&L (16% of the absolute contributions); top 10 names: 1431%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.15% against 0.03%).
- Against the market: long side -1.04% a year (Sharpe -0.80), short side 1.09% (Sharpe 0.63; positive = its names lagged the market); long share -2124%. Raw: long -0.14%, short 0.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -654% | -0.22% | -0.21 | 0.24 |
| mid | -1422% | -0.47% | -0.47 | 0.32 |
| high | 2176% | 0.72% | 0.64 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.282% | 848.9% | 20 |
| AMC@2013-12-18 | AMC | 0.227% | 684.0% | 417 |
| PRVB@2018-07-24 |  | -0.204% | -614.3% | 70 |
| EBS@2006-11-15 | EBS | -0.190% | -571.2% | 419 |
| MARA@2014-07-28 | MARA | 0.183% | 551.0% | 481 |
| APRN@2017-06-29 | APRN | 0.174% | 523.0% | 20 |
| TPTX@2019-04-17 |  | 0.172% | 517.3% | 168 |
| RETA@2016-05-26 |  | -0.168% | -505.4% | 439 |
| CVNA@2017-04-28 | CVNA | -0.157% | -472.0% | 481 |
| TPIC@2016-07-22 | TPIC | 0.156% | 470.1% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00184 | 259.7% | -0.4786% | -725.0% |  |
| 2023-09-06 | AMC@2013-12-18 | AMC | -0.01105 | -36.8% | 0.4065% | 615.8% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00258 | 118.4% | 0.3059% | 463.4% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00150 | 198.9% | -0.2981% | -451.5% |  |
| 2023-09-06 | PSAC@2020-09-02 | FFIE | -0.01064 | -18.5% | 0.1971% | 298.5% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.00392 | 50.3% | -0.1970% | -298.4% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | -0.00325 | -56.7% | 0.1844% | 279.4% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | -0.00743 | -23.7% | 0.1763% | 267.1% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00195 | -83.1% | 0.1625% | 246.1% | yes |
| 2023-09-05 | PSAC@2020-09-02 | FFIE | -0.01139 | -13.8% | 0.1576% | 238.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.76

- Top 1% of name-days: 106% of the gross P&L (14% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -1.74% against -3.19%).
- Against the market: long side -0.57% a year (Sharpe -0.19), short side -2.62% (Sharpe -0.69; positive = its names lagged the market); long share 18%. Raw: long 0.36%, short -3.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | -2.57% | -1.20 | 0.19 |
| mid | 50% | -1.60% | -0.52 | 0.29 |
| high | -31% | 0.98% | 0.39 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -1.677% | 52.5% | 41 |
| NVAX@2004-01-02 | NVAX | 0.685% | -21.4% | 181 |
| AMC@2013-12-18 | AMC | 0.501% | -15.7% | 203 |
| FRC@2010-12-09 | FRC | -0.460% | 14.4% | 70 |
| UPST@2020-12-16 | UPST | -0.437% | 13.7% | 103 |
| CHRS@2014-11-06 | CHRS | 0.426% | -13.3% | 85 |
| HE@2004-01-02 | HE | 0.405% | -12.7% | 60 |
| BTAI@2018-03-08 | BTAI | -0.376% | 11.8% | 62 |
| RLAY@2020-07-16 | RLAY | 0.370% | -11.6% | 38 |
| SQ@2015-11-19 | SQ | 0.358% | -11.2% | 180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.01661 | 198.9% | -3.3036% | 52.0% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.01212 | 81.7% | 0.9899% | -15.6% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | 0.01289 | -55.0% | -0.7092% | 11.2% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.01251 | -50.6% | -0.6335% | 10.0% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00940 | 53.7% | 0.5052% | -8.0% |  |
| 2023-07-05 | BTAI@2018-03-08 | BTAI | -0.01081 | 42.3% | -0.4570% | 7.2% |  |
| 2023-01-04 | CHRS@2014-11-06 | CHRS | 0.02800 | 16.0% | 0.4475% | -7.0% |  |
| 2023-09-06 | AMC@2013-12-18 | AMC | -0.01209 | -36.8% | 0.4449% | -7.0% |  |
| 2023-08-14 | HE@2004-01-02 | HE | -0.01267 | -33.8% | 0.4278% | -6.7% |  |
| 2022-06-21 | ACAD@2004-05-27 | ACAD | 0.01206 | -33.3% | -0.4018% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.08 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **6,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
