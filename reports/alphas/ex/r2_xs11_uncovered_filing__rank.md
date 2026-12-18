# r2_xs11_uncovered_filing__rank

As main with the rank transform (equal bets per live filing).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.42 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.32 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 24% / 12% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.38 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.06 | 0.05 |
| residual Sharpe after momentum and reversal | 0.42 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.38 |
| rank IC x 100 | -0.00 | -0.00 |
| IC t-stat | -0.04 | -0.06 |
| P&L t-stat, gross, unsmoothed | 0.17 | 0.14 |
| Sharpe, gross, best-net half-life | 0.15 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.32 | **0.42** | 0.04 | -0.08 | 0.04 |
| unsmoothed (h0) | 0.06 | 0.26 | -0.02 | -0.19 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.13 | -0.02 | 0.04 | -0.00 | -0.10 | 0.26 | 0.05 | 0.04 | 0.15 | -0.10 | -0.08 | -0.07 | -0.08 | 0.09 | 0.11 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.06 | -3.51% | 3.42% | 27.2% |
| 2 | -0.74 | 0.27 | -1.86% | 2.27% | 18.0% |
| 5 | -0.59 | 0.31 | -1.26% | 1.68% | 13.3% |
| 10 | -0.47 | 0.32 | -0.87% | 1.21% | 9.6% |
| 20 | -0.40 | 0.28 | -0.63% | 0.83% | 6.6% |
| 40 | -0.38 | 0.19 | -0.56% | 0.59% | 4.7% |
| 60 | -0.38 | 0.15 | -0.54% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.03 | 0.05 | 0.05 | 0.04 | 0.07 | 0.10 | 0.12 | 0.13 | 0.09 | 0.10 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.08 | 0.07 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.66 | -1.60 | -0.42 | -1.89 | 0.02 | -0.57 |
| 2013 | -0.08 | 0.30 | -0.67 | -0.64 | -2.22 | -0.62 | -1.32 |
| 2014 | -0.15 | 0.11 | -0.79 | -0.25 | -1.70 | -0.53 | -1.08 |
| 2015 | 0.09 | 1.80 | 1.01 | 0.08 | -1.25 | 1.08 | 0.54 |
| 2016 | 0.15 | 0.58 | -0.21 | 2.32 | 0.93 | -0.14 | -0.70 |
| 2017 | -0.07 | -0.25 | -1.17 | -1.40 | -2.73 | 0.61 | -0.01 |
| 2018 | 0.06 | 0.03 | -0.89 | -0.33 | -1.67 | -0.01 | -0.57 |
| 2019 | 0.07 | 0.03 | -0.81 | -0.77 | -2.15 | -0.47 | -1.01 |
| 2020 | -0.02 | 0.60 | 0.07 | 0.57 | -0.30 | 0.30 | -0.11 |
| 2021 | 0.10 | 0.21 | -0.51 | 0.85 | -0.34 | 0.92 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.32

- Top 1% of name-days: 41% of the gross P&L (24% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.56% against 0.59%).
- Against the market: long side -0.28% a year (Sharpe -0.21), short side 0.86% (Sharpe 0.59; positive = its names lagged the market); long share -49%. Raw: long 7.57%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.19% | 0.16 | 0.34 |
| mid | 56% | 0.33% | 0.26 | 0.35 |
| high | 12% | 0.07% | 0.07 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.109% | -18.5% | 251 |
| NVAX@2004-01-02 | NVAX | 0.086% | 14.6% | 582 |
| CLSK@2020-01-24 | CLSK | -0.071% | -12.1% | 214 |
| TRNE@2019-05-03 | DM | 0.061% | 10.3% | 224 |
| TEN@2004-01-02 | TEN | -0.059% | -10.1% | 2172 |
| PBYI@2012-10-19 | PBYI | 0.056% | 9.5% | 1951 |
| ANAC@2010-11-24 |  | 0.055% | 9.3% | 568 |
| OLN@2004-01-02 | OLN | 0.052% | 8.9% | 2517 |
| UCO@2004-01-02 | AROC | -0.052% | -8.9% | 2011 |
| BCEI@2011-12-15 |  | 0.052% | 8.8% | 1480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00177 | 295.4% | 0.5237% | 8.9% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.00772 | 59.0% | 0.4555% | 7.8% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00563 | -69.4% | 0.3904% | 6.7% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00771 | 50.6% | -0.3899% | -6.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00386 | 87.7% | -0.3388% | -5.8% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.00572 | -53.5% | -0.3059% | -5.2% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | -0.00671 | -44.0% | 0.2952% | 5.0% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00599 | -48.4% | -0.2901% | -4.9% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00573 | 48.9% | -0.2805% | -4.8% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | 0.00570 | -47.8% | -0.2728% | -4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: 300% of the gross P&L (12% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.40% against 0.16%).
- Against the market: long side -1.13% a year (Sharpe -0.53), short side 1.27% (Sharpe 0.58; positive = its names lagged the market); long share -787%. Raw: long 6.72%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.07% | 0.04 | 0.34 |
| mid | -117% | -0.19% | -0.10 | 0.35 |
| high | 171% | 0.28% | 0.19 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.147% | -89.6% | 219 |
| MARA@2014-07-28 | MARA | -0.132% | -80.4% | 83 |
| ZGNX@2010-11-23 | ZGNX | -0.125% | -76.3% | 221 |
| PENN@2004-01-02 | PENN | 0.124% | 75.5% | 397 |
| RNT@2004-01-02 | PRG | 0.107% | 65.3% | 500 |
| LXU@2004-01-02 | LXU | 0.099% | 60.2% | 573 |
| GDOT@2010-07-22 | GDOT | -0.096% | -58.5% | 444 |
| ANAC@2010-11-24 |  | 0.094% | 57.0% | 142 |
| FANG@2012-10-12 | FANG | -0.089% | -54.0% | 443 |
| RPTP@2009-10-27 | RPTP | 0.088% | 53.4% | 105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00879 | 172.2% | -1.5142% | -92.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00907 | -81.2% | -0.7360% | -44.8% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.01028 | -69.4% | 0.7131% | 43.4% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.01057 | 59.0% | 0.6238% | 38.0% |  |
| 2021-11-02 | CHGG@2013-11-13 | CHGG | -0.01272 | -48.8% | 0.6208% | 37.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00697 | 87.7% | -0.6111% | -37.2% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00859 | -62.3% | -0.5349% | -32.6% |  |
| 2019-08-08 | AGS@2018-01-26 | AGS | -0.01000 | -52.0% | 0.5196% | 31.6% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00781 | -63.6% | -0.4971% | -30.3% |  |
| 2015-01-13 | ASPS@2009-08-10 | ASPS | -0.01253 | -38.8% | 0.4860% | 29.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.06 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **15,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
