# r2_nw39_channel_reaction_drift__g_short

Single group SHORT (short sellers, short ideas): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.74 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.73 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 20% / 37% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.29 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 3.23% |
| daily turnover | 1.9% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 2.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 11% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.26.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.13 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.13 | 0.08 |
| residual Sharpe after momentum and reversal | 0.74 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.09 |
| rank IC x 100 | -0.05 | -0.14 |
| IC t-stat | -0.29 | -1.24 |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.26 |
| Sharpe, gross, best-net half-life | 0.75 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.09 |
| best-net half-life | 20 | 40 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.75 | **0.74** | 0.07 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.13 | 0.15 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.04 | 0.01 | 0.03 | -0.05 | 0.06 | 0.02 | 0.02 | 0.04 | -0.00 | -0.01 | 0.02 | -0.04 | 0.07 | 0.02 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.13 | 0.10% | 0.18% | 1.4% |
| 2 | 0.31 | 0.36 | 2.54% | 0.36% | 2.8% |
| 5 | 0.52 | 0.57 | 3.04% | 0.26% | 2.1% |
| 10 | 0.63 | 0.69 | 3.03% | 0.26% | 2.0% |
| 20 | 0.69 | 0.75 | 3.23% | 0.24% | 1.9% |
| 40 | 0.07 | 0.13 | 0.34% | 0.24% | 1.9% |
| 60 | 0.54 | 0.61 | 2.43% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.25 | 0.06 | 0.26 | 0.25 | 0.07 | 0.18 | 0.21 | -0.12 | 0.02 | 0.16 | 0.27 | 0.12 | 0.10 | -0.13 | 0.37 | 0.24 | 0.11 | -0.14 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | -0.37 | -0.41 | n/a | n/a | -0.37 | -0.41 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | 0.69 | 1.40 | 1.37 | n/a | n/a | 1.40 | 1.37 |
| 2016 | -0.06 | 1.15 | 1.02 | -1.00 | -1.39 | 1.15 | 1.02 |
| 2017 | -1.03 | 1.78 | 1.67 | n/a | n/a | 1.78 | 1.67 |
| 2018 | 1.11 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2021 | 0.04 | 1.35 | 1.25 | 0.43 | 0.17 | 1.35 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.75

- Top 1% of name-days: 76% of the gross P&L (20% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 3.37% against 3.53%).
- Against the market: long side 1.31% a year (Sharpe 0.32), short side 2.21% (Sharpe 0.51; positive = its names lagged the market); long share 37%. Raw: long 3.27%, short 0.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.36% | 0.80 | 0.01 |
| mid | 5% | 0.19% | 0.08 | 0.04 |
| high | 56% | 1.98% | 0.47 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.793% | 22.5% | 476 |
| MOXC@2016-11-15 | MOXC | 0.639% | 18.1% | 85 |
| CWEI@2004-01-02 | CWEI | 0.632% | 17.9% | 269 |
| STS@2004-01-02 | STS | 0.404% | 11.5% | 48 |
| CLVS@2011-11-16 | CLVS | -0.358% | -10.2% | 57 |
| MW@2004-01-02 | TLRD | -0.292% | -8.3% | 166 |
| DFNS@2020-03-23 | IRNT | -0.285% | -8.1% | 42 |
| MWK@2019-06-12 | ATER | 0.282% | 8.0% | 54 |
| KMT@2004-01-02 | KMT | -0.263% | -7.5% | 20 |
| HLF@2004-12-16 | HLF | -0.256% | -7.2% | 86 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | SYNA@2004-01-02 | SYNA | 0.30513 | 10.7% | 3.2618% | 9.3% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.07773 | -35.6% | 2.7702% | 7.9% |  |
| 2016-02-02 | TWTR@2013-11-07 | TWTR | -0.26738 | -10.2% | 2.7320% | 7.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.03459 | 73.9% | 2.5547% | 7.3% |  |
| 2016-06-09 | MW@2004-01-02 | TLRD | -0.11938 | -20.5% | 2.4522% | 7.0% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | -0.09187 | -24.7% | 2.2714% | 6.4% |  |
| 2021-06-23 | WKHS@2016-01-07 | WKHS | 0.20636 | 9.4% | 1.9444% | 5.5% |  |
| 2016-02-01 | TWTR@2013-11-07 | TWTR | -0.28689 | 6.6% | -1.8955% | -5.4% |  |
| 2016-02-12 | TWTR@2013-11-07 | TWTR | -0.16877 | 11.0% | -1.8516% | -5.3% |  |
| 2016-02-05 | TWTR@2013-11-07 | TWTR | -0.25741 | -7.0% | 1.8115% | 5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 264% of the gross P&L (10% of the absolute contributions); top 10 names: -118%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.26% against 0.29%).
- Against the market: long side -0.49% a year (Sharpe -0.23), short side 0.79% (Sharpe 0.36; positive = its names lagged the market); long share -169%. Raw: long -0.34%, short 0.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.16% | 0.56 | 0.00 |
| mid | 148% | 0.43% | 0.41 | 0.00 |
| high | -102% | -0.30% | -0.14 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FVAC@2020-06-22 | MP | -0.290% | -99.5% | 8 |
| MWK@2019-06-12 | ATER | 0.248% | 84.8% | 7 |
| CLSK@2020-01-24 | CLSK | 0.222% | 75.9% | 3 |
| MOXC@2016-11-15 | MOXC | 0.219% | 74.9% | 5 |
| PTIE@2004-01-02 | SAVA | -0.214% | -73.3% | 10 |
| RIMM@2004-01-02 | BB | -0.195% | -66.9% | 20 |
| ZM@2019-04-18 | ZM | -0.177% | -60.5% | 10 |
| CLF@2004-01-02 | CLF | -0.175% | -59.8% | 8 |
| NVAX@2004-01-02 | NVAX | 0.162% | 55.6% | 24 |
| BLNK@2018-02-14 | BLNK | -0.145% | -49.5% | 3 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-23 | CLSK@2020-01-24 | CLSK | 0.11312 | 17.0% | 1.9186% | 65.8% |  |
| 2021-08-09 | NVAX@2004-01-02 | NVAX | 0.15580 | 12.2% | 1.9068% | 65.4% |  |
| 2021-08-09 | MRNA@2018-12-07 | MRNA | -0.10915 | 17.1% | -1.8666% | -64.0% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.04931 | -35.6% | 1.7573% | 60.2% |  |
| 2021-06-28 | TTD@2016-09-21 | TTD | 0.27050 | 5.1% | 1.3771% | 47.2% |  |
| 2021-11-08 | VTIQ@2018-06-11 | NKLA | 0.12818 | 10.5% | 1.3462% | 46.1% |  |
| 2021-11-18 | BLNK@2018-02-14 | BLNK | 0.15364 | -8.6% | -1.3189% | -45.2% |  |
| 2021-08-11 | MRNA@2018-12-07 | MRNA | -0.08355 | -15.6% | 1.3066% | 44.8% |  |
| 2021-08-04 | AMD@2004-01-02 | AMD | 0.22912 | 5.5% | 1.2641% | 43.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.23 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **76,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
