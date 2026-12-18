# r2_fl49_shelf_runup_hazard__small

FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 63 sessions to t-1; others 0, sessions with no live name NaN; the less liquid half only (63-session dollar-volume rank through t-1; others neutral).

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 41% / 30% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.47 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0198 / -3.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 6.3% |
| cost-model cost a year | 5.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / 2.79% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.56 |
| residual Sharpe after momentum and reversal | 0.40 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.68 |
| rank IC x 100 | -0.40 | -0.11 |
| IC t-stat | -2.47 | -0.68 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.76 |
| Sharpe, gross, best-net half-life | 0.43 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.37 |
| best-net half-life | 5 | 5 |
| style R² | 0.10 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.40** | -0.26 | 0.28 | 0.08 |
| unsmoothed (h0) | 0.45 | 0.40 | -0.26 | 0.28 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.06 | -0.07 | -0.06 | 0.06 | 0.03 | -0.22 | -0.15 | -0.10 | -0.07 | 0.08 | 0.13 | 0.17 | 0.12 | -0.06 | 0.10 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.45 | -0.20% | 2.52% | 20.0% |
| 2 | 0.14 | 0.40 | 0.78% | 1.15% | 9.1% |
| 5 | 0.23 | 0.43 | 1.18% | 0.80% | 6.3% |
| 10 | 0.19 | 0.37 | 0.97% | 0.63% | 5.0% |
| 20 | 0.12 | 0.28 | 0.56% | 0.51% | 4.0% |
| 40 | 0.05 | 0.22 | 0.23% | 0.43% | 3.4% |
| 60 | 0.02 | 0.18 | 0.06% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.44 | -0.38 | -0.39 | -0.38 | -0.35 | -0.36 | -0.38 | -0.37 | -0.35 | -0.35 | -0.34 | -0.39 | -0.39 | -0.32 | -0.39 | -0.36 | -0.48 | -0.47 | -0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.49 | -1.01 | -1.69 | -1.01 | -1.69 | -1.25 | -1.53 |
| 2013 | 0.06 | -1.12 | -1.85 | -1.12 | -1.85 | -1.13 | -1.45 |
| 2014 | -0.73 | 1.42 | 0.73 | 1.42 | 0.73 | 1.05 | 0.78 |
| 2015 | -0.86 | 0.68 | 0.13 | 0.68 | 0.13 | 1.04 | 0.83 |
| 2016 | 0.48 | 1.22 | 0.64 | 1.22 | 0.64 | 1.98 | 1.73 |
| 2017 | -0.38 | 0.26 | -0.36 | 0.26 | -0.36 | 1.16 | 0.92 |
| 2018 | -0.35 | -0.49 | -0.95 | -0.49 | -0.95 | -1.09 | -1.29 |
| 2019 | -0.47 | -0.68 | -0.97 | -0.68 | -0.97 | -0.17 | -0.30 |
| 2020 | -0.27 | 1.92 | 1.54 | 1.92 | 1.54 | 0.84 | 0.68 |
| 2021 | -1.03 | 1.51 | 1.03 | 1.51 | 1.03 | 1.26 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -63% of the gross P&L (41% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 2.90% against 2.57%).
- Against the market: long side -0.59% a year (Sharpe -0.18), short side 3.16% (Sharpe 0.51; positive = its names lagged the market); long share -23%. Raw: long 7.28%, short -4.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 2.57% | 0.49 | 0.74 |
| mid | 0% | 0.00% | 0.00 | 0.26 |
| high | 0% | 0.00% | 0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.616% | -24.0% | 1383 |
| BXC@2004-12-14 | BXC | 0.466% | 18.1% | 272 |
| CUBI@2013-05-16 | CUBI | -0.339% | -13.2% | 1429 |
| EXTN@2015-11-04 | EXTN | 0.273% | 10.6% | 735 |
| AFFY@2006-12-15 | AFFY | -0.268% | -10.4% | 224 |
| LJPC@2004-01-02 | LJPC | 0.265% | 10.3% | 610 |
| CODX@2017-07-12 | CODX | 0.252% | 9.8% | 266 |
| LCI@2004-01-02 | LCI | 0.245% | 9.5% | 1069 |
| VNDA@2006-04-12 | VNDA | 0.245% | 9.5% | 2097 |
| TPGE@2017-06-29 | MGY | 0.242% | 9.4% | 273 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.02542 | 193.5% | -4.9192% | -19.2% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.03005 | 79.9% | -2.4029% | -9.4% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.05777 | -40.0% | 2.3107% | 9.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.04532 | 46.8% | -2.1223% | -8.3% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | -0.02877 | 67.1% | -1.9310% | -7.5% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.04311 | 38.8% | -1.6726% | -6.5% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | -0.03553 | 44.3% | -1.5732% | -6.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.02022 | -74.4% | 1.5035% | 5.9% |  |
| 2020-03-17 | UNFI@2004-01-02 | UNFI | -0.04039 | 35.5% | -1.4320% | -5.6% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.03811 | -35.2% | 1.3405% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.27 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **50,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
