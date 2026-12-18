# r2_fs78_opinc_reclass_shift__down_w126

Downward leg only, events of the last 126 sessions.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 269% / 46% / 82% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0176 / 1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 2.0% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.40 |
| residual Sharpe after momentum and reversal | 0.49 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.62 |
| rank IC x 100 | -0.01 | 0.15 |
| IC t-stat | -0.05 | 0.60 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.28 |
| Sharpe, gross, best-net half-life | 0.52 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.49** | 0.00 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.41 | 0.35 | 0.01 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | -0.05 | -0.01 | 0.01 | 0.02 | 0.03 | -0.01 | -0.05 | 0.01 | 0.03 | 0.07 | 0.11 | 0.08 | -0.07 | 0.03 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.41 | 0.64% | 0.40% | 3.2% |
| 2 | 0.28 | 0.44 | 0.82% | 0.34% | 2.7% |
| 5 | 0.27 | 0.41 | 0.80% | 0.28% | 2.2% |
| 10 | 0.26 | 0.39 | 0.78% | 0.26% | 2.0% |
| 20 | 0.27 | 0.40 | 0.82% | 0.25% | 2.0% |
| 40 | 0.24 | 0.37 | 0.71% | 0.25% | 2.0% |
| 60 | 0.38 | 0.52 | 1.16% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.04 | 0.02 | 0.10 | 0.14 | 0.03 | -0.04 | -0.06 | 0.01 | 0.01 | 0.04 | 0.02 | 0.12 | 0.06 | 0.14 | 0.13 | 0.16 | 0.17 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.56 | 0.39 | 0.15 | 0.71 | 0.43 | 0.39 | 0.15 |
| 2014 | -0.11 | 0.29 | 0.09 | 1.03 | 0.71 | 0.29 | 0.09 |
| 2015 | -0.48 | -0.03 | -0.21 | 0.46 | 0.23 | -0.03 | -0.21 |
| 2016 | -0.69 | 1.48 | 1.32 | 0.38 | 0.13 | 1.48 | 1.32 |
| 2017 | -0.17 | 1.86 | 1.67 | 1.98 | 1.69 | 1.86 | 1.67 |
| 2018 | -0.09 | 0.85 | 0.67 | -0.45 | -0.63 | 0.85 | 0.67 |
| 2019 | -0.72 | 1.69 | 1.58 | 1.43 | 1.36 | 1.69 | 1.58 |
| 2020 | 1.99 | -0.78 | -0.90 | -0.81 | -0.92 | -0.78 | -0.90 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: 269% of the gross P&L (46% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.67% against 1.59%).
- Against the market: long side 1.34% a year (Sharpe 0.41), short side 0.25% (Sharpe 0.17; positive = its names lagged the market); long share 84%. Raw: long 5.44%, short -3.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.15% | 0.54 | 0.23 |
| mid | 22% | 0.34% | 0.17 | 0.21 |
| high | 6% | 0.10% | 0.05 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DGI@2009-05-14 |  | 0.353% | 22.2% | 1172 |
| DAR@2004-01-02 | DAR | 0.345% | 21.8% | 1744 |
| VVI@2004-01-02 | VVI | 0.333% | 21.0% | 1737 |
| SGMS@2004-01-02 | SGMS | 0.329% | 20.8% | 1744 |
| DVN@2004-01-02 | DVN | -0.301% | -19.0% | 1246 |
| PANL@2004-01-02 | OLED | 0.269% | 17.0% | 1744 |
| REZI@2018-10-29 | REZI | -0.268% | -16.9% | 99 |
| VOG@2011-03-01 | EOX | -0.264% | -16.7% | 108 |
| REGI@2012-01-19 | REGI | 0.250% | 15.8% | 1616 |
| BEAT@2008-03-19 | BEAT | 0.248% | 15.7% | 741 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.03695 | 37.0% | 1.3682% | 8.6% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.04315 | 31.1% | 1.3397% | 8.5% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | 0.04196 | 27.5% | 1.1544% | 7.3% |  |
| 2020-03-18 | COHU@2004-01-02 | COHU | 0.03977 | -25.5% | -1.0151% | -6.4% |  |
| 2017-05-18 | LJPC@2004-01-02 | LJPC | 0.03715 | 23.9% | 0.8870% | 5.6% |  |
| 2020-10-29 | COHU@2004-01-02 | COHU | 0.04372 | 20.2% | 0.8820% | 5.6% |  |
| 2020-04-06 | COHU@2004-01-02 | COHU | 0.04381 | 19.8% | 0.8691% | 5.5% |  |
| 2020-03-18 | PDX@2004-01-02 | MD | 0.03887 | -22.2% | -0.8625% | -5.4% |  |
| 2016-11-30 | NBR@2004-01-02 | NBR | 0.03764 | 22.2% | 0.8375% | 5.3% |  |
| 2020-03-25 | PDX@2004-01-02 | MD | 0.03828 | 21.7% | 0.8300% | 5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: 347% of the gross P&L (50% of the absolute contributions); top 10 names: 112%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.25% against 1.15%).
- Against the market: long side 1.11% a year (Sharpe 0.37), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 4.76%, short -3.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 1.18% | 0.64 | 0.15 |
| mid | 23% | 0.26% | 0.14 | 0.16 |
| high | -25% | -0.29% | -0.16 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KITE@2014-06-20 |  | 0.324% | 28.0% | 388 |
| REZI@2018-10-29 | REZI | -0.294% | -25.4% | 86 |
| WPXw@2011-12-12 | WPX | -0.260% | -22.5% | 1191 |
| BEAT@2008-03-19 | BEAT | 0.256% | 22.1% | 475 |
| NBR@2004-01-02 | NBR | 0.246% | 21.3% | 1114 |
| DGI@2009-05-14 |  | 0.235% | 20.3% | 914 |
| RDYN@2006-06-28 | CSII | 0.209% | 18.1% | 679 |
| MYGN@2004-01-02 | MYGN | 0.195% | 16.9% | 1227 |
| CSRA@2015-11-30 |  | 0.194% | 16.8% | 322 |
| RATE@2011-06-17 |  | 0.187% | 16.2% | 928 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.03699 | -45.8% | -1.6960% | -14.7% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.03725 | 37.4% | 1.3947% | 12.1% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | 0.03694 | 36.0% | 1.3281% | 11.5% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.04272 | 31.1% | 1.3266% | 11.5% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | 0.04772 | 27.5% | 1.3129% | 11.4% |  |
| 2020-03-24 | JBLU@2004-01-02 | JBLU | 0.03350 | 37.0% | 1.2404% | 10.8% |  |
| 2020-03-18 | AQUA@2017-11-02 | AQUA | 0.03819 | -28.9% | -1.1036% | -9.6% |  |
| 2016-11-30 | NBR@2004-01-02 | NBR | 0.04686 | 22.2% | 1.0425% | 9.0% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.03726 | -27.5% | -1.0243% | -8.9% |  |
| 2014-11-28 | TPLM@2010-11-05 | TPLM | 0.03971 | -25.6% | -1.0173% | -8.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.32 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **40,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
