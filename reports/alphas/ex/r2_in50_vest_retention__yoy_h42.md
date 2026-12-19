# r2_in50_vest_retention__yoy_h42

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last H sessions minus the same measure 252 sessions earlier; W = 30, H = 42.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 130% / 13% / -131% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 47% |
| event IC (scored names only), mean / t-stat | -0.0026 / -1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.85 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 5.8% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.04 |
| residual Sharpe after momentum and reversal | 0.28 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.02 |
| rank IC x 100 | -0.12 | -0.16 |
| IC t-stat | -1.33 | -1.66 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.14 |
| Sharpe, gross, best-net half-life | 0.13 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.61 |
| best-net half-life | 20 | 20 |
| style R² | 0.18 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.28** | -0.13 | -0.01 | 0.09 |
| unsmoothed (h0) | 0.14 | 0.28 | -0.13 | -0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.04 | -0.13 | 0.05 | 0.01 | -0.03 | -0.38 | 0.09 | -0.07 | -0.08 | 0.10 | 0.07 | 0.10 | 0.03 | -0.13 | 0.18 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.14 | -1.71% | 1.75% | 13.9% |
| 2 | -0.78 | 0.02 | -1.54% | 1.32% | 10.5% |
| 5 | -0.69 | 0.03 | -1.32% | 1.13% | 9.0% |
| 10 | -0.54 | 0.12 | -0.97% | 0.93% | 7.4% |
| 20 | -0.46 | 0.13 | -0.77% | 0.74% | 5.8% |
| 40 | -0.49 | 0.07 | -0.73% | 0.57% | 4.6% |
| 60 | -0.60 | -0.05 | -0.81% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.10 | -0.14 | -0.16 | -0.19 | -0.22 | -0.21 | -0.20 | -0.19 | -0.19 | -0.17 | -0.19 | -0.18 | -0.16 | -0.15 | -0.14 | -0.17 | -0.21 | -0.17 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.47 | 0.45 | 1.47 | 0.45 | 0.36 | -0.40 |
| 2013 | -0.26 | 0.32 | -0.93 | 0.32 | -0.93 | 1.55 | 0.88 |
| 2014 | 0.08 | 1.99 | 0.75 | 1.99 | 0.75 | 1.54 | 0.82 |
| 2015 | -0.21 | -0.06 | -1.05 | -0.06 | -1.05 | 0.33 | -0.31 |
| 2016 | 0.03 | 0.48 | -0.56 | 0.48 | -0.56 | 0.22 | -0.38 |
| 2017 | -0.55 | -1.73 | -2.81 | -1.73 | -2.81 | -1.14 | -1.78 |
| 2018 | -0.32 | 0.23 | -0.71 | 0.23 | -0.71 | 0.33 | -0.23 |
| 2019 | -0.20 | -0.17 | -1.22 | -0.17 | -1.22 | 0.43 | -0.19 |
| 2020 | 0.13 | 0.02 | -0.71 | 0.02 | -0.71 | 0.16 | -0.26 |
| 2021 | -0.06 | -0.74 | -1.62 | -0.74 | -1.62 | -1.89 | -2.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 130% of the gross P&L (13% of the absolute contributions); top 10 names: -131%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.22% against 0.29%).
- Against the market: long side 0.59% a year (Sharpe 0.30), short side -0.32% (Sharpe -0.15; positive = its names lagged the market); long share 215%. Raw: long 8.48%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.01% | 0.01 | 0.21 |
| mid | -36% | -0.11% | -0.08 | 0.31 |
| high | 133% | 0.38% | 0.28 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JDSU@2004-01-02 | VIAV | -0.120% | -41.5% | 2120 |
| UNFI@2004-01-02 | UNFI | -0.115% | -39.8% | 1161 |
| OSTK@2004-01-02 | OSTK | -0.112% | -38.9% | 542 |
| SABR@2014-04-17 | SABR | 0.107% | 36.9% | 855 |
| TRIP@2011-12-21 | TRIP | 0.104% | 36.1% | 863 |
| GDOT@2010-07-22 | GDOT | -0.094% | -32.5% | 1193 |
| SPWRA@2008-09-30 | SPWR | -0.077% | -26.5% | 1057 |
| RNG@2013-09-27 | RNG | -0.071% | -24.7% | 783 |
| MGRC@2004-01-02 | MGRC | 0.071% | 24.6% | 1140 |
| ETSY@2015-04-16 | ETSY | -0.071% | -24.5% | 578 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00883 | -50.7% | 0.4478% | 15.5% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.01037 | 42.6% | 0.4417% | 15.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00603 | -72.0% | -0.4337% | -15.0% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.00946 | 39.2% | 0.3711% | 12.9% |  |
| 2015-11-05 | ENOC@2007-05-18 | ENOC | 0.00861 | -38.6% | -0.3327% | -11.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00360 | 87.7% | 0.3160% | 11.0% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | -0.00740 | -42.2% | 0.3125% | 10.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00600 | -51.9% | 0.3110% | 10.8% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00564 | -55.0% | 0.3102% | 10.8% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00632 | -48.7% | -0.3077% | -10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.24 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **83,435**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
