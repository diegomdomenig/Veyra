# r2_in50_vest_retention__yoy3

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last H sessions minus the same measure averaged over 252, 504 and 756 sessions earlier (at least two; the firm's seasonal norm); W = 30, H = 63.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 1% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.21 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 29% |
| event IC (scored names only), mean / t-stat | -0.0019 / -1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.95 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.20 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.24 | 0.15 |
| residual Sharpe after momentum and reversal | 0.37 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.16 |
| rank IC x 100 | -0.10 | -0.17 |
| IC t-stat | -1.21 | -1.93 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.50 |
| Sharpe, gross, best-net half-life | 0.22 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.29 |
| best-net half-life | 20 | 40 |
| style R² | 0.17 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.37** | -0.13 | 0.02 | 0.13 |
| unsmoothed (h0) | 0.24 | 0.37 | -0.13 | 0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.03 | -0.07 | 0.02 | 0.05 | 0.04 | -0.39 | 0.01 | -0.11 | -0.11 | 0.12 | 0.09 | 0.11 | 0.04 | -0.12 | 0.17 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.24 | -1.16% | 1.32% | 10.5% |
| 2 | -0.53 | 0.22 | -0.86% | 0.97% | 7.7% |
| 5 | -0.48 | 0.20 | -0.77% | 0.85% | 6.7% |
| 10 | -0.50 | 0.14 | -0.78% | 0.75% | 5.9% |
| 20 | -0.37 | 0.22 | -0.56% | 0.63% | 5.0% |
| 40 | -0.39 | 0.17 | -0.52% | 0.50% | 4.0% |
| 60 | -0.61 | -0.08 | -0.80% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.06 | -0.07 | -0.09 | -0.09 | -0.10 | -0.11 | -0.11 | -0.11 | -0.13 | -0.12 | -0.12 | -0.12 | -0.13 | -0.16 | -0.18 | -0.18 | -0.19 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 0.48 | -0.47 | 0.48 | -0.47 | -0.93 | -1.58 |
| 2013 | 0.09 | 2.25 | 1.17 | 2.25 | 1.17 | 2.37 | 1.69 |
| 2014 | -0.23 | 0.80 | -0.33 | 0.80 | -0.33 | 1.14 | 0.47 |
| 2015 | 0.23 | 0.90 | -0.11 | 0.90 | -0.11 | 1.11 | 0.43 |
| 2016 | 0.33 | 1.57 | 0.58 | 1.57 | 0.58 | 1.39 | 0.78 |
| 2017 | -0.06 | 0.16 | -0.83 | 0.16 | -0.83 | 0.44 | -0.20 |
| 2018 | -0.54 | -0.94 | -1.86 | -0.94 | -1.86 | -1.01 | -1.58 |
| 2019 | -0.16 | -0.02 | -1.11 | -0.02 | -1.11 | 1.25 | 0.58 |
| 2020 | -0.42 | -0.78 | -1.45 | -0.78 | -1.45 | -0.43 | -0.86 |
| 2021 | -0.05 | -1.07 | -1.95 | -1.07 | -1.95 | -2.04 | -2.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.32% against 0.41%).
- Against the market: long side 0.41% a year (Sharpe 0.26), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 97%. Raw: long 8.27%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.04% | -0.05 | 0.21 |
| mid | 25% | 0.10% | 0.10 | 0.30 |
| high | 85% | 0.34% | 0.30 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UCTT@2004-03-25 | UCTT | -0.082% | -20.1% | 760 |
| ARIA@2004-01-02 |  | 0.080% | 19.6% | 560 |
| CMN@2004-01-02 |  | 0.073% | 18.0% | 1816 |
| LSCC@2004-01-02 | LSCC | -0.072% | -17.7% | 1443 |
| SOLR@2008-07-24 |  | 0.070% | 17.2% | 452 |
| TSLA@2010-06-29 | TSLA | -0.069% | -16.9% | 812 |
| HBAN@2004-01-02 | HBAN | 0.068% | 16.7% | 1666 |
| OAS@2010-06-17 | OAS | -0.063% | -15.6% | 759 |
| FSLR@2006-11-17 | FSLR | 0.061% | 15.0% | 1707 |
| SGMS@2004-01-02 | SGMS | -0.061% | -14.9% | 2274 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00732 | -66.0% | 0.4833% | 11.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00372 | -92.8% | 0.3452% | 8.5% | yes |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00355 | 82.2% | 0.2921% | 7.2% |  |
| 2012-10-04 | NUVA@2004-05-13 | NUVA | 0.00831 | -32.8% | -0.2728% | -6.7% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00589 | 42.6% | 0.2508% | 6.2% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.00683 | -36.5% | -0.2492% | -6.2% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | 0.00417 | -58.7% | -0.2450% | -6.0% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | -0.00593 | -35.7% | 0.2118% | 5.2% |  |
| 2021-12-10 | EVBG@2016-09-16 | EVBG | 0.00446 | -45.4% | -0.2026% | -5.0% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | -0.00438 | -45.3% | 0.1988% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.23 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **82,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
