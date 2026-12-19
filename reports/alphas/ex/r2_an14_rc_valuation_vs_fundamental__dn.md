# r2_an14_rc_valuation_vs_fundamental__dn

Main on downgrades only: -1 with a cut target (F), +1 with a raised target (V), DECAY 42.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.11 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.00 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1992% / 38% / 418% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 9.0% |
| cost-model cost a year | 3.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.07% / 1.02% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.27 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | 0.27 |
| residual Sharpe after momentum and reversal | -0.11 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | 0.24 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 1.85 | 1.71 |
| P&L t-stat, gross, unsmoothed | -0.15 | 0.86 |
| Sharpe, gross, best-net half-life | -0.01 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | 0.03 |
| best-net half-life | 5 | 0 |
| style R² | 0.16 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.01 | **-0.11** | 0.38 | -0.08 | 0.13 |
| unsmoothed (h0) | -0.05 | -0.08 | 0.34 | -0.16 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.12 | 0.00 | 0.07 | -0.03 | -0.08 | 0.34 | 0.06 | 0.15 | 0.13 | -0.17 | -0.18 | -0.15 | -0.10 | 0.11 | 0.16 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.05 | -2.53% | 2.07% | 16.4% |
| 2 | -0.36 | -0.03 | -1.81% | 1.45% | 11.5% |
| 5 | -0.31 | -0.01 | -1.45% | 1.14% | 9.0% |
| 10 | -0.37 | -0.11 | -1.66% | 0.92% | 7.3% |
| 20 | -0.50 | -0.28 | -2.23% | 0.73% | 5.8% |
| 40 | -0.50 | -0.26 | -1.65% | 0.53% | 4.2% |
| 60 | -0.35 | -0.12 | -1.08% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.10 | 0.13 | 0.13 | 0.13 | 0.11 | 0.13 | 0.16 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.17 | 0.14 | 0.12 | 0.15 | 0.15 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.66 | -1.06 | 0.12 | -0.49 | -0.66 | -1.06 |
| 2013 | 0.22 | 0.58 | 0.13 | 0.83 | 0.14 | 0.58 | 0.13 |
| 2014 | -0.05 | 1.20 | 0.81 | 1.51 | 0.89 | 1.20 | 0.81 |
| 2015 | 0.23 | 1.24 | 0.83 | 1.68 | 1.05 | 1.24 | 0.83 |
| 2016 | 0.04 | -1.08 | -1.43 | -0.85 | -1.36 | -1.08 | -1.43 |
| 2017 | -0.19 | -0.75 | -0.91 | -1.84 | -2.27 | -0.75 | -0.91 |
| 2018 | 0.17 | 0.78 | 0.55 | -0.37 | -0.74 | 0.78 | 0.55 |
| 2019 | -0.05 | -0.04 | -0.34 | -0.21 | -0.73 | -0.04 | -0.34 |
| 2020 | 0.29 | -0.19 | -0.45 | -0.38 | -0.75 | -0.19 | -0.45 |
| 2021 | 0.12 | -0.33 | -0.60 | -0.50 | -0.93 | -0.33 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.01

- Top 1% of name-days: 1992% of the gross P&L (38% of the absolute contributions); top 10 names: 418%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.02% against -0.07%).
- Against the market: long side -1.07% a year (Sharpe -0.31), short side 1.02% (Sharpe 0.27; positive = its names lagged the market); long share 2540%. Raw: long 5.98%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1205% | -0.85% | -0.49 | 0.12 |
| mid | 367% | -0.26% | -0.10 | 0.28 |
| high | -1471% | 1.04% | 0.28 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OPK@2007-06-13 | OPK | -0.508% | 719.3% | 45 |
| MNK@2013-07-01 | MNK | 0.453% | -641.9% | 290 |
| CWEI@2004-01-02 |  | -0.386% | 547.2% | 1196 |
| TWTR@2013-11-07 | TWTR | -0.262% | 371.7% | 1441 |
| SOLR@2008-07-24 |  | 0.248% | -351.0% | 167 |
| TLRY@2018-07-19 | TLRY | -0.246% | 349.0% | 440 |
| VRX@2004-01-02 | VRX | 0.245% | -346.8% | 492 |
| GPRO@2014-06-26 | GPRO | 0.165% | -234.1% | 472 |
| MAXR@2017-10-10 | MAXR | -0.151% | 214.4% | 346 |
| LCC@2005-09-27 | AAL | 0.148% | -209.9% | 1846 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.14283 | -35.5% | 5.0711% | -719.1% |  |
| 2017-11-09 | OPK@2007-06-13 | OPK | 0.12830 | -16.0% | -2.0588% | 291.9% |  |
| 2017-11-14 | OPK@2007-06-13 | OPK | 0.16274 | -12.4% | -2.0111% | 285.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02221 | 74.6% | -1.6566% | 234.9% |  |
| 2018-07-27 | TWTR@2013-11-07 | TWTR | 0.06131 | -20.5% | -1.2594% | 178.6% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01467 | 85.8% | -1.2588% | 178.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01301 | -92.8% | 1.2064% | -171.1% | yes |
| 2018-01-24 | ESPR@2013-06-26 | ESPR | 0.10875 | -11.1% | -1.2039% | 170.7% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.02126 | -52.4% | 1.1134% | -157.9% |  |
| 2017-11-09 | MNK@2013-07-01 | MNK | -0.09501 | 11.1% | -1.0557% | 149.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 634% of the gross P&L (14% of the absolute contributions); top 10 names: 194%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.15% against -0.23%).
- Against the market: long side -0.50% a year (Sharpe -0.15), short side 0.31% (Sharpe 0.08; positive = its names lagged the market); long share 258%. Raw: long 6.12%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 357% | -0.83% | -0.42 | 0.12 |
| mid | -203% | 0.47% | 0.18 | 0.27 |
| high | -53% | 0.12% | 0.03 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.296% | 127.4% | 312 |
| SOLR@2008-07-24 |  | 0.290% | -124.6% | 62 |
| TWTR@2013-11-07 | TWTR | -0.273% | 117.2% | 468 |
| CWEI@2004-01-02 | CWEI | -0.273% | 117.1% | 169 |
| VRX@2004-01-02 | VRX | 0.271% | -116.5% | 245 |
| LPI@2011-12-15 | LPI | 0.212% | -91.2% | 207 |
| OMER@2009-10-08 | OMER | -0.203% | 87.2% | 32 |
| GPRO@2014-06-26 | GPRO | 0.195% | -83.8% | 148 |
| MAXR@2017-10-10 | MAXR | -0.193% | 82.9% | 126 |
| URBN@2004-01-02 | URBN | -0.182% | 78.1% | 481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01732 | -92.8% | 1.6067% | -69.1% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01497 | 85.8% | -1.2850% | 55.3% |  |
| 2018-07-27 | TWTR@2013-11-07 | TWTR | 0.05977 | -20.5% | -1.2277% | 52.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01521 | 74.6% | -1.1348% | 48.8% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02048 | -51.5% | 1.0537% | -45.3% |  |
| 2012-02-06 | RAH@2004-01-02 | RAH | 0.06754 | -15.3% | -1.0364% | 44.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00787 | 130.4% | -1.0266% | 44.2% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.02876 | 35.6% | -1.0252% | 44.1% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.02521 | 39.7% | 1.0016% | -43.1% |  |
| 2020-12-16 | TLRY@2018-07-19 | TLRY | -0.05097 | 18.6% | -0.9456% | 40.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.19 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **89,497**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
