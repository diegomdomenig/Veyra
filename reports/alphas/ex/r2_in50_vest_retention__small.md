# r2_in50_vest_retention__small

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 30, H = 126; traded in the less liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.02 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.08 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -247% / 17% / 173% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.51 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 26% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.78 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -1.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.23 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.25 | -0.40 |
| residual Sharpe after momentum and reversal | 0.02 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.27 |
| rank IC x 100 | -0.02 | -0.02 |
| IC t-stat | -0.51 | -0.53 |
| P&L t-stat, gross, unsmoothed | -0.78 | -1.26 |
| Sharpe, gross, best-net half-life | -0.07 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.52 |
| best-net half-life | 20 | 20 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.06 | **0.02** | -0.11 | 0.01 | 0.05 |
| unsmoothed (h0) | -0.25 | -0.21 | -0.11 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.06 | 0.01 | -0.05 | 0.07 | 0.01 | -0.22 | -0.03 | -0.06 | -0.06 | 0.09 | 0.06 | 0.09 | -0.02 | -0.03 | 0.08 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.25 | -1.63% | 0.84% | 6.6% |
| 2 | -0.56 | -0.16 | -1.20% | 0.60% | 4.8% |
| 5 | -0.45 | -0.09 | -0.94% | 0.51% | 4.1% |
| 10 | -0.39 | -0.06 | -0.82% | 0.45% | 3.6% |
| 20 | -0.38 | -0.07 | -0.77% | 0.39% | 3.1% |
| 40 | -0.43 | -0.13 | -0.85% | 0.34% | 2.7% |
| 60 | -0.46 | -0.17 | -0.89% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.00 | -0.01 | 0.01 | 0.03 | 0.05 | 0.05 | 0.05 | 0.04 | 0.02 | 0.03 | 0.02 | 0.03 | 0.02 | 0.02 | 0.05 | 0.06 | 0.05 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -0.01 | -0.35 | 0.31 | -0.21 | -0.22 | -0.55 |
| 2013 | -0.02 | -0.21 | -0.57 | -0.49 | -1.02 | -0.11 | -0.45 |
| 2014 | -0.09 | 0.26 | -0.15 | -0.04 | -0.68 | 0.33 | -0.05 |
| 2015 | 0.09 | -0.06 | -0.40 | -0.14 | -0.65 | -0.29 | -0.62 |
| 2016 | 0.15 | 2.18 | 1.86 | 1.86 | 1.35 | 1.89 | 1.59 |
| 2017 | -0.21 | -2.22 | -2.55 | -2.01 | -2.50 | -2.19 | -2.51 |
| 2018 | -0.16 | 0.29 | -0.07 | -0.14 | -0.67 | 0.54 | 0.21 |
| 2019 | 0.08 | -0.01 | -0.34 | -0.21 | -0.71 | -0.02 | -0.34 |
| 2020 | 0.02 | 0.71 | 0.41 | 0.17 | -0.23 | 1.01 | 0.74 |
| 2021 | -0.10 | -1.85 | -2.19 | -1.93 | -2.42 | -2.06 | -2.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.06

