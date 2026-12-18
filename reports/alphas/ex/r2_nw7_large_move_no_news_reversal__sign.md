# r2_nw7_large_move_no_news_reversal__sign

As main with x = -sign(z[k]) (equal weights: the z transform puts the book on the largest moves).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.64 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.98 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 19% / -0% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 1.09% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.64 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.13 | 0.16 |
| residual Sharpe after momentum and reversal | 0.64 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.70 |
| rank IC x 100 | 0.18 | 0.20 |
| IC t-stat | 2.71 | 2.50 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.53 |
| Sharpe, gross, best-net half-life | 0.84 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.31 |
| best-net half-life | 40 | 40 |
| style R² | 0.32 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.90 | **0.64** | -0.03 | 0.28 | 0.23 |
| unsmoothed (h0) | 0.13 | -0.29 | 0.06 | 0.63 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.21 | -0.03 | -0.08 | 0.05 | 0.18 | -0.14 | -0.44 | 0.06 | -0.14 | 0.09 | 0.16 | 0.19 | 0.15 | 0.07 | 0.32 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 0.13 | -5.61% | 6.01% | 47.7% |
| 2 | -0.39 | 0.44 | -1.67% | 3.28% | 26.1% |
| 5 | -0.04 | 0.67 | -0.15% | 2.12% | 16.8% |
| 10 | 0.19 | 0.81 | 0.49% | 1.41% | 11.2% |
| 20 | 0.38 | 0.90 | 0.86% | 0.92% | 7.3% |
| 40 | 0.40 | 0.84 | 0.79% | 0.64% | 5.1% |
| 60 | 0.37 | 0.79 | 0.72% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.21 | 0.17 | 0.20 | 0.19 | 0.16 | 0.16 | 0.18 | 0.13 | 0.17 | 0.19 | 0.18 | 0.13 | 0.14 | 0.04 | 0.05 | 0.08 | 0.12 | 0.10 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.52 | -0.20 | 1.08 | -0.61 | 0.40 | -0.17 |
| 2013 | 0.05 | -0.44 | -1.23 | -1.41 | -3.77 | -0.58 | -1.22 |
| 2014 | -0.11 | 0.32 | -0.33 | -0.79 | -2.25 | -0.04 | -0.55 |
| 2015 | 0.10 | 1.62 | 1.03 | 1.04 | -0.49 | 1.51 | 1.03 |
| 2016 | 0.28 | 0.71 | 0.02 | 0.35 | -0.97 | 0.80 | 0.21 |
| 2017 | 0.03 | -0.18 | -0.81 | -1.63 | -3.06 | 0.21 | -0.32 |
| 2018 | 0.44 | 1.13 | 0.34 | 1.60 | -0.19 | 1.14 | 0.51 |
| 2019 | 0.14 | 1.60 | 1.04 | -1.53 | -2.69 | 1.34 | 0.83 |
| 2020 | 0.30 | 0.83 | 0.55 | 0.49 | -0.20 | 0.96 | 0.71 |
| 2021 | 0.41 | 3.08 | 2.54 | 1.59 | 0.43 | 2.67 | 2.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.90

- Top 1% of name-days: 39% of the gross P&L (19% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.09% against 2.02%).
- Against the market: long side 0.80% a year (Sharpe 0.51), short side 1.23% (Sharpe 0.87; positive = its names lagged the market); long share 39%. Raw: long 8.66%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.50% | 0.40 | 0.38 |
| mid | 46% | 0.93% | 0.74 | 0.35 |
| high | 29% | 0.59% | 0.65 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTE@2006-03-27 | BTE | -0.057% | -2.8% | 943 |
| ITCI@2014-01-31 | ITCI | 0.052% | 2.6% | 1486 |
| AT@2010-07-23 | AT | -0.052% | -2.6% | 311 |
| VNDA@2006-04-12 | VNDA | 0.050% | 2.5% | 2057 |
| CSIQ@2006-11-09 | CSIQ | 0.047% | 2.3% | 1784 |
| AER@2006-11-21 | AER | -0.046% | -2.3% | 2517 |
| SSW@2005-08-09 | ATCO | 0.045% | 2.2% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.044% | -2.2% | 2517 |
| TDSC@2004-01-02 | DDD | -0.042% | -2.1% | 2027 |
| AMC@2013-12-18 | AMC | 0.042% | 2.1% | 1430 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.01088 | 41.2% | -0.4482% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00249 | 172.2% | -0.4284% | -2.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00370 | 95.9% | 0.3551% | 1.8% |  |
| 2016-06-29 | ESPR@2013-06-26 | ESPR | -0.00799 | -40.3% | 0.3220% | 1.6% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00526 | -60.0% | -0.3157% | -1.6% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00776 | 36.2% | 0.2812% | 1.4% |  |
| 2021-08-05 | ANVS@2020-01-29 | ANVS | 0.01702 | 15.9% | 0.2711% | 1.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00244 | 106.0% | -0.2588% | -1.3% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00367 | 68.1% | -0.2499% | -1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00338 | 69.2% | 0.2341% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -192% of the gross P&L (16% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 1.32% against 0.66%).
- Against the market: long side -0.61% a year (Sharpe -0.16), short side 1.27% (Sharpe 0.36; positive = its names lagged the market); long share -91%. Raw: long 7.34%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -272% | -1.79% | -0.52 | 0.41 |
| mid | 176% | 1.16% | 0.39 | 0.34 |
| high | 196% | 1.29% | 0.65 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | 0.276% | 41.8% | 185 |
| IMGN@2004-01-02 | IMGN | -0.184% | -27.9% | 173 |
| CVT@2013-08-09 |  | -0.168% | -25.5% | 31 |
| HIIQ@2013-02-08 | BFYT | 0.166% | 25.1% | 50 |
| ITCI@2014-01-31 | ITCI | 0.163% | 24.8% | 173 |
| DLX@2004-01-02 | DLX | -0.159% | -24.2% | 269 |
| WVE@2015-11-11 | WVE | -0.148% | -22.5% | 123 |
| CRC@2014-12-01 | CRC | 0.147% | 22.3% | 154 |
| ARDX@2014-06-19 | ARDX | 0.146% | 22.2% | 50 |
| LGND@2004-01-02 | LGND | -0.145% | -21.9% | 241 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.04240 | -46.8% | -1.9854% | -30.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.01783 | 85.3% | -1.5212% | -23.1% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02145 | 65.4% | -1.4031% | -21.3% |  |
| 2020-06-11 | CRON@2018-02-27 | CRON | -0.07971 | -15.4% | 1.2288% | 18.7% |  |
| 2020-05-18 | SOI@2017-05-12 | SOI | 0.08818 | 12.8% | 1.1277% | 17.1% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01585 | -69.2% | -1.0964% | -16.6% |  |
| 2020-05-06 | INSP@2004-01-02 | BCOR | 0.05899 | -17.6% | -1.0380% | -15.8% |  |
| 2020-06-18 | SGMO@2004-01-02 | SGMO | -0.07638 | -13.2% | 1.0067% | 15.3% |  |
| 2020-05-06 | AKCA@2017-07-14 | AKCA | 0.12255 | -8.0% | -0.9837% | -14.9% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.02896 | 33.8% | -0.9789% | -14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.24 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **53,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
