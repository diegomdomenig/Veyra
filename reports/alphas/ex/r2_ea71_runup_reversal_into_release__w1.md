# r2_ea71_runup_reversal_into_release__w1

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(1), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.00 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.14 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 26% / 132% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.04 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -2.56 |
| annual return, net of 5 bps | -2.19% |
| daily turnover | 20.4% |
| cost-model cost a year | 15.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.08% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.39 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.33 | 0.04 |
| residual Sharpe after momentum and reversal | 0.00 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.39 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 0.85 | 1.14 |
| P&L t-stat, gross, unsmoothed | -1.04 | 0.11 |
| Sharpe, gross, best-net half-life | 0.09 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.15 |
| best-net half-life | 2 | 5 |
| style R² | 0.05 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.16 | **0.00** | -0.05 | 0.20 | 0.06 |
| unsmoothed (h0) | -0.33 | -0.40 | -0.04 | 0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.04 | 0.00 | -0.06 | 0.03 | -0.02 | -0.02 | -0.19 | -0.03 | -0.05 | 0.06 | 0.04 | 0.03 | 0.03 | 0.01 | 0.05 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.33 | -8.13% | 5.40% | 42.8% |
| 2 | -0.40 | 0.09 | -2.19% | 2.57% | 20.4% |
| 5 | -0.45 | 0.16 | -1.41% | 1.79% | 14.2% |
| 10 | -0.69 | -0.03 | -1.78% | 1.55% | 12.3% |
| 20 | -0.67 | -0.22 | -1.31% | 0.70% | 5.5% |
| 40 | -0.84 | -0.48 | -1.50% | 0.45% | 3.5% |
| 60 | -0.89 | -0.56 | -1.59% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.02 | 0.01 | -0.00 | 0.12 | -0.02 | 0.00 | 0.05 | 0.06 | 0.11 | 0.04 | 0.03 | 0.07 | 0.01 | 0.00 | -0.12 | -0.12 | -0.08 | 0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -0.25 | 0.05 | -0.80 | 0.01 | -1.23 | 0.02 | -0.83 |
| 2015 | -0.03 | -0.38 | -1.19 | -0.97 | -1.99 | -0.91 | -1.61 |
| 2016 | -0.04 | 0.11 | -0.70 | -0.92 | -1.72 | 0.45 | -0.34 |
| 2017 | 0.13 | 0.18 | -0.72 | -0.11 | -0.86 | 1.14 | 0.37 |
| 2018 | 0.34 | -0.03 | -0.92 | 0.51 | -0.41 | 0.18 | -0.31 |
| 2019 | -0.30 | -1.16 | -1.93 | -1.47 | -1.98 | -1.81 | -2.44 |
| 2020 | 0.41 | 1.19 | 0.74 | -0.30 | -0.97 | 0.17 | -0.31 |
| 2021 | 0.13 | 0.50 | -0.27 | 1.13 | 0.16 | 1.14 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.16

