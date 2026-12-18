# r2_nw4_overnight_news_gap_drift__neg_small_h21

As __neg_h21 in the small half (market-cap rank > 1,000).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.41** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.34 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.35 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -181% / 30% / -65% |
| rank IC (1 session ahead), mean | -0.0100 |
| IC information ratio, annualised | -1.35 |
| IC t-stat (Newey-West, 10 lags) | -2.83 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0067 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / 1.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.45 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.04 | 0.01 |
| residual Sharpe after momentum and reversal | 0.34 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.45 |
| rank IC x 100 | -1.00 | -0.40 |
| IC t-stat | -2.83 | -1.65 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.02 |
| Sharpe, gross, best-net half-life | 0.41 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.06 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.41 | **0.34** | -0.00 | 0.06 | 0.01 |
| unsmoothed (h0) | -0.04 | -0.02 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | 0.00 | 0.03 | -0.08 | -0.05 | 0.02 | -0.11 | -0.02 | 0.01 | 0.03 | 0.07 | 0.14 | 0.12 | -0.03 | 0.06 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.04 | -1.64% | 1.44% | 11.4% |
| 2 | -0.19 | 0.20 | -0.49% | 0.87% | 6.9% |
| 5 | -0.09 | 0.25 | -0.25% | 0.76% | 6.0% |
| 10 | -0.19 | 0.13 | -0.50% | 0.66% | 5.3% |
| 20 | 0.13 | 0.41 | 0.33% | 0.52% | 4.2% |
| 40 | 0.01 | 0.28 | 0.02% | 0.40% | 3.2% |
| 60 | -0.04 | 0.23 | -0.10% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.00 | -1.16 | -1.07 | -0.97 | -0.95 | -0.89 | -0.91 | -0.66 | -0.74 | -0.86 | -0.68 | -0.69 | -0.94 | -0.86 | -0.81 | -0.83 | -0.84 | -0.70 | -0.66 | -0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.24 | -0.67 | -0.99 | -0.47 | -1.26 | -0.67 | -0.99 |
| 2013 | -0.96 | 1.18 | 0.84 | -0.30 | -1.05 | 1.18 | 0.84 |
| 2014 | -1.00 | -0.90 | -1.24 | -0.37 | -0.99 | -0.90 | -1.24 |
| 2015 | -0.16 | -0.46 | -0.75 | 0.07 | -0.66 | -0.46 | -0.75 |
| 2016 | -0.20 | 0.75 | 0.43 | -0.45 | -1.09 | 0.75 | 0.43 |
| 2017 | -1.34 | 1.21 | 0.88 | 0.11 | -1.02 | 1.21 | 0.88 |
| 2018 | -1.24 | 0.59 | 0.34 | 1.18 | 0.59 | 0.59 | 0.34 |
| 2019 | -0.25 | 1.48 | 1.19 | 0.22 | -0.20 | 1.48 | 1.19 |
| 2020 | -0.27 | -0.13 | -0.34 | 0.58 | 0.26 | -0.13 | -0.34 |
| 2021 | -3.10 | 1.23 | 0.97 | -0.76 | -1.34 | 1.23 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.41

- Top 1% of name-days: -181% of the gross P&L (30% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.85% against 1.07%).
- Against the market: long side -0.24% a year (Sharpe -0.11), short side 1.32% (Sharpe 0.39; positive = its names lagged the market); long share -22%. Raw: long 6.70%, short -5.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 1.12% | 0.61 | 0.39 |
| mid | -27% | -0.29% | -0.15 | 0.31 |
| high | 22% | 0.24% | 0.21 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.196% | -18.3% | 1482 |
| PBYI@2012-10-19 | PBYI | -0.173% | -16.1% | 1596 |
| BOOT@2014-10-30 | BOOT | 0.135% | 12.6% | 1132 |
| MARA@2014-07-28 | MARA | -0.105% | -9.8% | 211 |
| EPZM@2013-05-31 | EPZM | 0.097% | 9.1% | 1440 |
| CDLX@2018-02-09 | CDLX | -0.096% | -9.0% | 427 |
| RLYP@2013-11-15 |  | -0.094% | -8.8% | 393 |
| PCRX@2011-02-03 | PCRX | -0.091% | -8.5% | 1967 |
| RARE@2014-01-31 | RARE | -0.087% | -8.1% | 1408 |
| PCR@2004-01-02 | TPC | -0.085% | -7.9% | 2154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00402 | 295.4% | -1.1862% | -11.1% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.01381 | -75.5% | 1.0425% | 9.8% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01470 | -53.5% | 0.7867% | 7.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00785 | 88.3% | -0.6930% | -6.5% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00994 | 65.2% | -0.6479% | -6.1% |  |
| 2019-11-13 | CDLX@2018-02-09 | CDLX | -0.01448 | 42.9% | -0.6210% | -5.8% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.01075 | 56.9% | -0.6118% | -5.7% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00990 | 60.8% | -0.6022% | -5.6% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | -0.00829 | -64.0% | 0.5307% | 5.0% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01189 | 42.4% | -0.5041% | -4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 2913% of the gross P&L (42% of the absolute contributions); top 10 names: 679%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.19% against -0.09%).
- Against the market: long side -0.65% a year (Sharpe -0.36), short side 0.56% (Sharpe 0.19; positive = its names lagged the market); long share 791%. Raw: long 3.80%, short -3.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -76% | 0.07% | 0.04 | 0.20 |
| mid | 46% | -0.04% | -0.02 | 0.16 |
| high | 130% | -0.11% | -0.10 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATRA@2014-10-16 | ATRA | -0.144% | 164.9% | 669 |
| BWS@2004-01-02 | CAL | 0.133% | -152.7% | 1108 |
| AL@2011-04-19 | AL | -0.127% | 145.9% | 1072 |
| GBT@2015-08-12 | GBT | -0.105% | 120.7% | 541 |
| RLYP@2013-11-15 |  | -0.100% | 115.0% | 166 |
| OCN@2004-01-02 | OCN | 0.092% | -105.7% | 543 |
| MARA@2014-07-28 | MARA | -0.087% | 99.4% | 107 |
| PHH@2005-02-01 | PHH | -0.086% | 99.0% | 793 |
| PTCT@2013-06-20 | PTCT | -0.084% | 96.9% | 796 |
| ENDP@2004-01-02 | ENDP | -0.083% | 95.5% | 899 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.01211 | 88.3% | -1.0697% | 123.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.01257 | 65.2% | -0.8195% | 94.2% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.01276 | 60.8% | -0.7763% | 89.2% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01375 | -53.5% | 0.7360% | -84.6% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | -0.01493 | 45.4% | -0.6776% | 77.9% |  |
| 2020-02-28 | MPET@2004-01-02 | TELL | -0.01235 | -51.0% | 0.6302% | -72.5% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.01031 | 56.9% | -0.5867% | 67.5% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | -0.01277 | -45.4% | 0.5798% | -66.7% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.01222 | 45.4% | -0.5544% | 63.7% |  |
| 2020-03-19 | AL@2011-04-19 | AL | -0.01409 | 38.0% | -0.5355% | 61.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.97 | -0.82 | -0.77 |

## Trials

Trials in this window, every evaluation counted: **43,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
