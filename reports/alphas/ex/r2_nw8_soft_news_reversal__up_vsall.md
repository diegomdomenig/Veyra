# r2_nw8_soft_news_reversal__up_vsall

Up leg only: minus z[k] of SOFTONLY moves with z[k] >= 1, decayed over 5, against every other name at 0 (a short of the soft-news spikes).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.02 / -0.81 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.16 / -0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -643% / 23% / -113% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0068 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 0.37% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.24 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.55 | -0.36 |
| residual Sharpe after momentum and reversal | 0.02 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.22 |
| rank IC x 100 | -0.05 | -0.21 |
| IC t-stat | -0.15 | -0.88 |
| P&L t-stat, gross, unsmoothed | -1.80 | -1.17 |
| Sharpe, gross, best-net half-life | 0.14 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.02 |
| best-net half-life | 60 | 20 |
| style R² | 0.20 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.17 | **0.02** | -0.00 | 0.10 | 0.04 |
| unsmoothed (h0) | -0.55 | -0.81 | 0.02 | 0.17 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.08 | -0.26 | 0.18 | -0.14 | -0.19 | -0.08 | -0.16 | -0.03 | 0.06 | 0.06 | 0.14 | 0.24 | 0.18 | -0.08 | 0.20 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | -0.55 | -4.17% | 2.79% | 22.2% |
| 2 | -1.27 | -0.52 | -3.18% | 1.75% | 13.9% |
| 5 | -0.80 | -0.20 | -1.84% | 1.23% | 9.8% |
| 10 | -0.48 | 0.01 | -1.05% | 0.88% | 7.0% |
| 20 | -0.24 | 0.17 | -0.48% | 0.60% | 4.8% |
| 40 | -0.21 | 0.14 | -0.42% | 0.47% | 3.7% |
| 60 | -0.17 | 0.14 | -0.35% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.08 | 0.12 | 0.16 | 0.20 | 0.35 | 0.22 | 0.30 | 0.38 | -0.01 | 0.16 | -0.44 | -0.22 | -0.12 | -0.19 | -0.12 | -0.21 | 0.06 | 0.32 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 0.84 | 0.40 | -0.40 | -1.96 | 0.56 | 0.17 |
| 2013 | -0.59 | -3.48 | -3.95 | -0.83 | -3.02 | -3.01 | -3.44 |
| 2014 | -0.08 | -0.26 | -1.02 | -1.54 | -3.86 | 0.31 | -0.31 |
| 2015 | 0.18 | 0.13 | -0.38 | -0.91 | -2.92 | -0.10 | -0.50 |
| 2016 | -1.19 | 1.56 | 1.13 | 1.89 | 0.54 | 3.40 | 3.06 |
| 2017 | 0.22 | 0.61 | -0.02 | -1.26 | -3.28 | -0.18 | -0.56 |
| 2018 | 0.71 | 0.48 | 0.05 | -0.16 | -1.90 | 0.30 | 0.00 |
| 2019 | -0.68 | 0.33 | -0.06 | 1.60 | 0.62 | 0.81 | 0.54 |
| 2020 | 0.41 | 0.06 | -0.25 | -1.01 | -1.95 | -1.40 | -1.65 |
| 2021 | -0.25 | 0.59 | 0.29 | -1.00 | -1.97 | 0.77 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.17

- Top 1% of name-days: -643% of the gross P&L (23% of the absolute contributions); top 10 names: -113%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.32% against 0.34%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 0.35% (Sharpe 0.16; positive = its names lagged the market); long share -2%. Raw: long 7.13%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -203% | -0.69% | -0.52 | 0.16 |
| mid | 197% | 0.67% | 0.50 | 0.25 |
| high | 107% | 0.36% | 0.22 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.130% | -38.1% | 2195 |
| ZM@2019-04-18 | ZM | -0.101% | -29.6% | 442 |
| MRNA@2018-12-07 | MRNA | -0.093% | -27.2% | 489 |
| RIMM@2004-01-02 | BB | 0.082% | 24.0% | 1985 |
| AMZN@2004-01-02 | AMZN | -0.072% | -21.0% | 2195 |
| MGG@2004-01-02 | MGM | -0.070% | -20.5% | 2195 |
| MU@2004-01-02 | MU | -0.068% | -20.0% | 2195 |
| AMC@2013-12-18 | AMC | 0.065% | 19.1% | 1231 |
| I@2013-04-18 | I | 0.065% | 18.9% | 268 |
| RCL@2004-01-02 | RCL | -0.062% | -18.1% | 2195 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01257 | -41.2% | 0.5177% | 15.2% |  |
| 2019-06-03 | MRTX@2013-07-15 | MRTX | -0.01394 | 31.6% | -0.4403% | -12.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00449 | 97.6% | -0.4380% | -12.8% |  |
| 2016-08-01 | KERX@2004-01-02 | KERX | -0.01162 | -35.9% | 0.4166% | 12.2% |  |
| 2021-09-07 | XSPL@2018-05-03 | BBIG | -0.01803 | 21.1% | -0.3795% | -11.1% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.00859 | 42.2% | -0.3625% | -10.6% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.00632 | -54.0% | 0.3415% | 10.0% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01584 | -21.1% | 0.3335% | 9.8% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | -0.01184 | 27.8% | -0.3292% | -9.7% |  |
| 2013-01-02 | ZIP@2011-04-14 | ZIP | -0.00672 | 47.8% | -0.3215% | -9.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: 288% of the gross P&L (39% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.56 (return a year -1.23% against -1.29%).
- Against the market: long side -0.23% a year (Sharpe -0.20), short side -1.06% (Sharpe -0.41; positive = its names lagged the market); long share 18%. Raw: long 3.50%, short -4.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | 0.02% | 0.02 | 0.07 |
| mid | 46% | -0.59% | -0.45 | 0.09 |
| high | 56% | -0.72% | -0.38 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | -0.136% | 10.6% | 259 |
| IPOA@2017-09-29 | SPCE | -0.131% | 10.2% | 306 |
| AMC@2013-12-18 | AMC | -0.119% | 9.2% | 435 |
| SRNE@2013-10-25 | SRNE | -0.107% | 8.3% | 347 |
| BBBY@2004-01-02 | BBBY | -0.089% | 7.0% | 871 |
| PACB@2010-10-27 | PACB | 0.084% | -6.5% | 312 |
| NLNK@2011-11-11 | NLNK | 0.071% | -5.5% | 420 |
| MAXR@2017-10-10 | MAXR | 0.070% | -5.4% | 332 |
| Z@2011-07-20 | Z | 0.066% | -5.1% | 839 |
| MSTR@2004-01-02 | MSTR | 0.063% | -4.9% | 882 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01108 | 95.2% | -1.0554% | 8.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00593 | 134.8% | 0.7999% | -6.2% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.01447 | -49.7% | 0.7188% | -5.6% |  |
| 2014-08-08 | TKMR@2010-11-15 | TKMR | -0.01486 | 45.1% | -0.6697% | 5.2% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.01251 | 51.7% | -0.6463% | 5.0% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00929 | 62.1% | -0.5769% | 4.5% |  |
| 2021-11-05 | TRHC@2016-09-29 | TRHC | -0.00991 | -52.3% | 0.5181% | -4.0% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.01441 | -35.8% | 0.5161% | -4.0% |  |
| 2020-12-22 | BLNK@2018-02-14 | BLNK | -0.01753 | 28.9% | -0.5065% | 3.9% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00990 | 50.9% | -0.5042% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.51 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **64,227**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
