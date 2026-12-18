# r2_ea19_streak_break__rev

EA19 on revenue beats: the first revenue miss (actual below consensus revenue by 0.1% or more) after K >= 4 revenue beats scores -min(K, 8)/8, the first revenue beat after K >= 3 misses +min(K, 8)/8; held 42 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -867% / 36% / -219% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / 0.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | 0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | 0.04 |
| residual Sharpe after momentum and reversal | 0.09 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.04 |
| rank IC x 100 | 0.08 | 0.19 |
| IC t-stat | 0.51 | 1.24 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.13 |
| Sharpe, gross, best-net half-life | -0.06 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.44 |
| best-net half-life | 5 | 5 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.04 | **0.09** | -0.05 | -0.06 | 0.02 |
| unsmoothed (h0) | -0.04 | 0.09 | -0.05 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | -0.00 | -0.03 | -0.03 | -0.02 | -0.07 | 0.12 | -0.14 | 0.04 | 0.11 | 0.06 | 0.02 | 0.03 | -0.14 | 0.05 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.04 | -1.63% | 1.36% | 10.8% |
| 2 | -0.68 | -0.09 | -1.36% | 0.98% | 7.8% |
| 5 | -0.55 | -0.06 | -1.07% | 0.75% | 5.9% |
| 10 | -0.58 | -0.19 | -1.12% | 0.53% | 4.2% |
| 20 | -0.56 | -0.21 | -1.03% | 0.43% | 3.4% |
| 40 | -0.57 | -0.24 | -0.97% | 0.35% | 2.8% |
| 60 | -0.58 | -0.24 | -0.93% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.16 | 0.12 | 0.06 | 0.11 | 0.21 | 0.22 | 0.24 | 0.19 | 0.22 | 0.16 | 0.20 | 0.21 | 0.23 | 0.23 | 0.23 | 0.15 | 0.08 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.10 | 1.33 | 0.83 | 1.33 | 0.83 | 1.18 | 0.74 |
| 2014 | -0.53 | -1.24 | -2.07 | -1.24 | -2.07 | -1.75 | -2.33 |
| 2015 | 0.25 | 1.66 | 0.79 | 1.66 | 0.79 | 1.65 | 1.05 |
| 2016 | -0.63 | 1.63 | 0.67 | 1.63 | 0.67 | 0.75 | 0.15 |
| 2017 | 0.89 | 0.03 | -0.93 | 0.03 | -0.93 | -0.39 | -1.02 |
| 2018 | -0.00 | -1.48 | -2.38 | -1.48 | -2.38 | -1.16 | -1.69 |
| 2019 | 0.62 | -0.24 | -1.31 | -0.24 | -1.31 | -0.67 | -1.26 |
| 2020 | 0.74 | -0.47 | -1.06 | -0.47 | -1.06 | 0.56 | 0.17 |
| 2021 | -0.79 | -0.94 | -1.69 | -0.94 | -1.69 | -0.78 | -1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.04

- Top 1% of name-days: -867% of the gross P&L (36% of the absolute contributions); top 10 names: -219%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.07% against -0.08%).
- Against the market: long side -0.34% a year (Sharpe -0.19), short side 0.27% (Sharpe 0.17; positive = its names lagged the market); long share 502%. Raw: long 5.75%, short -5.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -289% | 0.22% | 0.16 | 0.25 |
| mid | 735% | -0.56% | -0.43 | 0.25 |
| high | -346% | 0.26% | 0.24 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VNDA@2006-04-12 | VNDA | 0.085% | -111.1% | 1850 |
| SSYS@2004-01-02 | SSYS | 0.081% | -106.3% | 1914 |
| ATRO@2004-01-02 | ATRO | -0.074% | 97.1% | 1687 |
| CWEI@2004-01-02 |  | 0.071% | -93.1% | 865 |
| RMTI@2004-01-02 | RMTI | 0.071% | -92.7% | 998 |
| BE@2018-07-25 | BE | -0.069% | 90.2% | 490 |
| MEOH@2004-01-02 | MEOH | 0.060% | -78.5% | 1914 |
| PCRX@2011-02-03 | PCRX | 0.060% | -78.5% | 1914 |
| RCAP@2013-06-05 | RCAP | -0.059% | 77.6% | 219 |
| TROX@2012-06-18 | TROX | -0.058% | 76.5% | 1447 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00931 | 95.9% | 0.8930% | -117.5% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.01330 | 52.1% | -0.6936% | 91.2% |  |
| 2021-01-07 | SSYS@2004-01-02 | SSYS | 0.01748 | 39.0% | 0.6813% | -89.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00696 | 71.9% | 0.5008% | -65.9% |  |
| 2013-12-02 | CNI@2004-01-02 | CNI | 0.00862 | -48.6% | -0.4192% | 55.1% |  |
| 2019-10-04 | AVYA@2018-01-17 | AVYA | 0.01341 | 30.7% | 0.4121% | -54.2% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00469 | 81.1% | 0.3802% | -50.0% |  |
| 2015-07-07 | DEPO@2004-01-02 | DEPO | -0.00974 | 38.7% | -0.3767% | 49.6% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.01106 | -33.8% | -0.3734% | 49.1% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.00782 | 45.4% | -0.3549% | 46.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.04 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **48,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
