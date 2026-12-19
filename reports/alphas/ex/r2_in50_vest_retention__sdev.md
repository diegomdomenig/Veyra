# r2_in50_vest_retention__sdev

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean, over the vests usable in the last H sessions, of kept minus the kept of the same owner's vest nearest to d - 365 days (within 30 days); W = 30, H = 63.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 133% / 13% / 5% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 7.8% |
| cost-model cost a year | 2.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.09 |
| residual Sharpe after momentum and reversal | 0.44 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.04 |
| rank IC x 100 | -0.05 | -0.11 |
| IC t-stat | -0.58 | -1.20 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.30 |
| Sharpe, gross, best-net half-life | 0.22 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.52 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.44** | -0.15 | -0.03 | 0.14 |
| unsmoothed (h0) | 0.22 | 0.44 | -0.15 | -0.03 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | -0.08 | -0.00 | 0.03 | -0.01 | -0.34 | 0.09 | -0.05 | -0.08 | 0.08 | 0.05 | 0.08 | 0.03 | -0.07 | 0.14 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.22 | -0.82% | 0.98% | 7.8% |
| 2 | -0.50 | 0.10 | -0.90% | 0.82% | 6.5% |
| 5 | -0.55 | 0.02 | -0.97% | 0.75% | 6.0% |
| 10 | -0.55 | 0.00 | -0.94% | 0.69% | 5.5% |
| 20 | -0.47 | 0.07 | -0.75% | 0.61% | 4.9% |
| 40 | -0.61 | -0.09 | -0.89% | 0.50% | 4.0% |
| 60 | -0.72 | -0.21 | -0.98% | 0.43% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.05 | -0.08 | -0.12 | -0.11 | -0.09 | -0.08 | -0.12 | -0.13 | -0.13 | -0.14 | -0.14 | -0.12 | -0.12 | -0.15 | -0.11 | -0.13 | -0.13 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.67 | 0.99 | 1.67 | 0.99 | 1.67 | 0.99 |
| 2013 | -0.02 | 0.59 | -0.19 | 0.59 | -0.19 | 0.59 | -0.19 |
| 2014 | 0.13 | 2.15 | 1.40 | 2.15 | 1.40 | 2.15 | 1.40 |
| 2015 | -0.09 | 0.13 | -0.58 | 0.13 | -0.58 | 0.13 | -0.58 |
| 2016 | 0.16 | 0.94 | 0.19 | 0.94 | 0.19 | 0.94 | 0.19 |
| 2017 | -0.36 | -1.15 | -2.00 | -1.15 | -2.00 | -1.15 | -2.00 |
| 2018 | 0.01 | 0.92 | 0.23 | 0.92 | 0.23 | 0.92 | 0.23 |
| 2019 | -0.23 | -0.60 | -1.27 | -0.60 | -1.27 | -0.60 | -1.27 |
| 2020 | -0.40 | -0.84 | -1.33 | -0.84 | -1.33 | -0.84 | -1.33 |
| 2021 | 0.07 | -1.01 | -1.62 | -1.01 | -1.62 | -1.01 | -1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 133% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.31% against 0.41%).
- Against the market: long side 0.63% a year (Sharpe 0.35), short side -0.22% (Sharpe -0.11; positive = its names lagged the market); long share 154%. Raw: long 8.49%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.16% | 0.17 | 0.22 |
| mid | 48% | 0.20% | 0.18 | 0.31 |
| high | 14% | 0.06% | 0.04 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.119% | 29.1% | 504 |
| UNFI@2004-01-02 | UNFI | -0.097% | -23.7% | 1582 |
| ALKS@2004-01-02 | ALKS | 0.090% | 22.0% | 1424 |
| GDOT@2010-07-22 | GDOT | -0.086% | -20.9% | 1380 |
| ANET@2014-06-06 | ANET | -0.079% | -19.4% | 1127 |
| UCTT@2004-03-25 | UCTT | -0.076% | -18.6% | 902 |
| VMW@2007-08-14 | VMW | 0.073% | 17.9% | 2377 |
| INVN@2011-11-16 | INVN | 0.072% | 17.7% | 588 |
| LOCK@2012-10-03 |  | 0.068% | 16.7% | 594 |
| VRTU@2007-08-03 | VRTU | -0.067% | -16.3% | 1133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00649 | -92.8% | 0.6019% | 14.7% | yes |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00737 | -51.9% | 0.3823% | 9.3% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00885 | 42.6% | 0.3768% | 9.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00650 | -55.0% | 0.3574% | 8.7% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00634 | 51.2% | -0.3251% | -7.9% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.00844 | -36.5% | -0.3081% | -7.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00327 | 87.7% | 0.2864% | 7.0% |  |
| 2014-10-10 | SOLR@2008-07-24 | GTAT | -0.00720 | -37.2% | 0.2677% | 6.5% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00525 | -49.7% | -0.2610% | -6.4% |  |
| 2015-10-29 | LOCK@2012-10-03 | LOCK | 0.00590 | 43.9% | 0.2590% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.02 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **83,519**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
