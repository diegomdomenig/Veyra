# r2_xs11_uncovered_filing__nolist

As main with U = no article of any kind (LIST articles count as coverage).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.65 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.51 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 34% / 40% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.50 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.29 | 0.22 |
| residual Sharpe after momentum and reversal | 0.65 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.52 |
| rank IC x 100 | 0.01 | -0.01 |
| IC t-stat | 0.23 | -0.25 |
| P&L t-stat, gross, unsmoothed | 0.89 | 0.67 |
| Sharpe, gross, best-net half-life | 0.27 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.49 | **0.65** | -0.00 | -0.13 | 0.04 |
| unsmoothed (h0) | 0.29 | 0.50 | -0.03 | -0.21 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.13 | -0.05 | 0.05 | 0.01 | -0.11 | 0.21 | 0.07 | 0.02 | 0.15 | -0.10 | -0.07 | -0.07 | -0.09 | 0.06 | 0.10 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.29 | -3.41% | 4.17% | 33.1% |
| 2 | -0.46 | 0.49 | -1.36% | 2.56% | 20.3% |
| 5 | -0.32 | 0.49 | -0.81% | 1.79% | 14.2% |
| 10 | -0.27 | 0.44 | -0.57% | 1.25% | 9.9% |
| 20 | -0.26 | 0.34 | -0.47% | 0.84% | 6.7% |
| 40 | -0.25 | 0.28 | -0.40% | 0.59% | 4.7% |
| 60 | -0.23 | 0.27 | -0.34% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.02 | 0.05 | 0.01 | 0.08 | 0.08 | 0.11 | 0.09 | 0.06 | 0.07 | 0.03 | 0.04 | 0.03 | 0.03 | 0.04 | 0.03 | 0.05 | 0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.25 | -1.21 | -0.11 | -1.58 | -0.23 | -0.81 |
| 2013 | 0.01 | 1.34 | 0.25 | -0.16 | -1.93 | 0.69 | 0.01 |
| 2014 | -0.12 | -0.05 | -1.02 | -0.33 | -1.74 | -0.70 | -1.25 |
| 2015 | -0.07 | 1.37 | 0.57 | 0.58 | -0.81 | 1.22 | 0.71 |
| 2016 | 0.19 | 1.34 | 0.50 | 2.53 | 1.14 | 0.48 | -0.01 |
| 2017 | 0.06 | -1.05 | -1.90 | -1.13 | -2.16 | 0.15 | -0.43 |
| 2018 | 0.10 | 0.53 | -0.47 | 0.66 | -0.75 | 0.55 | 0.02 |
| 2019 | 0.08 | 0.68 | -0.17 | 0.08 | -1.27 | -1.00 | -1.52 |
| 2020 | 0.15 | 0.79 | 0.25 | 0.85 | -0.11 | 0.81 | 0.43 |
| 2021 | -0.08 | 0.12 | -0.61 | 0.12 | -1.12 | 0.37 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.49

- Top 1% of name-days: 69% of the gross P&L (34% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.24% against 1.22%).
- Against the market: long side -0.19% a year (Sharpe -0.10), short side 1.41% (Sharpe 0.72; positive = its names lagged the market); long share -16%. Raw: long 7.64%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.87% | 0.51 | 0.36 |
| mid | 3% | 0.04% | 0.02 | 0.36 |
| high | 26% | 0.32% | 0.26 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANAC@2010-11-24 |  | 0.113% | 9.2% | 568 |
| GDOT@2010-07-22 | GDOT | -0.096% | -7.8% | 2517 |
| BXC@2004-12-14 | BXC | 0.090% | 7.3% | 106 |
| RNT@2004-01-02 | PRG | 0.083% | 6.8% | 2517 |
| AERI@2013-10-25 | AERI | -0.081% | -6.6% | 1723 |
| WAB@2004-01-02 | WAB | 0.078% | 6.4% | 2517 |
| CDIS@2004-01-02 | HLX | 0.076% | 6.2% | 1841 |
| OLN@2004-01-02 | OLN | 0.076% | 6.2% | 2517 |
| TTPH@2013-03-20 | TTPH | 0.073% | 6.0% | 217 |
| AEGR@2010-10-22 | AEGR | 0.072% | 5.9% | 806 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00477 | 172.2% | -0.8220% | -6.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.01076 | -69.4% | 0.7462% | 6.1% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.01333 | 50.6% | -0.6744% | -5.5% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.01031 | 59.0% | 0.6084% | 5.0% |  |
| 2015-01-13 | ASPS@2009-08-10 | ASPS | -0.01473 | -38.8% | 0.5713% | 4.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01061 | -48.4% | -0.5142% | -4.2% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00735 | -63.6% | -0.4676% | -3.8% |  |
| 2017-11-21 | CYTK@2004-04-29 | CYTK | -0.01751 | -25.7% | 0.4495% | 3.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00720 | -62.3% | 0.4485% | 3.7% |  |
| 2020-05-05 | AAVL@2014-07-31 | ADVM | -0.01146 | 38.3% | -0.4393% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 102% of the gross P&L (14% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.34% against 1.01%).
- Against the market: long side -0.43% a year (Sharpe -0.16), short side 1.40% (Sharpe 0.52; positive = its names lagged the market); long share -44%. Raw: long 7.42%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | 0.97% | 0.39 | 0.36 |
| mid | -64% | -0.65% | -0.29 | 0.36 |
| high | 69% | 0.70% | 0.42 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.246% | -24.3% | 191 |
| GDOT@2010-07-22 | GDOT | -0.166% | -16.4% | 399 |
| AAVL@2014-07-31 | ADVM | -0.162% | -16.0% | 174 |
| RNT@2004-01-02 | PRG | 0.149% | 14.7% | 485 |
| AERI@2013-10-25 | AERI | -0.136% | -13.5% | 144 |
| CDIS@2004-01-02 | HLX | 0.134% | 13.2% | 489 |
| BXC@2004-12-14 | BXC | 0.130% | 12.9% | 45 |
| CUBI@2013-05-16 | CUBI | 0.117% | 11.5% | 324 |
| ANAC@2010-11-24 |  | 0.114% | 11.3% | 118 |
| NBIX@2004-01-02 | NBIX | -0.113% | -11.1% | 262 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01774 | 172.2% | -3.0556% | -30.2% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.01560 | -63.6% | -0.9928% | -9.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00924 | -81.2% | -0.7500% | -7.4% | yes |
| 2019-08-09 | PUMP@2017-03-17 | PUMP | 0.02726 | -26.5% | -0.7215% | -7.1% |  |
| 2021-01-26 | CTL@2004-01-02 | LUMN | 0.02531 | 28.1% | 0.7111% | 7.0% |  |
| 2021-11-02 | CHGG@2013-11-13 | CHGG | -0.01448 | -48.8% | 0.7067% | 7.0% |  |
| 2019-08-08 | AGS@2018-01-26 | AGS | -0.01340 | -52.0% | 0.6962% | 6.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01068 | -62.3% | -0.6652% | -6.6% |  |
| 2019-08-08 | GDOT@2010-07-22 | GDOT | 0.01535 | -42.0% | -0.6446% | -6.4% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01080 | 58.4% | -0.6309% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.01 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **15,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
