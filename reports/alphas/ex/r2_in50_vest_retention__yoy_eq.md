# r2_in50_vest_retention__yoy_eq

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the equal-weighted mean kept of the vests usable in the last H sessions minus the same measure 252 sessions earlier; W = 30, H = 63.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 13% / -46% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.46 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.25 |
| residual Sharpe after momentum and reversal | 0.60 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.20 |
| rank IC x 100 | -0.01 | -0.06 |
| IC t-stat | -0.08 | -0.72 |
| P&L t-stat, gross, unsmoothed | 1.26 | 0.82 |
| Sharpe, gross, best-net half-life | 0.33 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.38 |
| best-net half-life | 20 | 20 |
| style R² | 0.19 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.60** | -0.14 | -0.02 | 0.14 |
| unsmoothed (h0) | 0.38 | 0.60 | -0.14 | -0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.01 | -0.09 | 0.04 | 0.02 | -0.01 | -0.39 | 0.07 | -0.05 | -0.10 | 0.10 | 0.07 | 0.09 | 0.02 | -0.13 | 0.19 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.38 | -0.78% | 1.19% | 9.5% |
| 2 | -0.39 | 0.30 | -0.65% | 0.91% | 7.2% |
| 5 | -0.40 | 0.24 | -0.65% | 0.80% | 6.3% |
| 10 | -0.38 | 0.22 | -0.61% | 0.71% | 5.7% |
| 20 | -0.24 | 0.33 | -0.37% | 0.62% | 4.9% |
| 40 | -0.40 | 0.14 | -0.55% | 0.49% | 3.9% |
| 60 | -0.28 | 0.25 | -0.36% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | 0.01 | -0.05 | -0.06 | -0.06 | -0.07 | -0.07 | -0.05 | -0.04 | -0.07 | -0.10 | -0.09 | -0.10 | -0.11 | -0.13 | -0.16 | -0.20 | -0.22 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.04 | -0.97 | -0.04 | -0.97 | -0.91 | -1.59 |
| 2013 | -0.02 | 1.47 | 0.35 | 1.47 | 0.35 | 1.58 | 0.87 |
| 2014 | 0.30 | 2.84 | 1.79 | 2.84 | 1.79 | 1.62 | 0.96 |
| 2015 | 0.17 | 0.15 | -0.76 | 0.15 | -0.76 | 0.90 | 0.25 |
| 2016 | 0.23 | 1.58 | 0.67 | 1.58 | 0.67 | 1.42 | 0.86 |
| 2017 | -0.23 | -0.93 | -1.95 | -0.93 | -1.95 | -1.29 | -1.93 |
| 2018 | -0.06 | 0.33 | -0.45 | 0.33 | -0.45 | 0.07 | -0.46 |
| 2019 | -0.35 | -0.42 | -1.25 | -0.42 | -1.25 | 1.47 | 0.88 |
| 2020 | 0.25 | 0.54 | -0.05 | 0.54 | -0.05 | 0.30 | -0.12 |
| 2021 | -0.13 | -0.97 | -1.68 | -0.97 | -1.68 | -1.53 | -2.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 123% of the gross P&L (13% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.57% against 0.66%).
- Against the market: long side 0.82% a year (Sharpe 0.49), short side -0.16% (Sharpe -0.09; positive = its names lagged the market); long share 124%. Raw: long 8.68%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.03% | 0.04 | 0.22 |
| mid | 30% | 0.20% | 0.18 | 0.31 |
| high | 65% | 0.43% | 0.37 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UCTT@2004-03-25 | UCTT | -0.082% | -12.4% | 921 |
| TSLA@2010-06-29 | TSLA | -0.079% | -12.0% | 1061 |
| JDSU@2004-01-02 | VIAV | -0.075% | -11.4% | 2466 |
| LOCK@2012-10-03 |  | 0.071% | 10.8% | 573 |
| TLRY@2018-07-19 | TLRY | -0.068% | -10.3% | 325 |
| TRUP@2014-07-18 | TRUP | -0.067% | -10.2% | 466 |
| AMD@2004-01-02 | AMD | -0.066% | -10.0% | 483 |
| JWN@2004-01-02 | JWN | 0.063% | 9.6% | 1369 |
| SABR@2014-04-17 | SABR | 0.063% | 9.5% | 1157 |
| LSCC@2004-01-02 | LSCC | -0.062% | -9.5% | 1317 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00427 | -92.8% | 0.3962% | 6.0% | yes |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00738 | 42.6% | 0.3141% | 4.8% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00482 | 65.0% | -0.3131% | -4.8% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00409 | -72.0% | -0.2942% | -4.5% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00418 | -66.0% | 0.2756% | 4.2% |  |
| 2015-11-05 | ENOC@2007-05-18 | ENOC | 0.00712 | -38.6% | -0.2749% | -4.2% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00461 | -51.9% | 0.2392% | 3.6% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00452 | -50.7% | 0.2293% | 3.5% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.00614 | -36.5% | -0.2241% | -3.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00399 | -55.0% | 0.2193% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.04 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **82,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
