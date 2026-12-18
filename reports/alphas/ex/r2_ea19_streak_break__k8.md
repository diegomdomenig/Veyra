# r2_ea19_streak_break__k8

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; beat runs of K >= 8 only; held 42 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.09 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.03 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1161% / 36% / -361% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 1.96 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0026 / -0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.31 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / -0.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | 0.01 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.44 | -0.29 |
| residual Sharpe after momentum and reversal | -0.09 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.02 |
| rank IC x 100 | 0.46 | 0.19 |
| IC t-stat | 1.96 | 1.00 |
| P&L t-stat, gross, unsmoothed | -1.31 | -0.88 |
| Sharpe, gross, best-net half-life | -0.07 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.19 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.07 | **-0.09** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.44 | -0.49 | 0.00 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.08 | -0.01 | -0.03 | 0.05 | -0.02 | -0.02 | -0.10 | 0.03 | -0.01 | 0.06 | -0.03 | 0.09 | 0.01 | 0.04 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.44 | -2.11% | 0.94% | 7.5% |
| 2 | -0.79 | -0.42 | -1.88% | 0.74% | 5.8% |
| 5 | -0.67 | -0.32 | -1.60% | 0.66% | 5.2% |
| 10 | -0.59 | -0.28 | -1.49% | 0.57% | 4.5% |
| 20 | -0.33 | -0.07 | -0.78% | 0.40% | 3.2% |
| 40 | -0.40 | -0.14 | -0.83% | 0.34% | 2.7% |
| 60 | -0.52 | -0.25 | -1.00% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.53 | 0.57 | 0.49 | 0.50 | 0.44 | 0.48 | 0.43 | 0.43 | 0.41 | 0.29 | 0.39 | 0.36 | 0.32 | 0.43 | 0.47 | 0.34 | 0.42 | 0.31 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.09 | -1.04 | -1.20 | 0.25 | -0.11 | -1.04 | -1.20 |
| 2014 | 1.19 | 0.45 | 0.11 | 0.08 | -0.49 | 0.45 | 0.11 |
| 2015 | -0.05 | -0.96 | -1.24 | 0.38 | -0.15 | -0.96 | -1.24 |
| 2016 | -0.67 | 0.72 | 0.43 | 1.01 | 0.49 | 0.72 | 0.43 |
| 2017 | 0.45 | -1.20 | -1.53 | -0.33 | -0.97 | -1.20 | -1.53 |
| 2018 | 0.46 | -0.46 | -0.74 | -1.43 | -1.95 | -0.46 | -0.74 |
| 2019 | 1.74 | 0.20 | -0.11 | 0.21 | -0.36 | 0.20 | -0.11 |
| 2020 | -0.43 | 0.02 | -0.24 | -2.29 | -2.70 | 0.02 | -0.24 |
| 2021 | 1.16 | 1.13 | 0.88 | -0.70 | -1.16 | 1.13 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.07

- Top 1% of name-days: -1161% of the gross P&L (36% of the absolute contributions); top 10 names: -361%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.08% against -0.17%).
- Against the market: long side 0.15% a year (Sharpe 0.06), short side -0.32% (Sharpe -0.22; positive = its names lagged the market); long share -81%. Raw: long 6.05%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 253% | -0.42% | -0.26 | 0.30 |
| mid | -117% | 0.20% | 0.11 | 0.28 |
| high | -36% | 0.06% | 0.04 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.164% | -98.2% | 588 |
| OSUR@2004-01-02 | OSUR | -0.148% | 89.1% | 1177 |
| BCEI@2011-12-15 |  | -0.128% | 77.0% | 1418 |
| MDCO@2004-01-02 |  | 0.119% | -71.4% | 1631 |
| HRIw@2016-06-20 | HRI | 0.105% | -63.2% | 1133 |
| TTPH@2013-03-20 | TTPH | 0.101% | -60.7% | 329 |
| PCR@2004-01-02 | TPC | 0.099% | -59.5% | 2114 |
| SZI@2004-05-12 | XPO | 0.099% | -59.4% | 2114 |
| BWLD@2004-01-02 |  | 0.096% | -57.4% | 1147 |
| TSLA@2010-06-29 | TSLA | 0.096% | -57.3% | 2114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-10 | BW@2015-07-01 | BW | 0.01071 | -72.3% | -0.7747% | 46.5% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | 0.01797 | 38.7% | 0.6962% | -41.8% |  |
| 2021-03-01 | CATS@2017-04-26 | OTRK | 0.01213 | -46.4% | -0.5622% | 33.8% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.01019 | 50.9% | 0.5189% | -31.2% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01020 | -49.7% | -0.5066% | 30.4% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.00871 | -57.0% | -0.4959% | 29.8% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.00986 | -50.2% | -0.4950% | 29.7% |  |
| 2020-02-05 | PLT@2004-01-02 | PLT | -0.01271 | -38.4% | 0.4879% | -29.3% |  |
| 2021-02-09 | TLRY@2018-07-19 | TLRY | 0.01019 | 40.7% | 0.4151% | -24.9% |  |
| 2021-11-03 | KPTI@2013-11-06 | KPTI | 0.01089 | 37.4% | 0.4071% | -24.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: -111% of the gross P&L (46% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -1.02% against -1.02%).
- Against the market: long side -0.33% a year (Sharpe -0.14), short side -0.70% (Sharpe -0.43; positive = its names lagged the market); long share 32%. Raw: long 3.85%, short -4.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -1.07% | -0.65 | 0.21 |
| mid | 47% | -0.48% | -0.27 | 0.20 |
| high | -52% | 0.53% | 0.39 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSUR@2004-01-02 | OSUR | -0.140% | 13.7% | 878 |
| LXU@2004-01-02 | LXU | 0.139% | -13.6% | 809 |
| X@2004-01-02 | X | 0.124% | -12.2% | 1498 |
| KPTI@2013-11-06 | KPTI | -0.109% | 10.7% | 1243 |
| AGIO@2013-07-24 | AGIO | 0.100% | -9.8% | 1366 |
| SN@2011-12-14 | SN | -0.096% | 9.4% | 674 |
| XOG@2016-10-12 | XOG | -0.095% | 9.3% | 231 |
| TTPH@2013-03-20 | TTPH | 0.091% | -8.9% | 228 |
| DRNA@2014-01-30 |  | 0.090% | -8.8% | 559 |
| FITB@2004-01-02 | FITB | 0.088% | -8.6% | 1498 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.01206 | 78.7% | 0.9493% | -9.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.01003 | 65.2% | 0.6538% | -6.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00973 | 60.8% | 0.5919% | -5.8% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.01704 | -33.8% | -0.5752% | 5.6% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.01183 | -46.8% | -0.5541% | 5.4% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | 0.01429 | 38.7% | 0.5536% | -5.4% |  |
| 2021-04-23 | GEB@2004-01-02 | INO | 0.02151 | -25.0% | -0.5371% | 5.3% |  |
| 2016-03-28 | ALDR@2014-05-08 | ALDR | 0.01055 | 49.6% | 0.5231% | -5.1% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.01134 | 44.1% | -0.4996% | 4.9% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | 0.01288 | 38.6% | 0.4966% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.28 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **48,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
