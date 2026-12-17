# r2_ps6_rev_ex_jump__jmp_quiet

Jump term alone for quiet jumps (|z| > 3 on dollar volume at or below its norm), neutral elsewhere: mirror of the volume condition.

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.28** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.47 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.26 / -0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 22% / 77% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -1.12 |
| IC t-stat (Newey-West, 10 lags) | -1.08 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0086 / -0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 4.7% |
| cost-model cost a year | 4.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / 1.42% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.42.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | -0.12 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.44 | -0.55 |
| residual Sharpe after momentum and reversal | 0.47 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | -0.14 |
| rank IC x 100 | -0.18 | -0.12 |
| IC t-stat | -1.08 | -1.36 |
| P&L t-stat, gross, unsmoothed | -1.09 | -1.62 |
| Sharpe, gross, best-net half-life | 0.28 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | -0.27 |
| best-net half-life | 20 | 20 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.28 | **0.47** | -0.00 | -0.26 | 0.06 |
| unsmoothed (h0) | -0.44 | -0.20 | 0.03 | -0.34 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.11 | -0.04 | 0.02 | 0.03 | -0.10 | 0.00 | 0.22 | -0.04 | 0.03 | 0.01 | -0.05 | -0.03 | -0.00 | -0.05 | 0.07 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.44 | -2.38% | 0.79% | 6.3% |
| 2 | -0.19 | -0.02 | -0.77% | 0.66% | 5.2% |
| 5 | 0.04 | 0.21 | 0.17% | 0.61% | 4.8% |
| 10 | -0.08 | 0.06 | -0.40% | 0.63% | 5.0% |
| 20 | 0.11 | 0.28 | 0.47% | 0.59% | 4.7% |
| 40 | -0.08 | 0.11 | -0.32% | 0.54% | 4.3% |
| 60 | 0.01 | 0.20 | 0.04% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.17 | -0.00 | 0.05 | 0.08 | 0.13 | 0.12 | 0.20 | 0.01 | 0.05 | 0.05 | -0.12 | -0.11 | -0.08 | 0.03 | 0.01 | 0.05 | -0.17 | 0.10 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | -1.51 | -1.70 | -1.33 | -1.53 | -1.51 | -1.70 |
| 2013 | -0.76 | 1.56 | 1.38 | -0.54 | -0.77 | 1.56 | 1.38 |
| 2014 | 0.22 | 2.88 | 2.78 | 2.01 | 1.74 | 2.88 | 2.78 |
| 2015 | -0.72 | -0.53 | -0.67 | -0.87 | -1.06 | -0.53 | -0.67 |
| 2016 | 0.10 | -1.41 | -1.59 | -1.95 | -2.13 | -1.41 | -1.59 |
| 2017 | 0.24 | 1.26 | 1.02 | -0.10 | -0.77 | 1.26 | 1.02 |
| 2018 | 0.42 | 1.50 | 1.34 | 2.20 | 1.83 | 1.50 | 1.34 |
| 2019 | -0.37 | 0.07 | -0.09 | 0.03 | -0.35 | 0.07 | -0.09 |
| 2020 | -0.53 | -0.23 | -0.39 | -0.30 | -0.58 | -0.23 | -0.39 |
| 2021 | -0.08 | 1.16 | 0.95 | -1.01 | -1.46 | 1.16 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.28

