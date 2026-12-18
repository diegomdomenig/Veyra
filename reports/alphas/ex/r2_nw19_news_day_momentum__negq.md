# r2_nw19_news_day_momentum__negq

Variant c: -z(QMOM) alone, within size half (the no-news half of the doubt test: positive means no-news momentum reverts).

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.37** |
| Sharpe, gross, unsmoothed | -0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.12 / -0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.44 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -147% / 16% / -10% |
| rank IC (1 session ahead), mean | -0.0095 |
| IC information ratio, annualised | -1.80 |
| IC t-stat (Newey-West, 10 lags) | -6.12 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0095 / -6.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -2.20% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.83% / -0.76% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.37 | -0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.49 | -0.46 |
| residual Sharpe after momentum and reversal | -0.12 | -0.49 |
| Sharpe, gross, returns clipped at ±30% | -0.44 | -0.39 |
| rank IC x 100 | -0.95 | -1.01 |
| IC t-stat | -6.12 | -5.44 |
| P&L t-stat, gross, unsmoothed | -1.59 | -1.53 |
| Sharpe, gross, best-net half-life | -0.37 | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.37 | **-0.12** | -0.80 | 0.01 | 0.72 |
| unsmoothed (h0) | -0.49 | -0.39 | -0.88 | 0.03 | 0.79 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.13 | -0.11 | -0.01 | 0.02 | 0.07 | -0.80 | 0.01 | -0.43 | -0.11 | 0.34 | 0.37 | 0.26 | 0.30 | -0.27 | 0.71 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.49 | -3.83% | 1.36% | 10.8% |
| 2 | -0.70 | -0.48 | -3.12% | 0.71% | 5.6% |
| 5 | -0.64 | -0.46 | -2.86% | 0.55% | 4.3% |
| 10 | -0.58 | -0.42 | -2.59% | 0.46% | 3.7% |
| 20 | -0.60 | -0.45 | -2.63% | 0.41% | 3.2% |
| 40 | -0.55 | -0.41 | -2.38% | 0.37% | 3.0% |
| 60 | -0.52 | -0.37 | -2.20% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.95 | -0.94 | -0.94 | -0.94 | -0.92 | -0.92 | -0.93 | -0.93 | -0.92 | -0.91 | -0.92 | -0.91 | -0.90 | -0.91 | -0.91 | -0.91 | -0.90 | -0.91 | -0.89 | -0.89 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.84 | -1.01 | -1.22 | -1.08 | -1.59 | -1.01 | -1.22 |
| 2013 | -0.73 | -0.66 | -0.88 | -0.62 | -1.18 | -0.66 | -0.88 |
| 2014 | -0.75 | -0.09 | -0.32 | -0.77 | -1.35 | -0.09 | -0.32 |
| 2015 | -1.94 | -1.76 | -1.88 | -1.62 | -1.88 | -1.76 | -1.88 |
| 2016 | -0.32 | 1.00 | 0.86 | 0.72 | 0.33 | 1.00 | 0.86 |
| 2017 | -1.04 | -0.75 | -0.96 | -0.98 | -1.45 | -0.75 | -0.96 |
| 2018 | -1.40 | -0.66 | -0.81 | -1.05 | -1.41 | -0.66 | -0.81 |
| 2019 | -0.49 | 0.16 | 0.04 | -0.18 | -0.49 | 0.16 | 0.04 |
| 2020 | -1.11 | -0.31 | -0.42 | 0.10 | -0.16 | -0.31 | -0.42 |
| 2021 | -0.90 | -0.15 | -0.30 | -0.06 | -0.43 | -0.15 | -0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.37

- Top 1% of name-days: -147% of the gross P&L (16% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -1.82% against -1.59%).
- Against the market: long side -0.83% a year (Sharpe -0.30), short side -0.76% (Sharpe -0.22; positive = its names lagged the market); long share 52%. Raw: long 7.03%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | -0.27% | -0.22 | 0.19 |
| mid | 56% | -0.88% | -0.43 | 0.36 |
| high | 27% | -0.44% | -0.20 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.164% | -10.3% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.153% | -9.6% | 985 |
| SHOP@2015-05-21 | SHOP | -0.118% | 7.4% | 1407 |
| MRNA@2018-12-07 | MRNA | 0.089% | -5.6% | 525 |
| PBYI@2012-10-19 | PBYI | 0.081% | -5.1% | 1821 |
| ENPH@2012-03-30 | ENPH | -0.081% | 5.1% | 989 |
| W@2014-10-02 | W | -0.070% | 4.4% | 1574 |
| ARWR@2004-09-03 | ARWR | -0.066% | 4.2% | 1429 |
| EXAS@2004-01-02 | EXAS | -0.065% | 4.1% | 2506 |
| APPY@2007-08-28 | RIOT | 0.065% | -4.1% | 424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00182 | 295.4% | 0.5369% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00206 | 230.9% | 0.4763% | -3.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00210 | 199.7% | -0.4198% | 2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00263 | 145.0% | -0.3816% | 2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00266 | 140.1% | -0.3725% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00270 | 134.8% | 0.3635% | -2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00169 | 193.5% | 0.3263% | -2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00395 | -81.2% | 0.3209% | -2.0% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00282 | 103.9% | 0.2931% | -1.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00305 | 87.7% | 0.2675% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.49

- Top 1% of name-days: -97% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -2.26% against -2.22%).
- Against the market: long side -1.28% a year (Sharpe -0.41), short side -0.94% (Sharpe -0.27; positive = its names lagged the market); long share 58%. Raw: long 6.57%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | -0.34% | -0.29 | 0.16 |
| mid | 49% | -1.09% | -0.52 | 0.34 |
| high | 36% | -0.79% | -0.32 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.166% | -7.5% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.128% | -5.8% | 985 |
| SHOP@2015-05-21 | SHOP | -0.123% | 5.5% | 1407 |
| MRNA@2018-12-07 | MRNA | 0.092% | -4.2% | 525 |
| ENPH@2012-03-30 | ENPH | -0.089% | 4.0% | 989 |
| PTCT@2013-06-20 | PTCT | -0.087% | 3.9% | 1820 |
| AEGR@2010-10-22 | AEGR | -0.077% | 3.5% | 817 |
| NTNX@2016-09-30 | NTNX | 0.075% | -3.4% | 1070 |
| PCYC@2004-01-02 |  | -0.074% | 3.3% | 856 |
| EXAS@2004-01-02 | EXAS | -0.068% | 3.1% | 2151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00240 | 199.7% | -0.4789% | 2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00257 | 168.1% | 0.4328% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00317 | 134.8% | 0.4275% | -1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00279 | 145.0% | -0.4043% | 1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00132 | 295.4% | 0.3893% | -1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00249 | 130.0% | 0.3234% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00229 | 140.1% | -0.3206% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00306 | 103.9% | 0.3184% | -1.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00456 | 69.6% | -0.3175% | 1.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00351 | 86.9% | -0.3047% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.87 | -0.88 | -1.06 |

## Trials

Trials in this window, every evaluation counted: **70,317**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
