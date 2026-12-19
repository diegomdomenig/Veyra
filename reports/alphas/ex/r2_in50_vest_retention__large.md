# r2_in50_vest_retention__large

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; score = the net-value-weighted mean of dev over the vests usable in the last H sessions (carried); W = 30, H = 126; traded in the more liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.00 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 11% / -188% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.23 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.04% / -0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | 0.12 |
| residual Sharpe after momentum and reversal | 0.25 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.00 | 0.07 |
| rank IC x 100 | -0.05 | -0.04 |
| IC t-stat | -1.23 | -0.78 |
| P&L t-stat, gross, unsmoothed | 0.14 | 0.36 |
| Sharpe, gross, best-net half-life | -0.09 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.39 |
| best-net half-life | 40 | 20 |
| style R² | 0.16 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.25** | -0.13 | -0.02 | 0.15 |
| unsmoothed (h0) | 0.05 | 0.25 | -0.13 | -0.02 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.02 | -0.11 | 0.03 | 0.04 | 0.02 | -0.36 | 0.06 | -0.16 | -0.10 | 0.11 | 0.08 | 0.10 | 0.07 | -0.16 | 0.16 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.05 | -0.90% | 0.72% | 5.7% |
| 2 | -0.54 | -0.04 | -0.83% | 0.53% | 4.2% |
| 5 | -0.54 | -0.08 | -0.83% | 0.45% | 3.6% |
| 10 | -0.52 | -0.09 | -0.79% | 0.40% | 3.2% |
| 20 | -0.49 | -0.09 | -0.73% | 0.35% | 2.8% |
| 40 | -0.48 | -0.09 | -0.69% | 0.31% | 2.4% |
| 60 | -0.51 | -0.13 | -0.72% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.06 | -0.06 | -0.07 | -0.07 | -0.07 | -0.07 | -0.06 | -0.07 | -0.05 | -0.06 | -0.05 | -0.05 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.45 | -1.02 | -0.45 | -1.02 | -1.25 | -1.61 |
| 2013 | -0.04 | 1.19 | 0.48 | 1.19 | 0.48 | 1.36 | 0.94 |
| 2014 | -0.09 | 0.97 | 0.30 | 0.97 | 0.30 | 0.96 | 0.54 |
| 2015 | 0.28 | 1.29 | 0.57 | 1.29 | 0.57 | 0.23 | -0.24 |
| 2016 | 0.18 | 0.74 | 0.08 | 0.74 | 0.08 | 0.69 | 0.28 |
| 2017 | -0.06 | -0.27 | -1.08 | -0.27 | -1.08 | -0.54 | -1.01 |
| 2018 | -0.20 | -1.07 | -1.73 | -1.07 | -1.73 | -1.04 | -1.44 |
| 2019 | -0.15 | -0.07 | -0.73 | -0.07 | -0.73 | 0.18 | -0.19 |
| 2020 | -0.09 | -0.64 | -1.14 | -0.64 | -1.14 | -1.09 | -1.42 |
| 2021 | -0.12 | -0.51 | -1.07 | -0.51 | -1.07 | 0.22 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: -188%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.07%).
- Against the market: long side 0.11% a year (Sharpe 0.05), short side -0.02% (Sharpe -0.01; positive = its names lagged the market); long share 120%. Raw: long 7.95%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 389% | 0.27% | 0.27 | 0.27 |
| high | -289% | -0.20% | -0.15 | 0.73 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WFR@2004-01-02 | SUNE | -0.076% | -109.3% | 423 |
| DNDN@2004-01-02 | DNDN | -0.076% | -108.2% | 205 |
| AL@2011-04-19 | AL | 0.075% | 106.6% | 640 |
| SOLR@2008-07-24 |  | 0.068% | 97.1% | 390 |
| AMD@2004-01-02 | AMD | -0.064% | -91.9% | 688 |
| WDC@2004-01-02 | WDC | 0.060% | 86.2% | 2366 |
| ENPH@2012-03-30 | ENPH | -0.059% | -84.7% | 423 |
| TLRY@2018-07-19 | TLRY | -0.058% | -83.6% | 395 |
| MAKO@2008-02-14 |  | -0.058% | -83.3% | 301 |
| URI@2004-01-02 | URI | 0.058% | 82.7% | 1953 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00365 | -92.8% | 0.3382% | 48.5% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00448 | -66.0% | 0.2956% | 42.4% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.00604 | 39.7% | -0.2398% | -34.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00437 | -51.9% | 0.2266% | 32.5% |  |
| 2020-11-09 | SABR@2014-04-17 | SABR | 0.00547 | 40.1% | 0.2196% | 31.5% |  |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.00750 | -28.5% | -0.2141% | -30.7% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00386 | -55.0% | 0.2122% | 30.4% |  |
| 2018-12-03 | GBT@2015-08-12 | GBT | 0.00380 | 47.8% | 0.1818% | 26.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00352 | 51.2% | -0.1803% | -25.8% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.00360 | -49.7% | -0.1789% | -25.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.06 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **83,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
