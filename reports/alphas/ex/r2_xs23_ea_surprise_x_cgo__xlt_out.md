# r2_xs23_ea_surprise_x_cgo__xlt_out

Control for the news timing: OW38's main score (clean CGO), held flat on names without an earnings release in the last 51 sessions (the complement of __xlt_in).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.22 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.22 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 20% / 27% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.86 |
| Sharpe, net, traded one session later | 0.88 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.61% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 1.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 1.10 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 1.10 |
| residual Sharpe after momentum and reversal | 1.22 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 1.15 |
| rank IC x 100 | 0.13 | 0.23 |
| IC t-stat | 2.51 | 3.93 |
| P&L t-stat, gross, unsmoothed | 2.81 | 3.07 |
| Sharpe, gross, best-net half-life | 1.20 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 | 0.80 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.20 | **1.22** | 0.07 | -0.04 | 0.04 |
| unsmoothed (h0) | 1.00 | 0.94 | 0.07 | 0.09 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | -0.04 | 0.03 | -0.03 | -0.22 | 0.15 | 0.06 | -0.00 | 0.12 | -0.24 | -0.12 | -0.04 | -0.09 | -0.03 | 0.15 | 1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 1.00 | 2.24% | 3.93% | 31.2% |
| 2 | 0.46 | 0.93 | 2.49% | 2.24% | 17.7% |
| 5 | 0.58 | 1.02 | 2.20% | 1.44% | 11.4% |
| 10 | 0.66 | 1.11 | 1.76% | 0.94% | 7.5% |
| 20 | 0.77 | 1.17 | 1.64% | 0.62% | 4.9% |
| 40 | 0.84 | 1.20 | 1.62% | 0.45% | 3.6% |
| 60 | 0.86 | 1.20 | 1.61% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.16 | 0.10 | 0.14 | 0.12 | 0.14 | 0.11 | 0.08 | 0.08 | 0.14 | 0.12 | 0.13 | 0.13 | 0.16 | 0.17 | 0.12 | 0.14 | 0.12 | 0.08 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.03 | -0.41 | -0.39 | -1.34 | -0.03 | -0.41 |
| 2013 | 0.05 | 0.70 | 0.28 | 2.19 | 1.35 | 0.70 | 0.28 |
| 2014 | 0.58 | 2.78 | 2.40 | 2.06 | 1.21 | 2.78 | 2.40 |
| 2015 | -0.03 | 1.21 | 0.80 | -0.19 | -0.95 | 1.21 | 0.80 |
| 2016 | -0.07 | 2.33 | 1.99 | 0.44 | -0.22 | 2.33 | 1.99 |
| 2017 | -0.16 | 0.17 | -0.20 | 1.47 | 0.74 | 0.17 | -0.20 |
| 2018 | 0.27 | 0.38 | 0.06 | 0.30 | -0.25 | 0.38 | 0.06 |
| 2019 | 0.27 | 1.10 | 0.76 | 0.32 | -0.28 | 1.10 | 0.76 |
| 2020 | 0.13 | 0.77 | 0.46 | 2.24 | 1.63 | 0.77 | 0.46 |
| 2021 | 0.22 | 2.39 | 2.10 | 1.41 | 0.77 | 2.39 | 2.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.20

- Top 1% of name-days: 43% of the gross P&L (20% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.20% against 2.25%).
- Against the market: long side 0.56% a year (Sharpe 0.36), short side 1.71% (Sharpe 0.92; positive = its names lagged the market); long share 25%. Raw: long 8.41%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.97% | 0.76 | 0.37 |
| mid | 31% | 0.70% | 0.62 | 0.33 |
| high | 26% | 0.58% | 0.56 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSP@2004-01-02 | BCOR | 0.123% | 5.5% | 2517 |
| CPE@2004-01-02 | CPE | 0.116% | 5.2% | 1413 |
| DNR@2004-01-02 | DNR | 0.113% | 5.0% | 943 |
| SM@2004-01-02 | SM | 0.112% | 5.0% | 2307 |
| SDRL@2010-04-15 | SDRL | -0.096% | -4.2% | 813 |
| SA@2004-04-20 | SA | 0.091% | 4.0% | 2392 |
| CWEI@2004-01-02 |  | 0.071% | 3.2% | 1340 |
| PWE@2006-06-22 | PWE | 0.070% | 3.1% | 714 |
| LSI@2004-01-02 |  | -0.069% | -3.1% | 606 |
| ENDP@2004-01-02 | ENDP | 0.067% | 3.0% | 1906 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.01117 | 37.6% | -0.4203% | -1.9% |  |
| 2020-10-28 | TUP@2004-01-02 | TUP | 0.01066 | 35.1% | 0.3741% | 1.7% |  |
| 2019-11-18 | I@2013-04-18 | I | -0.00873 | -40.1% | 0.3504% | 1.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00360 | 95.9% | 0.3455% | 1.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00768 | -41.2% | -0.3164% | -1.4% |  |
| 2017-09-19 | SNCR@2006-06-15 | SNCR | -0.00754 | -41.4% | 0.3118% | 1.4% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.00947 | 30.7% | 0.2906% | 1.3% |  |
| 2018-10-22 | ADRO@2015-04-15 | ADRO | 0.00980 | -29.5% | -0.2886% | -1.3% |  |
| 2013-12-16 | LSI@2004-01-02 | LSI | -0.00728 | 38.6% | -0.2806% | -1.2% |  |
| 2020-03-24 | LTD@2004-01-02 | LB | -0.00682 | 39.0% | -0.2662% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 71% of the gross P&L (33% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 6.43% against 6.42%).
- Against the market: long side 3.18% a year (Sharpe 0.59), short side 3.30% (Sharpe 0.59; positive = its names lagged the market); long share 49%. Raw: long 11.06%, short -4.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 4.66% | 0.98 | 0.38 |
| mid | 6% | 0.36% | 0.09 | 0.32 |
| high | 22% | 1.40% | 0.42 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.655% | 10.2% | 599 |
| NAV@2004-01-02 | NAV | -0.569% | -8.9% | 488 |
| EROS@2013-11-13 | EROS | -0.461% | -7.2% | 181 |
| HOS@2004-03-26 | HOS | 0.450% | 7.0% | 1217 |
| LTD@2004-01-02 |  | 0.433% | 6.7% | 1615 |
| RDUS@2014-06-06 | RDUS | -0.391% | -6.1% | 1112 |
| SNCR@2006-06-15 | SNCR | 0.374% | 5.8% | 582 |
| INSP@2004-01-02 | BCOR | 0.358% | 5.6% | 2082 |
| EXXI@2007-08-01 | EXXI | -0.331% | -5.1% | 733 |
| TEN@2004-01-02 | TEN | 0.320% | 5.0% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03384 | 76.6% | 2.5917% | 4.0% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | -0.06356 | 40.7% | -2.5839% | -4.0% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.06493 | -36.7% | -2.3798% | -3.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.01893 | 124.5% | -2.3568% | -3.7% |  |
| 2017-09-07 | RH@2012-11-02 | RH | 0.05246 | 44.8% | 2.3480% | 3.7% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.05076 | 42.1% | -2.1357% | -3.3% |  |
| 2020-03-24 | TEN@2004-01-02 | TEN | 0.07458 | 28.5% | 2.1272% | 3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.01369 | 145.0% | -1.9844% | -3.1% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | 0.05743 | 32.3% | 1.8530% | 2.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.02303 | 76.2% | 1.7544% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.01 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **60,188**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
