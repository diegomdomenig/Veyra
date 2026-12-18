# r2_nw8_soft_news_reversal__rank

As main with the rank transform (the z transform puts the book on the largest moves; soft moves of 2-3 sigma continue).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.04 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.01 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 444% / 28% / -129% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 5.6% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.07% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.11 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.18 | 0.09 |
| residual Sharpe after momentum and reversal | -0.04 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.10 |
| rank IC x 100 | -0.05 | 0.01 |
| IC t-stat | -1.13 | 0.14 |
| P&L t-stat, gross, unsmoothed | -0.61 | 0.34 |
| Sharpe, gross, best-net half-life | 0.06 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.06 | **-0.04** | -0.08 | 0.14 | 0.05 |
| unsmoothed (h0) | -0.18 | -0.33 | 0.03 | 0.44 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.09 | 0.01 | -0.04 | -0.01 | 0.07 | -0.11 | -0.17 | -0.03 | -0.16 | 0.03 | 0.09 | 0.06 | 0.07 | 0.01 | 0.07 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.25 | -0.18 | -11.64% | 9.77% | 77.5% |
| 2 | -1.33 | -0.58 | -8.63% | 4.67% | 37.0% |
| 5 | -0.87 | -0.26 | -4.01% | 2.58% | 20.5% |
| 10 | -0.61 | -0.10 | -2.21% | 1.58% | 12.5% |
| 20 | -0.36 | 0.06 | -1.07% | 1.00% | 7.9% |
| 40 | -0.29 | 0.06 | -0.79% | 0.70% | 5.6% |
| 60 | -0.31 | 0.02 | -0.80% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.10 | -0.03 | -0.02 | -0.02 | 0.10 | -0.00 | 0.02 | -0.01 | 0.06 | 0.09 | 0.01 | 0.00 | 0.05 | 0.00 | 0.04 | 0.00 | -0.08 | -0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.03 | -0.32 | -1.78 | -3.01 | -0.03 | -0.32 |
| 2013 | 0.16 | -0.01 | -0.56 | 1.60 | 0.05 | -0.01 | -0.56 |
| 2014 | -0.14 | 0.80 | 0.18 | -2.06 | -3.88 | 0.80 | 0.18 |
| 2015 | -0.18 | -1.07 | -1.51 | -0.94 | -2.24 | -1.07 | -1.51 |
| 2016 | 0.21 | -0.25 | -0.64 | 0.40 | -0.76 | -0.25 | -0.64 |
| 2017 | -0.29 | 0.65 | 0.29 | -0.44 | -2.09 | 0.65 | 0.29 |
| 2018 | -0.13 | 0.09 | -0.25 | -0.58 | -1.59 | 0.09 | -0.25 |
| 2019 | 0.01 | -1.12 | -1.43 | 1.61 | 0.74 | -1.12 | -1.43 |
| 2020 | 0.07 | 0.55 | 0.25 | 0.41 | -0.33 | 0.55 | 0.25 |
| 2021 | -0.05 | 0.68 | 0.33 | -0.86 | -1.64 | 0.68 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.06

- Top 1% of name-days: 444% of the gross P&L (28% of the absolute contributions); top 10 names: -129%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against 0.17%).
- Against the market: long side 0.27% a year (Sharpe 0.10), short side -0.07% (Sharpe -0.03; positive = its names lagged the market); long share 138%. Raw: long 8.12%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | -0.11% | -0.08 | 0.18 |
| mid | 196% | 0.32% | 0.21 | 0.28 |
| high | -28% | -0.05% | -0.02 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.274% | 165.6% | 966 |
| BODY@2010-10-15 | BODY | -0.217% | -131.5% | 398 |
| ZM@2019-04-18 | ZM | -0.145% | -87.9% | 439 |
| FSLR@2006-11-17 | FSLR | -0.138% | -83.4% | 2517 |
| AMC@2013-12-18 | AMC | 0.126% | 76.4% | 949 |
| APHA@2018-11-02 |  | -0.109% | -65.6% | 101 |
| ARQL@2004-01-02 |  | -0.107% | -64.4% | 159 |
| FB@2012-05-18 | FB | 0.104% | 63.1% | 2162 |
| AVII@2004-01-02 | SRPT | -0.104% | -62.9% | 2227 |
| RXDX@2014-03-14 |  | 0.102% | 61.4% | 70 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.04127 | -48.6% | -2.0036% | -121.3% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.07274 | -20.0% | -1.4548% | -88.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.02581 | -41.2% | 1.0633% | 64.4% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.02705 | 37.5% | 1.0138% | 61.4% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.02510 | 36.0% | -0.9043% | -54.7% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.01211 | 72.7% | 0.8799% | 53.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00694 | 103.9% | -0.7210% | -43.6% |  |
| 2021-06-14 | DPHC@2019-04-17 | RIDE | 0.03700 | -18.8% | -0.6971% | -42.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.03160 | -21.1% | 0.6652% | 40.3% |  |
| 2019-06-04 | ZYNE@2015-08-05 | ZYNE | -0.05210 | 12.7% | -0.6624% | -40.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 90% of the gross P&L (15% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -2.34% against -1.66%).
- Against the market: long side 0.29% a year (Sharpe 0.04), short side -1.95% (Sharpe -0.27; positive = its names lagged the market); long share -18%. Raw: long 6.78%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | -0.89% | -0.18 | 0.12 |
| mid | -41% | 0.68% | 0.13 | 0.21 |
| high | 87% | -1.45% | -0.22 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RARX@2016-10-26 | RARX | 0.651% | -39.2% | 5 |
| AIMT@2015-08-06 | AIMT | 0.554% | -33.3% | 39 |
| CYRX@2015-07-24 | CYRX | -0.509% | 30.6% | 19 |
| AMC@2013-12-18 | AMC | -0.500% | 30.1% | 78 |
| BA@2004-01-02 | BA | -0.471% | 28.4% | 516 |
| TTWO@2004-01-02 | TTWO | 0.441% | -26.5% | 181 |
| BLUE@2013-06-19 | BLUE | -0.431% | 25.9% | 96 |
| F@2004-01-02 | F | 0.408% | -24.5% | 599 |
| TGTX@2013-05-30 | TGTX | -0.405% | 24.4% | 45 |
| RIMM@2004-01-02 | BB | -0.403% | 24.2% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.06306 | 101.1% | 6.3758% | -38.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.06113 | 95.2% | -5.8207% | 35.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02785 | 171.6% | 4.7791% | -28.8% |  |
| 2018-09-25 | TGTX@2013-05-30 | TGTX | 0.09744 | -44.3% | -4.3191% | 26.0% |  |
| 2018-01-22 | VR@2007-07-25 | VR | 0.08778 | 44.0% | 3.8648% | -23.3% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.07481 | -48.6% | -3.6319% | 21.9% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | 0.11422 | -30.5% | -3.4781% | 21.0% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.05520 | 62.1% | -3.4279% | 20.7% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.12153 | 27.9% | -3.3960% | 20.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.03622 | 92.6% | 3.3540% | -20.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.06 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **65,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
