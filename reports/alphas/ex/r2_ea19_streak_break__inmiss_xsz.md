# r2_ea19_streak_break__inmiss_xsz

EA19 among misses only (see __inmiss), less its cross-sectional fit on the misses' SZ (clipped at +-3): the break beyond a same-sized miss; held 42 sessions.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.06 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.02 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3803% / 19% / 973% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / 0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.28 | -0.31 |
| residual Sharpe after momentum and reversal | -0.06 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.10 |
| rank IC x 100 | 0.03 | 0.01 |
| IC t-stat | 0.62 | 0.18 |
| P&L t-stat, gross, unsmoothed | -0.83 | -0.92 |
| Sharpe, gross, best-net half-life | 0.01 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.01 | **-0.06** | 0.08 | -0.00 | 0.04 |
| unsmoothed (h0) | -0.28 | -0.34 | 0.07 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | 0.17 | 0.00 | -0.02 | -0.01 | 0.23 | -0.01 | 0.16 | -0.06 | -0.14 | -0.13 | -0.21 | -0.11 | 0.02 | 0.10 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | -0.28 | -3.61% | 2.56% | 20.3% |
| 2 | -0.80 | -0.11 | -2.04% | 1.54% | 12.2% |
| 5 | -0.82 | -0.29 | -1.80% | 0.96% | 7.6% |
| 10 | -0.69 | -0.25 | -1.41% | 0.67% | 5.3% |
| 20 | -0.51 | -0.14 | -1.00% | 0.51% | 4.1% |
| 40 | -0.38 | -0.04 | -0.69% | 0.41% | 3.2% |
| 60 | -0.32 | 0.01 | -0.56% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.07 | 0.06 | 0.07 | 0.07 | 0.08 | 0.07 | 0.03 | 0.02 | 0.04 | 0.07 | 0.08 | 0.06 | 0.03 | -0.00 | -0.02 | -0.01 | 0.05 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.13 | -0.85 | -1.26 | -0.27 | -1.21 | -0.85 | -1.26 |
| 2014 | 0.22 | -1.42 | -1.83 | 0.16 | -1.28 | -1.42 | -1.83 |
| 2015 | 0.22 | -0.08 | -0.45 | -0.02 | -1.05 | -0.08 | -0.45 |
| 2016 | -0.06 | -0.02 | -0.45 | -1.12 | -2.23 | -0.02 | -0.45 |
| 2017 | 0.01 | 0.34 | -0.00 | 0.98 | 0.06 | 0.34 | -0.00 |
| 2018 | 0.13 | 0.11 | -0.22 | 0.29 | -0.88 | 0.11 | -0.22 |
| 2019 | 0.22 | 0.45 | 0.06 | 0.41 | -0.73 | 0.45 | 0.06 |
| 2020 | -0.26 | 1.81 | 1.49 | -0.29 | -1.24 | 1.81 | 1.49 |
| 2021 | -0.13 | -1.09 | -1.38 | -2.17 | -2.87 | -1.09 | -1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.01

- Top 1% of name-days: -3803% of the gross P&L (19% of the absolute contributions); top 10 names: 973%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against 0.02%).
- Against the market: long side -0.35% a year (Sharpe -0.21), short side 0.36% (Sharpe 0.24; positive = its names lagged the market); long share -6203%. Raw: long 5.91%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -78% | -0.01% | -0.01 | 0.31 |
| mid | 1187% | 0.20% | 0.17 | 0.30 |
| high | -1009% | -0.17% | -0.21 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PACB@2010-10-27 | PACB | 0.138% | 823.0% | 566 |
| TGTX@2013-05-30 | TGTX | -0.082% | -489.6% | 1448 |
| IMGN@2004-01-02 | IMGN | -0.078% | -463.4% | 860 |
| SOLR@2008-07-24 |  | -0.071% | -423.8% | 250 |
| ARRY@2004-01-02 |  | 0.069% | 407.9% | 815 |
| SGMS@2004-01-02 | SGMS | 0.068% | 403.2% | 2161 |
| XONE@2013-02-07 |  | 0.066% | 392.1% | 1163 |
| MCRB@2015-06-26 | MCRB | -0.064% | -383.4% | 705 |
| SGRY@2015-10-01 | SGRY | 0.062% | 366.4% | 461 |
| NKTR@2004-01-02 | NKTR | 0.057% | 341.1% | 2161 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00457 | 168.1% | 0.7685% | 457.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00717 | 87.3% | 0.6261% | 372.7% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00850 | -63.6% | -0.5407% | -321.8% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00879 | 47.5% | 0.4172% | 248.3% |  |
| 2020-04-08 | SGRY@2015-10-01 | SGRY | 0.00941 | 39.1% | 0.3683% | 219.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00369 | 96.0% | 0.3545% | 211.0% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.00835 | -39.7% | 0.3314% | 197.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00384 | -82.8% | 0.3178% | 189.2% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00274 | 112.4% | 0.3077% | 183.1% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00441 | 68.1% | -0.3004% | -178.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 98% of the gross P&L (16% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -0.90% against -0.84%).
- Against the market: long side -0.67% a year (Sharpe -0.23), short side -0.18% (Sharpe -0.06; positive = its names lagged the market); long share 79%. Raw: long 5.59%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | -0.74% | -0.36 | 0.31 |
| mid | 45% | -0.38% | -0.19 | 0.30 |
| high | -34% | 0.29% | 0.18 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | -0.128% | 15.3% | 321 |
| ARVN@2018-09-27 | ARVN | 0.126% | -15.1% | 281 |
| WATT@2014-03-28 | WATT | 0.104% | -12.5% | 294 |
| CSTM@2013-05-23 | CSTM | -0.103% | 12.3% | 497 |
| ZGNX@2010-11-23 | ZGNX | 0.102% | -12.2% | 455 |
| FATE@2013-10-01 | FATE | -0.100% | 12.0% | 442 |
| GBX@2004-01-02 | GBX | 0.100% | -11.9% | 581 |
| PBF@2012-12-13 | PBF | -0.099% | 11.8% | 662 |
| AERI@2013-10-25 | AERI | -0.091% | 10.9% | 791 |
| BLNK@2018-02-14 | BLNK | 0.087% | -10.4% | 222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-22 | GLNG@2004-01-02 | GLNG | 0.02509 | 50.7% | 1.2715% | -15.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00595 | 172.2% | 1.0249% | -12.3% |  |
| 2021-01-26 | FCEL@2004-01-02 | FCEL | 0.04722 | 19.9% | 0.9393% | -11.2% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | -0.05447 | -16.7% | 0.9108% | -10.9% |  |
| 2020-10-16 | PLCE@2004-01-02 | PLCE | -0.10408 | -8.5% | 0.8864% | -10.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00488 | 168.1% | 0.8197% | -9.8% |  |
| 2021-07-21 | SBLK@2007-12-03 | SBLK | 0.11678 | 6.4% | 0.7521% | -9.0% |  |
| 2014-10-20 | KMRT@2004-01-02 | SHLD | -0.02927 | 23.1% | -0.6747% | 8.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00672 | 95.1% | 0.6391% | -7.7% |  |
| 2017-01-20 | RAD@2004-01-02 | RAD | 0.04752 | -13.3% | -0.6299% | 7.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.02 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **49,366**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
