# r2_ea19_streak_break__beat

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; the broken miss runs only (the beat side); held 42 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.05 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.02 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1801% / 35% / -411% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0038 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.06 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | 0.03 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.31 | -0.11 |
| residual Sharpe after momentum and reversal | -0.05 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.05 |
| rank IC x 100 | 0.29 | 0.12 |
| IC t-stat | 1.09 | 0.54 |
| P&L t-stat, gross, unsmoothed | -1.06 | -0.38 |
| Sharpe, gross, best-net half-life | -0.07 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.16 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.07 | **-0.05** | -0.03 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.31 | -0.32 | -0.02 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.03 | 0.03 | -0.05 | 0.02 | -0.08 | 0.00 | -0.12 | 0.05 | -0.01 | 0.09 | -0.02 | 0.10 | 0.01 | 0.04 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.31 | -1.70% | 0.80% | 6.4% |
| 2 | -0.57 | -0.26 | -1.46% | 0.64% | 5.1% |
| 5 | -0.51 | -0.23 | -1.35% | 0.59% | 4.7% |
| 10 | -0.46 | -0.20 | -1.30% | 0.56% | 4.4% |
| 20 | -0.30 | -0.07 | -0.77% | 0.38% | 3.0% |
| 40 | -0.40 | -0.15 | -0.86% | 0.32% | 2.5% |
| 60 | -0.54 | -0.29 | -1.07% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.31 | 0.32 | 0.32 | 0.24 | 0.05 | 0.15 | 0.23 | 0.27 | 0.34 | 0.31 | 0.32 | 0.29 | 0.21 | 0.31 | 0.45 | 0.40 | 0.45 | 0.34 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.09 | -1.04 | -1.20 | 0.25 | -0.11 | -1.04 | -1.20 |
| 2014 | 1.07 | 0.50 | 0.14 | 0.09 | -0.51 | 0.50 | 0.14 |
| 2015 | 0.17 | -1.14 | -1.39 | 0.37 | -0.04 | -1.14 | -1.39 |
| 2016 | -0.96 | 0.95 | 0.69 | 1.68 | 1.26 | 0.95 | 0.69 |
| 2017 | 0.45 | -0.77 | -1.07 | -0.78 | -1.44 | -0.77 | -1.07 |
| 2018 | -0.06 | -1.11 | -1.38 | -1.53 | -1.98 | -1.11 | -1.38 |
| 2019 | 1.83 | 0.44 | 0.18 | -0.16 | -0.61 | 0.44 | 0.18 |
| 2020 | -0.73 | 0.17 | -0.05 | -1.47 | -1.75 | 0.17 | -0.05 |
| 2021 | 0.76 | 0.71 | 0.50 | -0.32 | -0.60 | 0.71 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.07

- Top 1% of name-days: -1801% of the gross P&L (35% of the absolute contributions); top 10 names: -411%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.06% against -0.18%).
- Against the market: long side 0.13% a year (Sharpe 0.04), short side -0.30% (Sharpe -0.21; positive = its names lagged the market); long share -72%. Raw: long 6.03%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.02% | -0.01 | 0.33 |
| mid | 11% | -0.02% | -0.01 | 0.29 |
| high | 80% | -0.14% | -0.11 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.179% | -100.8% | 583 |
| BCEI@2011-12-15 |  | -0.143% | 80.5% | 1418 |
| PCR@2004-01-02 | TPC | 0.125% | -70.4% | 2114 |
| HRIw@2016-06-20 | HRI | 0.124% | -69.8% | 1133 |
| TROX@2012-06-18 | TROX | 0.116% | -65.2% | 1627 |
| ABX@2004-01-02 | GOLD | 0.113% | -63.8% | 2114 |
| RARE@2014-01-31 | RARE | 0.112% | -63.0% | 1727 |
| TTPH@2013-03-20 | TTPH | 0.105% | -59.1% | 329 |
| BW@2015-07-01 | BW | -0.104% | 58.8% | 252 |
| SZI@2004-05-12 | XPO | 0.104% | -58.5% | 2114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-10 | BW@2015-07-01 | BW | 0.01239 | -72.3% | -0.8961% | 50.5% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | 0.02109 | 38.7% | 0.8170% | -46.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00901 | 84.4% | 0.7602% | -42.8% |  |
| 2021-03-01 | CATS@2017-04-26 | OTRK | 0.01524 | -46.4% | -0.7065% | 39.8% |  |
| 2019-10-30 | QUAD@2010-07-06 | QUAD | 0.01122 | -57.0% | -0.6393% | 36.0% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.01159 | -50.2% | -0.5819% | 32.8% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.01122 | 50.9% | 0.5712% | -32.2% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01123 | -49.7% | -0.5577% | 31.4% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00775 | 69.2% | 0.5362% | -30.2% |  |
| 2021-11-03 | KPTI@2013-11-06 | KPTI | 0.01311 | 37.4% | 0.4899% | -27.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: -272% of the gross P&L (45% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -0.79% against -0.77%).
- Against the market: long side -0.16% a year (Sharpe -0.05), short side -0.61% (Sharpe -0.42; positive = its names lagged the market); long share 21%. Raw: long 3.32%, short -4.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | -0.68% | -0.36 | 0.20 |
| mid | 49% | -0.38% | -0.21 | 0.18 |
| high | -37% | 0.29% | 0.23 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DRNA@2014-01-30 |  | 0.197% | -25.5% | 448 |
| LXU@2004-01-02 | LXU | 0.140% | -18.0% | 726 |
| TDOC@2015-07-01 | TDOC | -0.121% | 15.6% | 836 |
| OSTK@2004-01-02 | OSTK | -0.119% | 15.4% | 1087 |
| XOG@2016-10-12 | XOG | -0.119% | 15.4% | 210 |
| OXY@2004-01-02 | OXY | 0.118% | -15.2% | 1291 |
| XENT@2014-07-24 | XENT | -0.114% | 14.7% | 1005 |
| AGS@2018-01-26 | AGS | -0.110% | 14.2% | 156 |
| AGIO@2013-07-24 | AGIO | 0.104% | -13.4% | 1160 |
| X@2004-01-02 | X | 0.103% | -13.4% | 1291 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.02703 | 78.7% | 2.1279% | -27.5% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.01974 | -46.8% | -0.9243% | 12.0% |  |
| 2021-12-07 | TRUP@2014-07-18 | TRUP | 0.02323 | 39.0% | 0.9068% | -11.7% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.01356 | 65.2% | 0.8839% | -11.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.01312 | 60.8% | 0.7983% | -10.3% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.02295 | -33.8% | -0.7746% | 10.0% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | 0.01763 | 38.7% | 0.6829% | -8.8% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01364 | -48.2% | -0.6577% | 8.5% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.01378 | 46.8% | 0.6454% | -8.4% |  |
| 2019-04-08 | NBEV@2017-02-14 | NBEV | 0.01628 | 38.6% | 0.6277% | -8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.16 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **48,834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