- Top 1% of name-days: 40% of the gross P&L (22% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.08% against 1.19%).
- Against the market: long side -0.25% a year (Sharpe -0.07), short side 1.42% (Sharpe 0.37; positive = its names lagged the market); long share -22%. Raw: long 6.66%, short -5.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.34% | 0.11 | 0.21 |
| mid | 17% | 0.20% | 0.09 | 0.14 |
| high | 55% | 0.65% | 0.35 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.812% | -68.4% | 160 |
| ASH@2004-01-02 | ASH | 0.372% | 31.3% | 212 |
| OCN@2004-01-02 | OCN | -0.330% | -27.8% | 49 |
| GB@2004-01-02 | ITGR | 0.309% | 26.0% | 175 |
| GNRC@2010-02-11 | GNRC | 0.295% | 24.8% | 144 |
| ENR@2004-01-02 | ENR | 0.249% | 20.9% | 257 |
| NYLD@2013-07-17 | CWEN | 0.241% | 20.3% | 63 |
| MIC@2004-12-16 | MIC | 0.221% | 18.6% | 208 |
| HLF@2004-12-16 | HLF | 0.189% | 15.9% | 149 |
| DD@2004-01-02 | DD | 0.184% | 15.5% | 195 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-29 | STRA@2004-01-02 | STRA | -0.06382 | 27.7% | -1.7699% | -14.9% |  |
| 2016-01-19 | CWEI@2004-01-02 | CWEI | 0.07692 | -22.9% | -1.7638% | -14.9% |  |
| 2020-02-14 | TNET@2014-03-27 | TNET | -0.08208 | 20.0% | -1.6403% | -13.8% |  |
| 2015-12-17 | CWEI@2004-01-02 | CWEI | 0.08110 | -19.3% | -1.5660% | -13.2% |  |
| 2017-11-16 | ASH@2004-01-02 | ASH | 0.29260 | 5.3% | 1.5641% | 13.2% |  |
| 2019-11-07 | CYTK@2004-04-29 | CYTK | -0.06457 | -23.6% | 1.5256% | 12.9% |  |
| 2013-11-12 | GB@2004-01-02 | GB | 0.21483 | 7.1% | 1.5155% | 12.8% |  |
| 2016-11-04 | AMED@2004-01-02 | AMED | 0.11836 | -12.7% | -1.5085% | -12.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.02651 | -55.0% | 1.4582% | 12.3% |  |
| 2018-01-16 | ENR@2004-01-02 | ENR | 0.10005 | 14.5% | 1.4517% | 12.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: 65% of the gross P&L (23% of the absolute contributions); top 10 names: 127%.
- Returns clipped at ±30%: gross Sharpe -0.50 (return a year -1.72% against -1.57%).
- Against the market: long side -0.43% a year (Sharpe -0.19), short side -1.17% (Sharpe -0.33; positive = its names lagged the market); long share 27%. Raw: long 1.51%, short -3.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | 0.21% | 0.09 | 0.03 |
| mid | 118% | -1.86% | -0.66 | 0.02 |
| high | -5% | 0.08% | 0.06 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CJES@2011-07-29 | CJES | -0.498% | 31.6% | 4 |
| CATM@2007-12-11 | CATM | -0.464% | 29.5% | 24 |
| OVAS@2013-04-30 | OVAS | -0.361% | 22.9% | 6 |
| SGY@2004-01-02 | SGY | 0.302% | -19.2% | 4 |
| BCEI@2011-12-15 | BCEI | -0.279% | 17.7% | 18 |
| VREX@2017-01-30 | VREX | -0.256% | 16.2% | 14 |
| PRIM@2008-08-04 | PRIM | -0.221% | 14.0% | 9 |
| OCN@2004-01-02 | OCN | -0.204% | 12.9% | 3 |
| BBG@2004-12-10 | BBG | -0.203% | 12.9% | 4 |
| KPTI@2013-11-06 | KPTI | 0.191% | -12.1% | 5 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | CATM@2007-12-11 | CATM | -0.19848 | 22.1% | -4.3908% | 27.9% |  |
| 2015-08-28 | CJES@2011-07-29 | CJES | -0.11790 | 22.1% | -2.6107% | 16.6% |  |
| 2016-01-22 | CWEI@2004-01-02 | CWEI | -0.16783 | 14.8% | -2.4855% | 15.8% |  |
| 2021-02-05 | VREX@2017-01-30 | VREX | -0.12676 | 17.9% | -2.2687% | 14.4% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.02917 | 69.6% | 2.0315% | -12.9% |  |
| 2015-08-27 | CJES@2011-07-29 | CJES | -0.10148 | 20.0% | -2.0296% | 12.9% |  |
| 2016-01-25 | OVAS@2013-04-30 | OVAS | 0.11207 | -15.2% | -1.7039% | 10.8% |  |
| 2012-08-02 | OCN@2004-01-02 | OCN | -0.14129 | 11.5% | -1.6188% | 10.3% |  |
| 2020-04-03 | FTAI@2015-05-15 | FTAI | 0.06336 | 25.0% | 1.5818% | -10.1% |  |
| 2016-11-04 | AMED@2004-01-02 | AMED | 0.11836 | -12.7% | -1.5085% | 9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.22 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **2,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
