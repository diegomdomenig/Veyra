# r2_in50_vest_retention__yoy_xmr

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last H sessions minus the same measure 252 sessions earlier, W = 30, H = 63; its residual each session on the ranks of 12-1 momentum and 1-month reversal.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 12% / -18% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.48 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.12 |
| residual Sharpe after momentum and reversal | 0.40 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.12 |
| rank IC x 100 | 0.22 | 0.18 |
| IC t-stat | 2.48 | 1.81 |
| P&L t-stat, gross, unsmoothed | 1.44 | 0.38 |
| Sharpe, gross, best-net half-life | 0.39 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.40** | 0.13 | -0.03 | 0.14 |
| unsmoothed (h0) | 0.46 | 0.40 | 0.13 | -0.03 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | 0.05 | 0.01 | 0.02 | -0.01 | 0.43 | -0.01 | 0.28 | 0.05 | -0.23 | -0.27 | -0.15 | -0.20 | 0.19 | 0.24 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.46 | -1.10% | 1.62% | 12.8% |
| 2 | -0.42 | 0.36 | -0.68% | 1.01% | 8.0% |
| 5 | -0.37 | 0.32 | -0.59% | 0.84% | 6.7% |
| 10 | -0.34 | 0.30 | -0.53% | 0.74% | 5.8% |
| 20 | -0.25 | 0.34 | -0.37% | 0.63% | 5.0% |
| 40 | -0.25 | 0.29 | -0.35% | 0.50% | 4.0% |
| 60 | -0.15 | 0.39 | -0.19% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.22 | 0.17 | 0.15 | 0.19 | 0.21 | 0.20 | 0.20 | 0.20 | 0.16 | 0.14 | 0.13 | 0.11 | 0.10 | 0.11 | 0.13 | 0.11 | 0.07 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.52 | -0.71 | 0.52 | -0.71 | -1.08 | -1.67 |
| 2013 | 0.03 | 1.81 | 0.41 | 1.81 | 0.41 | 2.06 | 1.41 |
| 2014 | 0.06 | 1.68 | 0.35 | 1.68 | 0.35 | 0.04 | -0.56 |
| 2015 | 0.83 | 1.50 | 0.34 | 1.50 | 0.34 | 1.79 | 1.29 |
| 2016 | 0.32 | 0.58 | -0.54 | 0.58 | -0.54 | -0.40 | -0.90 |
| 2017 | 0.30 | 0.25 | -1.10 | 0.25 | -1.10 | -0.26 | -0.89 |
| 2018 | 0.62 | 1.51 | 0.41 | 1.51 | 0.41 | 0.57 | 0.05 |
| 2019 | -0.48 | -1.65 | -2.69 | -1.65 | -2.69 | 1.45 | 0.82 |
| 2020 | 0.27 | -0.20 | -1.09 | -0.20 | -1.09 | 0.50 | 0.07 |
| 2021 | 0.12 | -0.49 | -1.57 | -0.49 | -1.57 | -0.59 | -1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.73% against 0.76%).
- Against the market: long side 0.65% a year (Sharpe 0.38), short side 0.12% (Sharpe 0.08; positive = its names lagged the market); long share 85%. Raw: long 8.53%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -32% | -0.24% | -0.27 | 0.23 |
| mid | 83% | 0.63% | 0.60 | 0.31 |
| high | 49% | 0.37% | 0.35 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.099% | -13.0% | 1061 |
| SOLR@2008-07-24 |  | 0.072% | 9.4% | 492 |
| ARIA@2004-01-02 | ARIA | 0.069% | 9.0% | 737 |
| TLRY@2018-07-19 | TLRY | -0.061% | -8.0% | 325 |
| UCTT@2004-03-25 | UCTT | -0.061% | -7.9% | 921 |
| CMN@2004-01-02 |  | 0.060% | 7.9% | 1722 |
| IRBT@2005-11-09 | IRBT | -0.059% | -7.7% | 1511 |
| HBI@2006-09-06 | HBI | -0.057% | -7.4% | 1644 |
| GDOT@2010-07-22 | GDOT | -0.057% | -7.4% | 1538 |
| LOCK@2012-10-03 |  | 0.056% | 7.4% | 561 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00445 | -92.8% | 0.4124% | 5.4% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00496 | -66.0% | 0.3273% | 4.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00437 | -72.0% | -0.3144% | -4.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00513 | -55.0% | 0.2820% | 3.7% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00638 | 42.6% | 0.2718% | 3.6% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00393 | 65.0% | -0.2550% | -3.3% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | 0.00413 | -58.7% | -0.2426% | -3.2% |  |
| 2015-11-05 | ENOC@2007-05-18 | ENOC | 0.00617 | -38.6% | -0.2385% | -3.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00450 | -51.9% | 0.2335% | 3.1% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00399 | -50.7% | 0.2024% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.28 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **82,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
