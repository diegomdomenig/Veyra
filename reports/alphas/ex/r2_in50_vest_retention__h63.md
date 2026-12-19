# r2_in50_vest_retention__h63

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions; W = 30, H = 63 (shorter hold).

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 151% / 11% / 32% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.31 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 21% |
| event IC (scored names only), mean / t-stat | -0.0018 / -1.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 31% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.19 |
| residual Sharpe after momentum and reversal | 0.37 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.15 |
| rank IC x 100 | -0.11 | -0.14 |
| IC t-stat | -1.31 | -1.58 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.66 |
| Sharpe, gross, best-net half-life | 0.14 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.45 |
| best-net half-life | 2 | 2 |
| style R² | 0.14 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.37** | -0.12 | -0.01 | 0.13 |
| unsmoothed (h0) | 0.20 | 0.37 | -0.12 | -0.01 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.00 | -0.06 | 0.04 | 0.02 | 0.06 | -0.34 | 0.02 | -0.08 | -0.11 | 0.07 | 0.05 | 0.10 | 0.01 | -0.07 | 0.14 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.20 | -0.87% | 0.94% | 7.5% |
| 2 | -0.52 | 0.14 | -0.81% | 0.78% | 6.2% |
| 5 | -0.55 | 0.07 | -0.84% | 0.70% | 5.6% |
| 10 | -0.59 | 0.01 | -0.88% | 0.64% | 5.1% |
| 20 | -0.63 | -0.06 | -0.90% | 0.56% | 4.5% |
| 40 | -0.58 | -0.06 | -0.79% | 0.46% | 3.6% |
| 60 | -0.65 | -0.15 | -0.86% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | -0.11 | -0.11 | -0.12 | -0.12 | -0.13 | -0.12 | -0.16 | -0.16 | -0.13 | -0.15 | -0.15 | -0.16 | -0.20 | -0.20 | -0.20 | -0.21 | -0.21 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 1.84 | 1.08 | 1.84 | 1.08 | 1.74 | 1.07 |
| 2013 | -0.10 | 1.19 | 0.21 | 1.19 | 0.21 | 1.20 | 0.36 |
| 2014 | -0.03 | 1.38 | 0.49 | 1.38 | 0.49 | 1.54 | 0.76 |
| 2015 | 0.20 | 0.37 | -0.40 | 0.37 | -0.40 | 0.54 | -0.13 |
| 2016 | 0.02 | -0.09 | -0.87 | -0.09 | -0.87 | 0.08 | -0.60 |
| 2017 | -0.25 | -1.41 | -2.27 | -1.41 | -2.27 | -1.49 | -2.23 |
| 2018 | -0.41 | -0.67 | -1.40 | -0.67 | -1.40 | -1.00 | -1.66 |
| 2019 | -0.02 | 0.74 | -0.02 | 0.74 | -0.02 | 0.88 | 0.21 |
| 2020 | -0.40 | 0.04 | -0.54 | 0.04 | -0.54 | -0.24 | -0.75 |
| 2021 | -0.21 | -1.01 | -1.69 | -1.01 | -1.69 | -1.28 | -1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: 151% of the gross P&L (11% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.23% against 0.32%).
- Against the market: long side 0.49% a year (Sharpe 0.34), short side -0.16% (Sharpe -0.10; positive = its names lagged the market); long share 150%. Raw: long 8.35%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -43% | -0.14% | -0.17 | 0.22 |
| mid | 113% | 0.36% | 0.35 | 0.31 |
| high | 30% | 0.10% | 0.09 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.132% | 41.6% | 495 |
| WDC@2004-01-02 | WDC | 0.075% | 23.7% | 1743 |
| BSFT@2010-06-16 |  | 0.067% | 21.2% | 1498 |
| HBI@2006-09-06 | HBI | -0.066% | -20.8% | 1817 |
| AAPL@2004-01-02 | AAPL | -0.062% | -19.7% | 2046 |
| PLT@2004-01-02 | POLY | 0.059% | 18.6% | 1737 |
| FTNT@2009-11-18 | FTNT | 0.058% | 18.3% | 1889 |
| IRBT@2005-11-09 | IRBT | -0.055% | -17.3% | 1572 |
| SIVB@2004-01-02 | SIVB | -0.054% | -17.1% | 1581 |
| TWP@2004-01-02 | TREX | -0.052% | -16.5% | 1927 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00390 | -92.8% | 0.3617% | 11.4% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00339 | -89.9% | -0.3048% | -9.6% | yes |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00361 | 82.2% | 0.2969% | 9.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00531 | -51.9% | 0.2754% | 8.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00430 | -55.0% | 0.2367% | 7.5% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00502 | 42.6% | 0.2139% | 6.8% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00411 | -49.7% | -0.2041% | -6.4% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.00396 | 50.9% | 0.2016% | 6.4% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.00378 | 52.6% | 0.1987% | 6.3% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00380 | 51.2% | -0.1949% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.09 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **82,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
