# r2_in50_vest_retention__yoy

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last 63 sessions minus the same measure 252 sessions earlier (the firm's change against the same quarter a year before); W = 30.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 142% / 13% / -49% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.16 |
| residual Sharpe after momentum and reversal | 0.56 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.11 |
| rank IC x 100 | -0.05 | -0.11 |
| IC t-stat | -0.64 | -1.41 |
| P&L t-stat, gross, unsmoothed | 1.07 | 0.52 |
| Sharpe, gross, best-net half-life | 0.23 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.49 |
| best-net half-life | 20 | 20 |
| style R² | 0.20 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.56** | -0.15 | -0.02 | 0.15 |
| unsmoothed (h0) | 0.33 | 0.56 | -0.15 | -0.02 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.02 | -0.12 | 0.05 | 0.03 | -0.01 | -0.39 | 0.08 | -0.07 | -0.10 | 0.11 | 0.09 | 0.09 | 0.03 | -0.13 | 0.20 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.33 | -0.87% | 1.19% | 9.5% |
| 2 | -0.47 | 0.21 | -0.80% | 0.91% | 7.2% |
| 5 | -0.49 | 0.14 | -0.81% | 0.80% | 6.4% |
| 10 | -0.49 | 0.10 | -0.80% | 0.72% | 5.7% |
| 20 | -0.34 | 0.23 | -0.52% | 0.62% | 4.9% |
| 40 | -0.48 | 0.06 | -0.66% | 0.49% | 3.9% |
| 60 | -0.44 | 0.09 | -0.56% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.04 | -0.10 | -0.10 | -0.09 | -0.09 | -0.10 | -0.08 | -0.07 | -0.11 | -0.13 | -0.12 | -0.12 | -0.14 | -0.15 | -0.16 | -0.20 | -0.22 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.31 | -0.63 | 0.31 | -0.63 | -0.72 | -1.43 |
| 2013 | 0.03 | 1.88 | 0.86 | 1.88 | 0.86 | 1.74 | 1.06 |
| 2014 | 0.07 | 1.91 | 0.87 | 1.91 | 0.87 | 1.31 | 0.64 |
| 2015 | 0.00 | 0.30 | -0.57 | 0.30 | -0.57 | 1.13 | 0.48 |
| 2016 | 0.05 | 0.86 | -0.05 | 0.86 | -0.05 | 0.82 | 0.27 |
| 2017 | -0.28 | -0.74 | -1.68 | -0.74 | -1.68 | -0.98 | -1.60 |
| 2018 | 0.04 | 1.09 | 0.27 | 1.09 | 0.27 | 0.40 | -0.14 |
| 2019 | -0.34 | -0.49 | -1.35 | -0.49 | -1.35 | 0.88 | 0.27 |
| 2020 | 0.08 | 0.15 | -0.42 | 0.15 | -0.42 | 0.17 | -0.24 |
| 2021 | -0.08 | -1.27 | -2.00 | -1.27 | -2.00 | -1.97 | -2.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: 142% of the gross P&L (13% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.49% against 0.57%).
- Against the market: long side 0.70% a year (Sharpe 0.42), short side -0.13% (Sharpe -0.07; positive = its names lagged the market); long share 123%. Raw: long 8.57%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.10% | -0.11 | 0.22 |
| mid | 53% | 0.30% | 0.28 | 0.31 |
| high | 64% | 0.37% | 0.31 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.088% | -15.4% | 1061 |
| UCTT@2004-03-25 | UCTT | -0.082% | -14.4% | 921 |
| LOCK@2012-10-03 |  | 0.067% | 11.7% | 573 |
| HBAN@2004-01-02 | HBAN | 0.065% | 11.3% | 1760 |
| AMD@2004-01-02 | AMD | -0.064% | -11.2% | 483 |
| SABR@2014-04-17 | SABR | 0.063% | 11.1% | 1157 |
| TLRY@2018-07-19 | TLRY | -0.063% | -11.1% | 325 |
| TRUP@2014-07-18 | TRUP | -0.060% | -10.6% | 466 |
| HBI@2006-09-06 | HBI | -0.060% | -10.4% | 1644 |
| GDOT@2010-07-22 | GDOT | -0.058% | -10.1% | 1538 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00418 | -92.8% | 0.3873% | 6.8% | yes |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00499 | -66.0% | 0.3293% | 5.8% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00438 | -72.0% | -0.3156% | -5.5% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00729 | 42.6% | 0.3104% | 5.4% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00474 | 65.0% | -0.3080% | -5.4% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00530 | -50.7% | 0.2685% | 4.7% |  |
| 2015-11-05 | ENOC@2007-05-18 | ENOC | 0.00684 | -38.6% | -0.2643% | -4.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00278 | 87.7% | 0.2443% | 4.3% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.00632 | -36.5% | -0.2305% | -4.0% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00444 | -51.9% | 0.2301% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.04 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **82,504**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