- Top 1% of name-days: -247% of the gross P&L (17% of the absolute contributions); top 10 names: 173%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.16% against -0.12%).
- Against the market: long side 0.91% a year (Sharpe 0.37), short side -1.04% (Sharpe -0.44; positive = its names lagged the market); long share -706%. Raw: long 8.80%, short -8.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 555% | -0.66% | -0.39 | 0.60 |
| mid | -471% | 0.56% | 0.41 | 0.40 |
| high | 16% | -0.02% | -0.50 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INFN@2007-06-07 | INFN | -0.118% | 99.6% | 1883 |
| PNFP@2004-01-02 | PNFP | 0.107% | -90.9% | 2231 |
| CNMD@2004-01-02 | CNMD | -0.100% | 85.0% | 2517 |
| CENTA@2007-02-06 | CENTA | -0.090% | 76.1% | 1844 |
| CMN@2004-01-02 |  | 0.083% | -70.4% | 2390 |
| MSA@2004-01-02 | MSA | -0.082% | 69.0% | 2517 |
| CCXI@2012-02-08 | CCXI | -0.080% | 68.1% | 464 |
| SGMS@2004-01-02 | SGMS | -0.078% | 65.9% | 2517 |
| NXTM@2005-10-27 |  | 0.078% | -65.6% | 1735 |
| PMC@2007-08-01 |  | 0.076% | -64.1% | 1428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00655 | 82.2% | 0.5387% | -45.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00584 | -89.9% | -0.5245% | 44.4% | yes |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00676 | 65.0% | 0.4391% | -37.2% |  |
| 2012-03-01 | PEGA@2004-01-02 | PEGA | -0.01090 | 31.0% | -0.3377% | 28.6% |  |
| 2012-05-02 | SMSC@2004-01-02 | SMSC | -0.00782 | 38.8% | -0.3037% | 25.7% |  |
| 2016-01-28 | OSIS@2004-01-02 | OSIS | -0.00953 | -31.8% | 0.3030% | -25.7% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00477 | -61.9% | -0.2958% | 25.0% |  |
| 2014-12-17 | DRIV@2004-01-02 | DRIV | -0.00639 | 42.8% | -0.2735% | 23.2% |  |
| 2015-01-08 | RGEN@2004-01-02 | RGEN | -0.01100 | 23.1% | -0.2541% | 21.5% |  |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | 0.00580 | -43.0% | -0.2496% | 21.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 7% of the gross P&L (11% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.58% against -0.54%).
- Against the market: long side 0.86% a year (Sharpe 0.35), short side -1.42% (Sharpe -0.59; positive = its names lagged the market); long share -155%. Raw: long 8.76%, short -9.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | -0.67% | -0.39 | 0.60 |
| mid | -22% | 0.12% | 0.08 | 0.40 |
| high | -0% | 0.00% | 0.25 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PNFP@2004-01-02 | PNFP | 0.128% | -23.6% | 2009 |
| INFN@2007-06-07 | INFN | -0.119% | 21.8% | 1398 |
| UCTT@2004-03-25 | UCTT | -0.108% | 19.9% | 1090 |
| CENTA@2007-02-06 | CENTA | -0.099% | 18.2% | 1532 |
| CNMD@2004-01-02 | CNMD | -0.094% | 17.2% | 2304 |
| SGMS@2004-01-02 | SGMS | -0.092% | 16.9% | 1657 |
| NXTM@2005-10-27 | NXTM | 0.082% | -15.0% | 1121 |
| BLKB@2004-07-22 | BLKB | -0.081% | 14.9% | 2147 |
| HEES@2006-01-31 | HEES | 0.081% | -14.9% | 1797 |
| CMN@2004-01-02 | CMD | 0.077% | -14.1% | 2193 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00633 | -89.9% | -0.5692% | 10.5% | yes |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00667 | 82.2% | 0.5482% | -10.1% |  |
| 2018-12-24 | MB@2015-06-19 | MB | 0.00628 | 65.0% | 0.4082% | -7.5% |  |
| 2012-03-01 | PEGA@2004-01-02 | PEGA | -0.00980 | 31.0% | -0.3035% | 5.6% |  |
| 2016-01-28 | OSIS@2004-01-02 | OSIS | -0.00930 | -31.8% | 0.2955% | -5.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00451 | -61.9% | -0.2792% | 5.1% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00609 | -44.4% | 0.2703% | -5.0% |  |
| 2012-05-02 | SMSC@2004-01-02 | SMSC | -0.00690 | 38.8% | -0.2680% | 4.9% |  |
| 2015-10-29 | LOCK@2012-10-03 | LOCK | -0.00606 | 43.9% | -0.2658% | 4.9% |  |
| 2013-12-09 | OSIS@2004-01-02 | OSIS | 0.00962 | -26.8% | -0.2581% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.02 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **83,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
