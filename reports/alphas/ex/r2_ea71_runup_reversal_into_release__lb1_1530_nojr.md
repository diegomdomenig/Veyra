# r2_ea71_runup_reversal_into_release__lb1_1530_nojr

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), regular reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.44 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.62 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 23% / 1% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 2.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 2.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -2.92 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 17.8% |
| cost-model cost a year | 10.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.60% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.58 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.28 | 0.36 |
| residual Sharpe after momentum and reversal | 0.44 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.59 |
| rank IC x 100 | 0.25 | 0.30 |
| IC t-stat | 2.54 | 2.69 |
| P&L t-stat, gross, unsmoothed | 0.96 | 1.19 |
| Sharpe, gross, best-net half-life | 0.57 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.12 |
| best-net half-life | 5 | 10 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.57 | **0.44** | -0.05 | 0.17 | 0.06 |
| unsmoothed (h0) | 0.28 | 0.27 | 0.04 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.12 | 0.03 | -0.05 | 0.01 | 0.06 | -0.05 | -0.30 | 0.02 | -0.12 | 0.05 | 0.07 | 0.01 | 0.08 | -0.02 | 0.11 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.28 | -4.77% | 6.51% | 51.6% |
| 2 | -0.39 | 0.33 | -1.78% | 3.17% | 25.2% |
| 5 | -0.28 | 0.57 | -0.79% | 2.24% | 17.8% |
| 10 | -0.29 | 0.54 | -0.75% | 2.00% | 15.9% |
| 20 | -0.45 | 0.09 | -0.89% | 0.87% | 6.9% |
| 40 | -0.70 | -0.28 | -1.26% | 0.56% | 4.4% |
| 60 | -0.74 | -0.36 | -1.34% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.20 | -0.04 | 0.10 | -0.11 | 0.01 | -0.03 | 0.06 | -0.02 | -0.00 | 0.11 | 0.04 | 0.08 | 0.11 | -0.17 | -0.06 | 0.08 | -0.07 | -0.07 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.37 | 0.33 | -0.88 | -1.04 | -2.37 | 0.33 | -0.88 |
| 2015 | 0.15 | -0.52 | -1.73 | -0.12 | -1.38 | -0.52 | -1.73 |
| 2016 | 0.47 | 0.88 | -0.15 | 0.56 | -0.71 | 0.88 | -0.15 |
| 2017 | 0.21 | 0.69 | -0.73 | 0.51 | -0.88 | 0.69 | -0.73 |
| 2018 | 0.26 | 0.14 | -0.91 | 0.49 | -0.58 | 0.14 | -0.91 |
| 2019 | -0.06 | 0.24 | -0.76 | -0.49 | -1.66 | 0.24 | -0.76 |
| 2020 | 0.60 | 1.73 | 1.07 | 0.96 | -0.01 | 1.73 | 1.07 |
| 2021 | -0.07 | 0.73 | -0.21 | 0.66 | -0.47 | 0.73 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.57

- Top 1% of name-days: 57% of the gross P&L (23% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.69% against 1.59%).
- Against the market: long side 0.98% a year (Sharpe 0.42), short side 0.60% (Sharpe 0.27; positive = its names lagged the market); long share 62%. Raw: long 4.20%, short -2.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.10% | -0.06 | 0.16 |
| mid | 73% | 1.15% | 0.78 | 0.17 |
| high | 34% | 0.53% | 0.36 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLK@2004-01-02 | BLK | 0.140% | 8.8% | 807 |
| ABER@2004-01-02 | DDC | -0.119% | -7.5% | 82 |
| UNH@2004-01-02 | UNH | 0.116% | 7.3% | 972 |
| APHA@2018-11-02 | APHA | -0.115% | -7.2% | 48 |
| PLXS@2004-01-02 | PLXS | 0.109% | 6.9% | 1015 |
| HBHC@2004-01-02 | HWC | -0.096% | -6.0% | 880 |
| EGBN@2004-01-02 | EGBN | -0.093% | -5.9% | 891 |
| VET@2013-03-12 | VET | -0.083% | -5.2% | 61 |
| RF@2004-01-02 | RF | 0.081% | 5.1% | 1185 |
| URI@2004-01-02 | URI | 0.080% | 5.1% | 978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-14 | ABER@2004-01-02 | DDC | 0.13035 | -8.5% | -1.1131% | -7.0% |  |
| 2015-10-14 | CPHD@2004-01-02 | CPHD | 0.05112 | -21.6% | -1.1048% | -7.0% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.04661 | 21.1% | -0.9835% | -6.2% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | -0.03471 | 23.1% | -0.8019% | -5.1% |  |
| 2020-04-17 | LLNW@2007-06-08 | LLNW | -0.04293 | -13.6% | 0.5848% | 3.7% |  |
| 2019-10-15 | UNH@2004-01-02 | UNH | 0.06596 | 8.2% | 0.5383% | 3.4% |  |
| 2017-01-17 | AMD@2004-01-02 | AMD | 0.07274 | -7.2% | -0.5225% | -3.3% |  |
| 2021-04-16 | STT@2004-01-02 | STT | -0.07103 | -7.0% | 0.4992% | 3.1% |  |
| 2021-07-16 | RF@2004-01-02 | RF | -0.13172 | -3.6% | 0.4807% | 3.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00890 | -54.0% | -0.4806% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -35% of the gross P&L (23% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 2.45% against 1.82%).
- Against the market: long side -0.46% a year (Sharpe -0.10), short side 2.28% (Sharpe 0.47; positive = its names lagged the market); long share -25%. Raw: long 1.73%, short 0.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.60% | 0.14 | 0.10 |
| mid | 53% | 0.95% | 0.28 | 0.11 |
| high | 14% | 0.26% | 0.08 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| URBN@2004-01-02 | URBN | -0.430% | -23.7% | 49 |
| VRAY@2016-03-31 | VRAY | -0.354% | -19.5% | 8 |
| NMBL@2013-12-13 | NMBL | -0.334% | -18.4% | 17 |
| NVAX@2004-01-02 | NVAX | -0.314% | -17.3% | 13 |
| XONE@2013-02-07 | XONE | 0.307% | 16.9% | 22 |
| MYGN@2004-01-02 | MYGN | -0.297% | -16.3% | 89 |
| CODX@2017-07-12 | CODX | 0.292% | 16.1% | 9 |
| KRNT@2015-04-02 | KRNT | -0.292% | -16.1% | 29 |
| PBYI@2012-10-19 | PBYI | 0.290% | 15.9% | 65 |
| AEOS@2004-01-02 | AEO | 0.268% | 14.7% | 23 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-07 | NMBL@2013-12-13 | NMBL | -0.07571 | 46.3% | -3.5039% | -19.3% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | 0.07593 | 45.1% | 3.4273% | 18.9% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.04306 | 62.5% | -2.6924% | -14.8% |  |
| 2017-05-17 | RRGB@2004-01-02 | RRGB | 0.11166 | 23.1% | 2.5796% | 14.2% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.07418 | 33.8% | -2.5072% | -13.8% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.04534 | -54.0% | -2.4487% | -13.5% |  |
| 2018-05-24 | LXFT@2013-06-26 | LXFT | -0.10016 | -24.4% | 2.4460% | 13.5% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.05014 | 47.2% | -2.3674% | -13.0% |  |
| 2019-03-05 | ADMS@2014-04-10 | ADMS | -0.06903 | -32.8% | 2.2669% | 12.5% |  |
| 2020-05-13 | VREX@2017-01-30 | VREX | -0.06665 | -32.6% | 2.1732% | 12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.38 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **69,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
