# r2_in61_gift_family_transfer__wide_nofound

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account of any nature but a charity's (the stock stays in the insider's reported holdings) dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; owners whose stake is worth < 1% of the market cap at E - 1 (not founders).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 205% / 24% / 49% |
| rank IC (1 session ahead), mean | -0.0071 |
| IC information ratio, annualised | -1.36 |
| IC t-stat (Newey-West, 10 lags) | -4.30 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.28 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.06 | 0.69 |
| residual Sharpe after momentum and reversal | 0.98 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.77 |
| rank IC x 100 | -0.71 | -0.20 |
| IC t-stat | -4.30 | -1.81 |
| P&L t-stat, gross, unsmoothed | 3.28 | 2.14 |
| Sharpe, gross, best-net half-life | 1.00 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.40 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **0.98** | 0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.06 | 0.98 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.03 | -0.05 | 0.08 | 0.03 | 0.02 | -0.06 | 0.04 | -0.01 | -0.06 | 0.02 | -0.01 | -0.00 | 0.04 | 0.02 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 1.06 | 0.77% | 0.45% | 3.6% |
| 2 | 0.56 | 1.00 | 0.78% | 0.36% | 2.9% |
| 5 | 0.51 | 0.93 | 0.71% | 0.33% | 2.6% |
| 10 | 0.46 | 0.86 | 0.63% | 0.31% | 2.4% |
| 20 | 0.42 | 0.82 | 0.57% | 0.28% | 2.3% |
| 40 | 0.42 | 0.81 | 0.55% | 0.26% | 2.1% |
| 60 | 0.44 | 0.83 | 0.56% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.71 | -0.72 | -0.73 | -0.73 | -0.74 | -0.75 | -0.74 | -0.75 | -0.73 | -0.72 | -0.73 | -0.74 | -0.75 | -0.76 | -0.77 | -0.77 | -0.78 | -0.78 | -0.79 | -0.80 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.68 | 0.02 | -0.54 | 0.02 | -0.54 | 0.21 | -0.28 |
| 2013 | -0.28 | 0.46 | -0.21 | 0.46 | -0.21 | 0.43 | -0.14 |
| 2014 | -1.29 | 2.78 | 2.20 | 2.78 | 2.20 | 2.82 | 2.31 |
| 2015 | -1.02 | 0.07 | -0.36 | 0.07 | -0.36 | -0.15 | -0.53 |
| 2016 | 0.01 | -0.20 | -0.62 | -0.20 | -0.62 | -0.31 | -0.68 |
| 2017 | -1.18 | 0.96 | 0.43 | 0.96 | 0.43 | 0.89 | 0.43 |
| 2018 | -0.21 | 0.86 | 0.37 | 0.86 | 0.37 | 0.96 | 0.53 |
| 2019 | -0.84 | 1.75 | 1.23 | 1.75 | 1.23 | 1.76 | 1.30 |
| 2020 | -0.95 | 1.97 | 1.51 | 1.97 | 1.51 | 1.67 | 1.27 |
| 2021 | -0.63 | 2.40 | 1.82 | 2.40 | 1.82 | 2.38 | 1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 205% of the gross P&L (24% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.47% against 1.47%).
- Against the market: long side 1.51% a year (Sharpe 0.83), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 103%. Raw: long 9.37%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.57% | 0.63 | 0.18 |
| mid | 9% | 0.14% | 0.15 | 0.28 |
| high | 52% | 0.77% | 0.74 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWLO@2016-06-23 | TWLO | 0.125% | 8.5% | 1133 |
| SCSS@2004-01-02 | SNBR | 0.105% | 7.1% | 2517 |
| W@2014-10-02 | W | 0.103% | 7.0% | 1574 |
| ACAD@2004-05-27 | ACAD | 0.084% | 5.7% | 2245 |
| ENTG@2004-01-02 | ENTG | 0.084% | 5.7% | 2517 |
| FB@2012-05-18 | FB | 0.082% | 5.6% | 2162 |
| MNK@2013-07-01 | MNK | -0.081% | -5.5% | 1302 |
| XLNX@2004-01-02 | XLNX | 0.075% | 5.1% | 2517 |
| FLEX@2004-01-02 | FLEX | 0.075% | 5.1% | 2517 |
| POL@2004-01-02 | AVNT | 0.068% | 4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00543 | 75.0% | 0.4068% | 2.8% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00490 | 79.9% | 0.3917% | 2.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00586 | 57.0% | 0.3340% | 2.3% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.00551 | 60.5% | 0.3332% | 2.3% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00440 | 61.9% | 0.2725% | 1.9% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.00613 | -43.4% | -0.2659% | -1.8% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | 0.00428 | -61.6% | -0.2637% | -1.8% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.00653 | -38.1% | -0.2485% | -1.7% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | 0.00574 | -41.2% | -0.2361% | -1.6% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.00513 | -43.6% | -0.2239% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.90 | -0.63 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **85,577**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
