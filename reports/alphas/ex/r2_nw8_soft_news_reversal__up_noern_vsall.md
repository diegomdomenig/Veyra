# r2_nw8_soft_news_reversal__up_noern_vsall

__up_vsall with no NARROW earnings article on k-1 (do the soft rises that continue follow earnings?).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.05 / -0.81 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -474% / 19% / -255% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0055 / 0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 0.43% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.19 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.55 | -0.34 |
| residual Sharpe after momentum and reversal | 0.05 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.18 |
| rank IC x 100 | -0.15 | -0.33 |
| IC t-stat | -0.52 | -1.35 |
| P&L t-stat, gross, unsmoothed | -1.83 | -1.09 |
| Sharpe, gross, best-net half-life | 0.13 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.05** | -0.04 | 0.08 | 0.03 |
| unsmoothed (h0) | -0.55 | -0.81 | 0.02 | 0.17 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.08 | -0.27 | 0.18 | -0.14 | -0.19 | -0.09 | -0.15 | -0.04 | 0.07 | 0.07 | 0.14 | 0.24 | 0.18 | -0.09 | 0.21 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | -0.55 | -3.97% | 2.60% | 20.6% |
| 2 | -1.41 | -0.71 | -3.56% | 1.66% | 13.2% |
| 5 | -0.94 | -0.36 | -2.11% | 1.15% | 9.1% |
| 10 | -0.67 | -0.18 | -1.45% | 0.88% | 7.0% |
| 20 | -0.32 | 0.09 | -0.63% | 0.59% | 4.7% |
| 40 | -0.23 | 0.13 | -0.46% | 0.47% | 3.7% |
| 60 | -0.17 | 0.13 | -0.35% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.04 | 0.19 | 0.19 | 0.13 | 0.36 | 0.17 | 0.29 | 0.26 | -0.08 | 0.13 | -0.30 | -0.27 | -0.28 | -0.08 | 0.04 | -0.22 | 0.19 | 0.10 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 0.33 | -0.08 | -0.28 | -1.79 | 0.33 | -0.08 |
| 2013 | -0.45 | -2.74 | -3.17 | -0.84 | -2.85 | -2.74 | -3.17 |
| 2014 | -0.12 | 0.21 | -0.42 | -1.56 | -3.96 | 0.21 | -0.42 |
| 2015 | 0.35 | -0.28 | -0.68 | -1.06 | -2.88 | -0.28 | -0.68 |
| 2016 | -0.47 | 3.15 | 2.81 | 2.42 | 1.10 | 3.15 | 2.81 |
| 2017 | -0.10 | -0.59 | -0.95 | -1.56 | -3.35 | -0.59 | -0.95 |
| 2018 | 0.81 | 0.29 | 0.00 | -0.34 | -2.01 | 0.29 | 0.00 |
| 2019 | -0.55 | 0.77 | 0.51 | 1.65 | 0.69 | 0.77 | 0.51 |
| 2020 | -0.45 | -1.20 | -1.46 | -0.72 | -1.55 | -1.20 | -1.46 |
| 2021 | -0.48 | 0.90 | 0.68 | -1.17 | -2.09 | 0.90 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: -474% of the gross P&L (19% of the absolute contributions); top 10 names: -255%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.31% against 0.28%).
- Against the market: long side -0.14% a year (Sharpe -0.12), short side 0.43% (Sharpe 0.19; positive = its names lagged the market); long share -47%. Raw: long 7.73%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -336% | -0.96% | -0.69 | 0.22 |
| mid | 387% | 1.10% | 0.74 | 0.30 |
| high | 49% | 0.14% | 0.08 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.212% | -74.6% | 2517 |
| ZM@2019-04-18 | ZM | -0.148% | -52.1% | 442 |
| NFLX@2004-01-02 | NFLX | -0.122% | -42.8% | 2517 |
| I@2013-04-18 | I | 0.109% | 38.2% | 416 |
| MSFT@2004-01-02 | MSFT | -0.098% | -34.3% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.090% | -31.8% | 463 |
| OSTK@2004-01-02 | OSTK | 0.089% | 31.2% | 2180 |
| NVAX@2004-01-02 | NVAX | -0.089% | -31.2% | 964 |
| AMZN@2004-01-02 | AMZN | -0.082% | -29.0% | 2517 |
| SSTI@2017-06-07 | SSTI | -0.082% | -29.0% | 532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01530 | -41.2% | 0.6303% | 22.2% |  |
| 2020-03-16 | MRNA@2018-12-07 | MRNA | -0.02114 | 24.4% | -0.5152% | -18.1% |  |
| 2020-06-08 | BYND@2019-05-02 | BYND | -0.02183 | 21.7% | -0.4730% | -16.6% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | -0.01219 | 37.5% | -0.4569% | -16.1% |  |
| 2021-09-07 | XSPL@2018-05-03 | BBIG | -0.02151 | 21.1% | -0.4528% | -15.9% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01948 | -21.1% | 0.4100% | 14.4% |  |
| 2020-03-09 | NVAX@2004-01-02 | NVAX | -0.01973 | -19.7% | 0.3890% | 13.7% |  |
| 2020-03-09 | MRNA@2018-12-07 | MRNA | -0.02111 | -18.0% | 0.3792% | 13.3% |  |
| 2019-05-10 | SSTI@2017-06-07 | SSTI | -0.01919 | -18.8% | 0.3601% | 12.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.00649 | -54.0% | 0.3505% | 12.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: 287% of the gross P&L (39% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe -0.54 (return a year -1.17% against -1.29%).
- Against the market: long side -0.36% a year (Sharpe -0.34), short side -0.93% (Sharpe -0.36; positive = its names lagged the market); long share 28%. Raw: long 3.41%, short -4.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | -0.03% | -0.03 | 0.06 |
| mid | 31% | -0.40% | -0.32 | 0.09 |
| high | 66% | -0.85% | -0.44 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.130% | 10.1% | 746 |
| AMC@2013-12-18 | AMC | -0.120% | 9.3% | 404 |
| IPOA@2017-09-29 | SPCE | -0.106% | 8.2% | 283 |
| SRNE@2013-10-25 | SRNE | -0.104% | 8.0% | 321 |
| PLUG@2004-01-02 | PLUG | -0.082% | 6.4% | 303 |
| NLNK@2011-11-11 | NLNK | 0.075% | -5.8% | 397 |
| BLNK@2018-02-14 | BLNK | -0.073% | 5.7% | 244 |
| MSTR@2004-01-02 | MSTR | 0.067% | -5.2% | 820 |
| PACB@2010-10-27 | PACB | 0.067% | -5.2% | 290 |
| Z@2011-07-20 | Z | 0.065% | -5.1% | 782 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01169 | 95.2% | -1.1135% | 8.6% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.01518 | -49.7% | 0.7540% | -5.8% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | -0.01547 | 45.1% | -0.6971% | 5.4% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.01346 | 51.7% | -0.6954% | 5.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00974 | 62.1% | -0.6050% | 4.7% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01078 | 51.1% | -0.5504% | 4.3% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.01512 | -35.8% | 0.5414% | -4.2% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01214 | 44.0% | -0.5336% | 4.1% |  |
| 2020-12-22 | BLNK@2018-02-14 | BLNK | -0.01846 | 28.9% | -0.5334% | 4.1% |  |
| 2021-11-05 | TRHC@2016-09-29 | TRHC | -0.01010 | -52.3% | 0.5280% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.58 | -0.57 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **65,592**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
