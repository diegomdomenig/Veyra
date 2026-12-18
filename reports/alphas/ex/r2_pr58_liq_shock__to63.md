# r2_pr58_liq_shock__to63

ln(mean turnover over 63 sessions / over the 252 before).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.18 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.99 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 2.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.91 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.85 | 0.71 |
| residual Sharpe after momentum and reversal | 1.18 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.78 |
| rank IC x 100 | 0.15 | -0.03 |
| IC t-stat | 2.01 | -0.38 |
| P&L t-stat, gross, unsmoothed | 2.70 | 2.23 |
| Sharpe, gross, best-net half-life | 1.03 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.63 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.03 | **1.18** | -0.08 | -0.02 | 0.05 |
| unsmoothed (h0) | 0.85 | 0.98 | -0.09 | -0.00 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.08 | -0.14 | 0.02 | -0.03 | 0.09 | -0.21 | 0.07 | -0.19 | 0.24 | 0.26 | 0.20 | 0.21 | 0.19 | -0.22 | 0.23 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.85 | 0.41% | 0.67% | 5.3% |
| 2 | 0.38 | 0.85 | 0.58% | 0.49% | 3.9% |
| 5 | 0.43 | 0.87 | 0.65% | 0.43% | 3.4% |
| 10 | 0.48 | 0.90 | 0.72% | 0.40% | 3.2% |
| 20 | 0.53 | 0.94 | 0.79% | 0.37% | 2.9% |
| 40 | 0.58 | 0.98 | 0.88% | 0.34% | 2.7% |
| 60 | 0.64 | 1.03 | 0.98% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.28 | 0.75 | 1.19 | 0.27 | 1.28 | 0.75 |
| 2013 | 0.19 | 0.14 | -0.34 | -0.00 | -0.84 | 0.14 | -0.34 |
| 2014 | 0.31 | 1.69 | 1.27 | 1.23 | 0.51 | 1.69 | 1.27 |
| 2015 | 0.02 | -0.13 | -0.51 | 0.33 | -0.27 | -0.13 | -0.51 |
| 2016 | 0.32 | 3.13 | 2.70 | 2.64 | 1.92 | 3.13 | 2.70 |
| 2017 | 0.09 | 0.65 | 0.20 | 0.68 | -0.20 | 0.65 | 0.20 |
| 2018 | -0.17 | 0.05 | -0.40 | 0.38 | -0.30 | 0.05 | -0.40 |
| 2019 | 0.05 | 0.87 | 0.44 | 0.24 | -0.52 | 0.87 | 0.44 |
| 2020 | -0.02 | 0.97 | 0.68 | 0.61 | 0.23 | 0.97 | 0.68 |
| 2021 | 0.55 | 1.66 | 1.37 | 1.46 | 1.08 | 1.66 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.03

- Top 1% of name-days: 26% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.45% against 1.56%).
- Against the market: long side 0.89% a year (Sharpe 0.93), short side 0.70% (Sharpe 0.61; positive = its names lagged the market); long share 56%. Raw: long 8.73%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.02 | 0.35 |
| mid | 62% | 0.97% | 0.84 | 0.34 |
| high | 39% | 0.61% | 0.64 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.059% | -3.8% | 2517 |
| GME@2004-01-02 | GME | 0.053% | 3.4% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.044% | 2.8% | 1951 |
| UBNT@2011-10-14 | UI | -0.044% | -2.8% | 2307 |
| ICPT@2012-10-11 | ICPT | 0.043% | 2.8% | 2014 |
| FLGT@2016-09-29 | FLGT | 0.039% | 2.5% | 442 |
| WRLD@2004-01-02 | WRLD | -0.038% | -2.4% | 2379 |
| IMGN@2004-01-02 | IMGN | 0.038% | 2.4% | 1308 |
| GPAC@2015-10-29 | PRPL | 0.037% | 2.4% | 442 |
| MGNX@2013-10-10 | MGNX | -0.035% | -2.3% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00124 | 281.1% | 0.3499% | 2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00151 | 230.9% | -0.3498% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00191 | 168.1% | -0.3205% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00184 | 146.0% | -0.2682% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00159 | 145.0% | 0.2310% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00130 | 170.8% | -0.2214% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00075 | 295.4% | 0.2204% | 1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1799% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00136 | 112.4% | -0.1533% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00077 | 193.5% | 0.1497% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.29% against 1.33%).
- Against the market: long side 0.91% a year (Sharpe 1.14), short side 0.46% (Sharpe 0.40; positive = its names lagged the market); long share 66%. Raw: long 8.75%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.06% | 0.04 | 0.35 |
| mid | 48% | 0.64% | 0.66 | 0.34 |
| high | 48% | 0.63% | 0.64 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.041% | 3.1% | 2285 |
| WRLD@2004-01-02 | WRLD | -0.037% | -2.8% | 2379 |
| STMP@2004-01-02 |  | -0.036% | -2.7% | 2333 |
| NFLX@2004-01-02 | NFLX | -0.032% | -2.4% | 2517 |
| DXPE@2004-01-02 | DXPE | 0.029% | 2.2% | 2133 |
| TSRO@2012-06-28 |  | 0.028% | 2.1% | 1396 |
| TGI@2004-01-02 | TGI | 0.027% | 2.0% | 2517 |
| KRA@2009-12-17 | KRA | 0.027% | 2.0% | 2378 |
| WATT@2014-03-28 | WATT | -0.027% | -2.0% | 669 |
| EHTH@2006-10-13 | EHTH | 0.027% | 2.0% | 1684 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00199 | 168.1% | -0.3348% | -2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00091 | 281.1% | 0.2552% | 1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00143 | 146.0% | -0.2088% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1941% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00103 | 172.2% | 0.1773% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00128 | 130.4% | 0.1674% | 1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00147 | 112.4% | -0.1656% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00113 | 145.0% | 0.1638% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00083 | 193.5% | 0.1604% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1508% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.01 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **37,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