- Top 1% of name-days: -47% of the gross P&L (26% of the absolute contributions); top 10 names: 132%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.43% against 0.50%).
- Against the market: long side 0.86% a year (Sharpe 0.36), short side -0.37% (Sharpe -0.15; positive = its names lagged the market); long share 175%. Raw: long 4.29%, short -3.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.44% | 0.21 | 0.18 |
| mid | 25% | 0.13% | 0.08 | 0.17 |
| high | -13% | -0.06% | -0.04 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTSC@2004-01-02 | MTSC | 0.195% | 38.7% | 236 |
| OZRK@2004-01-02 | OZK | 0.156% | 31.1% | 615 |
| EGBN@2004-01-02 | EGBN | 0.146% | 29.1% | 893 |
| DOMO@2018-06-29 | DOMO | 0.145% | 28.9% | 47 |
| DOCU@2018-04-27 | DOCU | 0.125% | 24.8% | 56 |
| SCH@2004-01-02 | SCHW | 0.117% | 23.3% | 937 |
| BK@2004-01-02 | BK | -0.115% | -23.0% | 793 |
| WAL@2005-06-30 | WAL | -0.107% | -21.3% | 823 |
| CBSH@2004-01-02 | CBSH | 0.100% | 20.0% | 538 |
| VET@2013-03-12 | VET | -0.096% | -19.2% | 62 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-09 | MTSC@2004-01-02 | MTSC | 0.03564 | 51.8% | 1.8477% | 36.8% |  |
| 2020-12-04 | YEXT@2017-04-13 | YEXT | -0.05435 | -18.8% | 1.0239% | 20.4% |  |
| 2020-01-16 | HOMB@2006-06-23 | HOMB | 0.14943 | 6.4% | 0.9627% | 19.2% |  |
| 2020-12-03 | MIK@2014-06-27 | MIK | -0.04421 | 20.3% | -0.8971% | -17.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00320 | 230.9% | 0.7389% | 14.7% |  |
| 2020-12-10 | CMTL@2004-01-02 | CMTL | 0.04733 | -15.0% | -0.7086% | -14.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00833 | 81.1% | -0.6752% | -13.4% |  |
| 2015-10-14 | OZRK@2004-01-02 | OZRK | -0.12038 | -5.6% | 0.6691% | 13.3% |  |
| 2020-03-16 | FLXN@2014-02-12 | FLXN | 0.02041 | -32.2% | -0.6579% | -13.1% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | 0.02003 | 30.9% | 0.6193% | 12.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 153% of the gross P&L (23% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -2.29% against -2.66%).
- Against the market: long side -1.44% a year (Sharpe -0.26), short side -1.20% (Sharpe -0.21; positive = its names lagged the market); long share 54%. Raw: long 1.49%, short -4.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | -1.04% | -0.19 | 0.11 |
| mid | 28% | -0.75% | -0.18 | 0.10 |
| high | 33% | -0.87% | -0.24 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NMBL@2013-12-13 | NMBL | 0.569% | -21.4% | 11 |
| ZAGG@2009-11-10 | ZAGG | 0.561% | -21.1% | 24 |
| MYGN@2004-01-02 | MYGN | -0.425% | 16.0% | 70 |
| PBYI@2012-10-19 | PBYI | -0.346% | 13.0% | 50 |
| KRNT@2015-04-02 | KRNT | -0.326% | 12.3% | 24 |
| DLTR@2004-01-02 | DLTR | 0.318% | -12.0% | 27 |
| YEXT@2017-04-13 | YEXT | 0.300% | -11.3% | 11 |
| SSYS@2004-01-02 | SSYS | -0.277% | 10.4% | 22 |
| HOLI@2008-08-01 | HOLI | 0.275% | -10.3% | 45 |
| PDCO@2004-01-02 | PDCO | -0.272% | 10.2% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.12161 | 46.3% | 5.6279% | -21.2% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.10016 | -54.4% | 5.4498% | -20.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.12545 | 33.8% | -4.2401% | 16.0% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.07741 | 50.9% | -3.9390% | 14.8% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.07325 | 40.0% | -2.9290% | 11.0% |  |
| 2018-12-06 | METH@2004-01-09 | MEI | -0.13771 | -19.8% | 2.7286% | -10.3% |  |
| 2016-12-08 | CIEN@2004-01-02 | CIEN | 0.16105 | 15.1% | 2.4382% | -9.2% |  |
| 2016-08-10 | MYGN@2004-01-02 | MYGN | 0.06906 | -33.1% | -2.2881% | 8.6% |  |
| 2016-11-22 | PDCO@2004-01-02 | PDCO | 0.13596 | -16.7% | -2.2750% | 8.6% |  |
| 2018-05-25 | FL@2004-01-02 | FL | -0.11269 | 20.2% | -2.2713% | 8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.02 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **68,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
