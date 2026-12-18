# r2_al62_tech_peer_momentum__xind_raw

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, peers outside own 2-digit SIC, their returns minus the market.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 14% / 54% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.36% / -0.75% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | 0.05 |
| residual Sharpe after momentum and reversal | 0.50 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.40 |
| rank IC x 100 | -0.02 | -0.07 |
| IC t-stat | -0.15 | -0.51 |
| P&L t-stat, gross, unsmoothed | 0.36 | 0.16 |
| Sharpe, gross, best-net half-life | 0.58 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.50** | 0.28 | -0.03 | 0.22 |
| unsmoothed (h0) | 0.11 | 0.24 | 0.06 | -0.14 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | 0.12 | -0.03 | 0.04 | -0.01 | 0.43 | 0.03 | 0.19 | 0.09 | -0.20 | -0.20 | -0.21 | -0.19 | 0.15 | 0.22 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | 0.11 | -3.92% | 3.94% | 31.3% |
| 2 | -0.98 | -0.13 | -2.41% | 1.84% | 14.6% |
| 5 | -0.76 | -0.11 | -1.86% | 1.33% | 10.6% |
| 10 | -0.46 | 0.07 | -1.13% | 1.06% | 8.4% |
| 20 | -0.12 | 0.31 | -0.30% | 0.83% | 6.6% |
| 40 | 0.18 | 0.52 | 0.48% | 0.67% | 5.3% |
| 60 | 0.28 | 0.58 | 0.77% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.09 | -0.08 | -0.11 | -0.19 | -0.17 | -0.12 | -0.13 | -0.10 | -0.15 | -0.12 | -0.04 | 0.06 | 0.14 | 0.05 | 0.09 | 0.14 | 0.15 | 0.19 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.28 | -0.11 | 0.12 | -1.74 | 0.28 | -0.11 |
| 2013 | 0.44 | 1.41 | 1.07 | 1.76 | -0.49 | 1.41 | 1.07 |
| 2014 | 0.32 | 0.69 | 0.37 | 1.63 | 0.04 | 0.69 | 0.37 |
| 2015 | -0.10 | 1.21 | 0.98 | -0.44 | -2.04 | 1.21 | 0.98 |
| 2016 | -0.74 | -1.23 | -1.56 | -1.82 | -3.39 | -1.23 | -1.56 |
| 2017 | 0.08 | 0.09 | -0.24 | -0.07 | -2.06 | 0.09 | -0.24 |
| 2018 | 0.15 | 0.87 | 0.57 | 0.59 | -1.23 | 0.87 | 0.57 |
| 2019 | -0.00 | 0.68 | 0.32 | 0.84 | -0.90 | 0.68 | 0.32 |
| 2020 | -0.19 | 0.78 | 0.53 | -0.20 | -1.45 | 0.78 | 0.53 |
| 2021 | -0.28 | 0.89 | 0.57 | -0.63 | -2.37 | 0.89 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: 36% of the gross P&L (14% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.34% against 1.61%).
- Against the market: long side 2.36% a year (Sharpe 0.82), short side -0.75% (Sharpe -0.34; positive = its names lagged the market); long share 147%. Raw: long 10.22%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.80% | 0.62 | 0.26 |
| mid | -1% | -0.02% | -0.02 | 0.30 |
| high | 52% | 0.84% | 0.60 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.100% | 6.2% | 2434 |
| ICPT@2012-10-11 | ICPT | 0.097% | 6.0% | 2014 |
| TSLA@2010-06-29 | TSLA | 0.093% | 5.8% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.087% | 5.4% | 1244 |
| ASTE@2004-01-02 | ASTE | 0.084% | 5.2% | 2517 |
| CGEN@2004-01-02 | CGEN | 0.083% | 5.2% | 421 |
| ZGNX@2010-11-23 | ZGNX | 0.082% | 5.1% | 1464 |
| AVAV@2007-01-23 | AVAV | 0.081% | 5.0% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.080% | 5.0% | 2245 |
| LRCX@2004-01-02 | LRCX | 0.079% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00300 | 295.4% | 0.8863% | 5.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00284 | 281.1% | 0.7994% | 5.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00877 | 68.6% | 0.6020% | 3.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01201 | -48.4% | -0.5818% | -3.6% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00696 | 70.0% | 0.4877% | 3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00278 | 172.2% | 0.4795% | 3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00290 | 145.0% | -0.4208% | -2.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00481 | 86.9% | 0.4179% | 2.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00437 | 87.7% | -0.3829% | -2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00272 | 130.4% | -0.3543% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: 183%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against 0.27%).
- Against the market: long side 1.37% a year (Sharpe 0.53), short side -1.08% (Sharpe -0.45; positive = its names lagged the market); long share 467%. Raw: long 9.22%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 189% | 0.50% | 0.43 | 0.25 |
| mid | -40% | -0.11% | -0.08 | 0.30 |
| high | -49% | -0.13% | -0.10 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.208% | 78.3% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.134% | 50.7% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.107% | -40.2% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.089% | 33.4% | 2014 |
| ARWR@2004-09-03 | ARWR | 0.083% | 31.3% | 1326 |
| STMP@2004-01-02 |  | 0.082% | 31.0% | 2475 |
| MAKO@2008-02-14 |  | -0.079% | -29.8% | 503 |
| GTI@2004-01-02 |  | 0.079% | 29.6% | 712 |
| FARO@2004-01-02 | FARO | -0.063% | -23.8% | 2517 |
| TDSC@2004-01-02 | DDD | 0.060% | 22.7% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00467 | 295.4% | 1.3804% | 52.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00276 | 281.1% | 0.7769% | 29.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00445 | 120.1% | 0.5339% | 20.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00586 | 70.0% | 0.4107% | 15.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00175 | 230.9% | 0.4040% | 15.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00417 | 82.2% | -0.3429% | -12.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00169 | 168.1% | 0.2840% | 10.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00306 | 92.8% | -0.2837% | -10.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00322 | 84.2% | -0.2707% | -10.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00236 | 112.2% | -0.2647% | -10.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.10 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **59,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
