# r2_ps55_rev_gate_illiq_shock__gate_shlag

-Z_3 * 2 R(S_5/S_63) with S_5 over terms 3 sessions older (off Z_3's days).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.00 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 188% / 15% / 90% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.20 |
| Sharpe, net, traded one session later | -1.20 |
| Sharpe, net of the cost model ($100M) | -3.25 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 12.5% |
| cost-model cost a year | 4.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | 0.01 |
| residual Sharpe after momentum and reversal | 0.18 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | -0.00 |
| rank IC x 100 | 0.02 | 0.02 |
| IC t-stat | 0.43 | 0.34 |
| P&L t-stat, gross, unsmoothed | 0.08 | 0.03 |
| Sharpe, gross, best-net half-life | 0.17 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.20 | -1.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.18** | -0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.02 | -0.01 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.03 | 0.02 | -0.01 | -0.02 | 0.06 | -0.01 | -0.00 | -0.02 | 0.01 | 0.01 | 0.07 | 0.02 | 0.01 | -0.01 | 0.01 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.87 | 0.02 | -11.45% | 11.23% | 89.1% |
| 2 | -5.97 | 0.10 | -6.81% | 6.68% | 53.0% |
| 5 | -4.14 | 0.02 | -4.82% | 4.59% | 36.5% |
| 10 | -3.07 | 0.01 | -3.61% | 3.37% | 26.8% |
| 20 | -2.30 | -0.01 | -2.73% | 2.47% | 19.6% |
| 40 | -1.58 | 0.09 | -1.97% | 1.84% | 14.6% |
| 60 | -1.20 | 0.17 | -1.60% | 1.58% | 12.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | 0.02 | -0.02 | -0.01 | -0.01 | -0.04 | -0.06 | -0.05 | -0.01 | -0.04 | 0.01 | 0.02 | -0.00 | 0.05 | 0.03 | 0.00 | -0.00 | -0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.85 | -0.28 | -0.01 | -12.81 | 0.85 | -0.28 |
| 2013 | 0.04 | 1.23 | -0.65 | 0.65 | -12.68 | 1.23 | -0.65 |
| 2014 | -0.02 | 0.32 | -0.96 | -0.56 | -12.79 | 0.32 | -0.96 |
| 2015 | 0.27 | -0.75 | -2.18 | 2.29 | -9.89 | -0.75 | -2.18 |
| 2016 | -0.07 | -0.07 | -1.67 | -1.29 | -11.91 | -0.07 | -1.67 |
| 2017 | -0.14 | 0.31 | -1.38 | -0.28 | -12.60 | 0.31 | -1.38 |
| 2018 | -0.03 | -1.41 | -2.91 | 0.21 | -11.41 | -1.41 | -2.91 |
| 2019 | -0.07 | -0.51 | -2.01 | -1.25 | -13.30 | -0.51 | -2.01 |
| 2020 | -0.02 | 0.62 | -0.53 | 0.73 | -7.59 | 0.62 | -0.53 |
| 2021 | 0.17 | 0.79 | -0.35 | -0.23 | -8.52 | 0.79 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: 188% of the gross P&L (15% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.23%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side 0.22% (Sharpe 0.26; positive = its names lagged the market); long share 7%. Raw: long 7.87%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.12% | 0.15 | 0.34 |
| mid | -104% | -0.24% | -0.25 | 0.33 |
| high | 151% | 0.35% | 0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.103% | 44.8% | 2014 |
| AVII@2004-01-02 | SRPT | 0.091% | 39.4% | 2328 |
| MARA@2014-07-28 | MARA | 0.049% | 21.3% | 251 |
| BLNK@2018-02-14 | BLNK | 0.049% | 21.1% | 336 |
| SI@2019-11-07 | SI | -0.042% | -18.4% | 232 |
| PTC@2004-01-02 | PAR | -0.041% | -18.0% | 442 |
| MOXC@2016-11-15 | MOXC | 0.041% | 17.9% | 85 |
| TWST@2018-10-31 | TWST | -0.041% | -17.8% | 464 |
| BCEI@2011-12-15 |  | -0.040% | -17.3% | 1590 |
| IPOC@2020-06-12 | CLOV | 0.040% | 17.2% | 128 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00549 | 199.7% | 1.0956% | 47.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00311 | 281.1% | 0.8737% | 38.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00629 | 85.8% | 0.5402% | 23.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00374 | -91.8% | 0.3433% | 15.0% | yes |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00700 | -41.2% | -0.2883% | -12.6% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | 0.00631 | 41.2% | 0.2597% | 11.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00142 | 168.1% | -0.2391% | -10.4% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00473 | 46.8% | -0.2211% | -9.6% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00617 | -35.6% | 0.2200% | 9.6% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | 0.00620 | 32.4% | 0.2013% | 8.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 553% of the gross P&L (11% of the absolute contributions); top 10 names: -287%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.10% against 0.03%).
- Against the market: long side 0.16% a year (Sharpe 0.25), short side -0.14% (Sharpe -0.21; positive = its names lagged the market); long share 703%. Raw: long 8.04%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 237% | 0.06% | 0.09 | 0.33 |
| mid | -404% | -0.11% | -0.15 | 0.33 |
| high | 267% | 0.07% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.035% | -133.8% | 1951 |
| VPRT@2005-09-30 | CMPR | -0.033% | -125.7% | 2517 |
| SEMG@2010-11-11 |  | -0.028% | -106.5% | 1997 |
| SIG@2004-11-16 | SIG | -0.028% | -106.1% | 2517 |
| APPY@2007-08-28 | RIOT | 0.027% | 104.5% | 439 |
| PRTA@2012-12-21 | PRTA | -0.027% | -103.9% | 1911 |
| USCR@2011-02-01 |  | 0.025% | 95.7% | 1488 |
| ITCI@2014-01-31 | ITCI | -0.025% | -94.0% | 1595 |
| FOLD@2007-05-31 | FOLD | 0.024% | 92.5% | 1783 |
| NBL@2004-01-02 |  | 0.024% | 90.5% | 2206 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00092 | 295.4% | -0.2711% | -104.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1932% | -74.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00122 | 146.0% | 0.1775% | 68.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00116 | 134.8% | -0.1571% | -60.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00075 | 199.7% | 0.1496% | 57.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00107 | 121.7% | -0.1301% | -49.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00087 | 145.0% | 0.1268% | 48.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00074 | 168.1% | -0.1249% | -47.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00072 | 172.2% | 0.1237% | 47.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1220% | 46.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.10 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **58,830**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
