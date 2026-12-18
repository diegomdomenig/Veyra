# r2_ow1_skill_trade_follow__low

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); control: only filers with sk <= 0.2.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.03 / -0.52 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.01 / -0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -216% / 19% / -239% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.54 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0014 / -2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.51 | -0.33 |
| residual Sharpe after momentum and reversal | -0.03 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.20 |
| rank IC x 100 | -0.14 | -0.13 |
| IC t-stat | -2.54 | -2.16 |
| P&L t-stat, gross, unsmoothed | -1.64 | -1.07 |
| Sharpe, gross, best-net half-life | -0.08 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.08 | **-0.03** | -0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.51 | -0.52 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.02 | 0.09 | 0.04 | -0.06 | 0.04 | 0.00 | 0.08 | 0.16 | -0.04 | -0.02 | -0.06 | -0.17 | -0.07 | 0.12 | 0.08 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.51 | -1.94% | 0.83% | 6.6% |
| 2 | -1.04 | -0.50 | -1.73% | 0.66% | 5.2% |
| 5 | -0.93 | -0.43 | -1.54% | 0.57% | 4.5% |
| 10 | -0.78 | -0.32 | -1.30% | 0.51% | 4.0% |
| 20 | -0.63 | -0.21 | -1.05% | 0.45% | 3.6% |
| 40 | -0.49 | -0.10 | -0.82% | 0.40% | 3.2% |
| 60 | -0.45 | -0.08 | -0.77% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.13 | -0.13 | -0.14 | -0.13 | -0.13 | -0.13 | -0.14 | -0.14 | -0.14 | -0.13 | -0.12 | -0.12 | -0.11 | -0.09 | -0.06 | -0.05 | -0.05 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.30 | -0.72 | 0.08 | -0.71 | -0.30 | -0.72 |
| 2013 | -0.25 | -1.84 | -2.24 | -2.49 | -3.30 | -1.84 | -2.24 |
| 2014 | -0.16 | -0.80 | -1.31 | -1.12 | -1.93 | -0.80 | -1.31 |
| 2015 | -0.22 | -0.40 | -0.82 | 0.11 | -0.62 | -0.40 | -0.82 |
| 2016 | 0.04 | -1.36 | -1.74 | -0.37 | -0.98 | -1.36 | -1.74 |
| 2017 | 0.04 | 1.97 | 1.56 | 1.33 | 0.68 | 1.97 | 1.56 |
| 2018 | -0.06 | 2.33 | 1.94 | -0.14 | -0.78 | 2.33 | 1.94 |
| 2019 | 0.00 | 1.48 | 1.13 | 0.49 | -0.13 | 1.48 | 1.13 |
| 2020 | -0.14 | -0.38 | -0.68 | -0.93 | -1.47 | -0.38 | -0.68 |
| 2021 | -0.77 | -1.19 | -1.50 | -1.98 | -2.53 | -1.19 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.08

- Top 1% of name-days: -216% of the gross P&L (19% of the absolute contributions); top 10 names: -239%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against -0.14%).
- Against the market: long side -0.17% a year (Sharpe -0.09), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 193%. Raw: long 7.65%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -62% | 0.09% | 0.08 | 0.34 |
| mid | 3% | -0.00% | -0.00 | 0.37 |
| high | 159% | -0.23% | -0.28 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPAC@2015-10-29 | PRPL | 0.070% | -48.2% | 442 |
| GME@2004-01-02 | GME | -0.065% | 45.1% | 2285 |
| IMMU@2004-01-02 |  | 0.062% | -42.9% | 926 |
| STRP@2013-08-01 |  | 0.061% | -42.4% | 565 |
| MNK@2013-07-01 | MNK | 0.061% | -42.2% | 1302 |
| PLAY@2014-10-10 | PLAY | 0.057% | -39.3% | 1574 |
| SNTA@2007-02-06 | MDGL | 0.054% | -37.3% | 1319 |
| TWOU@2014-03-28 | TWOU | -0.051% | 35.5% | 1595 |
| PRTA@2012-12-21 | PRTA | 0.051% | -35.0% | 1911 |
| LTD@2004-01-02 |  | 0.047% | -32.7% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00348 | 145.0% | 0.5051% | -35.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00522 | 85.8% | 0.4476% | -31.0% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00471 | -91.8% | -0.4324% | 30.0% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00195 | 151.2% | 0.2944% | -20.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00257 | 114.4% | -0.2944% | 20.4% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | -0.00448 | -63.6% | 0.2852% | -19.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00180 | 146.0% | -0.2634% | 18.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00423 | 61.9% | 0.2618% | -18.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00251 | 101.1% | 0.2536% | -17.6% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00331 | 72.4% | -0.2394% | 16.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.51

- Top 1% of name-days: 11% of the gross P&L (19% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe -0.43 (return a year -0.69% against -0.86%).
- Against the market: long side -0.34% a year (Sharpe -0.20), short side -0.48% (Sharpe -0.30; positive = its names lagged the market); long share 42%. Raw: long 7.48%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | 0.04% | 0.04 | 0.33 |
| mid | 63% | -0.54% | -0.51 | 0.37 |
| high | 42% | -0.36% | -0.42 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.075% | 8.8% | 985 |
| GME@2004-01-02 | GME | -0.066% | 7.7% | 2285 |
| PRTA@2012-12-21 | PRTA | 0.065% | -7.6% | 1911 |
| CSIQ@2006-11-09 | CSIQ | 0.060% | -7.0% | 2142 |
| GPAC@2015-10-29 | PRPL | 0.058% | -6.8% | 442 |
| IMMU@2004-01-02 |  | 0.057% | -6.6% | 926 |
| MGNX@2013-10-10 | MGNX | -0.054% | 6.4% | 1742 |
| AM@2014-11-05 | AM | -0.054% | 6.3% | 589 |
| TWOU@2014-03-28 | TWOU | -0.047% | 5.5% | 1595 |
| TPX@2004-01-02 | TPX | -0.047% | 5.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00205 | 230.9% | -0.4740% | 5.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00294 | 114.4% | -0.3367% | 3.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00275 | 112.4% | -0.3095% | 3.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00274 | 103.9% | -0.2853% | 3.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00315 | 85.8% | 0.2699% | -3.2% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00293 | -91.8% | -0.2693% | 3.2% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00274 | -85.4% | -0.2340% | 2.7% | yes |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00281 | 76.2% | 0.2139% | -2.5% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00273 | -72.3% | -0.1973% | 2.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00229 | 84.2% | 0.1932% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.24 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **16,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
