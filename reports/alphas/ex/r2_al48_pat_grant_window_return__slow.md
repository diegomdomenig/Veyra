# r2_al48_pat_grant_window_return__slow

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks recomputed on the first session of each week and carried (the catalogue's SLOW(G, E, W)).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.02 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.16 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -174% / 12% / 64% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.08% / -1.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.06 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.03 | -0.17 |
| residual Sharpe after momentum and reversal | -0.02 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.02 |
| rank IC x 100 | 0.26 | 0.28 |
| IC t-stat | 2.35 | 2.02 |
| P&L t-stat, gross, unsmoothed | -0.10 | -0.55 |
| Sharpe, gross, best-net half-life | 0.22 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.12 |
| best-net half-life | 60 | 40 |
| style R² | 0.45 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.22 | **-0.02** | 0.37 | -0.02 | 0.46 |
| unsmoothed (h0) | -0.03 | -0.16 | 0.30 | -0.09 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.11 | 0.07 | -0.04 | -0.03 | 0.63 | 0.03 | 0.25 | 0.16 | -0.28 | -0.22 | -0.26 | -0.18 | 0.19 | 0.45 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | -0.03 | -1.05% | 0.73% | 5.8% |
| 2 | -0.30 | 0.05 | -0.72% | 0.57% | 4.6% |
| 5 | -0.21 | 0.10 | -0.49% | 0.47% | 3.7% |
| 10 | -0.13 | 0.15 | -0.31% | 0.41% | 3.3% |
| 20 | -0.08 | 0.18 | -0.19% | 0.37% | 2.9% |
| 40 | -0.02 | 0.22 | -0.05% | 0.33% | 2.6% |
| 60 | -0.01 | 0.22 | -0.03% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.29 | 0.28 | 0.29 | 0.29 | 0.28 | 0.30 | 0.30 | 0.30 | 0.30 | 0.29 | 0.30 | 0.33 | 0.32 | 0.33 | 0.34 | 0.35 | 0.36 | 0.37 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.04 | -0.22 | -0.58 | -1.08 | 0.15 | -0.10 |
| 2013 | 0.66 | 1.67 | 1.34 | 2.18 | 1.57 | 1.44 | 1.13 |
| 2014 | 0.30 | 0.31 | -0.01 | 1.25 | 0.68 | -0.04 | -0.34 |
| 2015 | 0.36 | -0.33 | -0.60 | 0.11 | -0.37 | -0.33 | -0.59 |
| 2016 | -0.05 | 0.47 | 0.16 | -0.30 | -0.80 | 0.47 | 0.17 |
| 2017 | 0.16 | -0.43 | -0.68 | -1.19 | -1.64 | -0.31 | -0.55 |
| 2018 | 0.98 | 0.95 | 0.73 | 1.18 | 0.79 | 0.79 | 0.58 |
| 2019 | 0.38 | -0.34 | -0.54 | -0.81 | -1.20 | -0.41 | -0.59 |
| 2020 | 0.15 | 0.39 | 0.21 | -0.20 | -0.47 | 0.56 | 0.39 |
| 2021 | -0.15 | -0.15 | -0.40 | -0.90 | -1.29 | 0.06 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.22

- Top 1% of name-days: -174% of the gross P&L (12% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.38% against 0.53%).
- Against the market: long side 2.15% a year (Sharpe 0.73), short side -1.59% (Sharpe -0.73; positive = its names lagged the market); long share 386%. Raw: long 9.99%, short -9.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.03% | -0.03 | 0.24 |
| mid | 46% | 0.25% | 0.21 | 0.30 |
| high | 60% | 0.32% | 0.20 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.117% | 22.0% | 1277 |
| ENPH@2012-03-30 | ENPH | 0.101% | 18.8% | 983 |
| MNK@2013-07-01 | MNK | -0.089% | -16.7% | 1299 |
| NVDA@2004-01-02 | NVDA | 0.080% | 14.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.076% | 14.2% | 2328 |
| TEX@2004-01-02 | TEX | -0.074% | -13.9% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.071% | -13.4% | 2517 |
| AMRS@2010-09-28 | AMRS | 0.068% | 12.8% | 296 |
| TSLA@2010-06-29 | TSLA | 0.067% | 12.6% | 2517 |
| RNG@2013-09-27 | RNG | 0.066% | 12.3% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00277 | 199.7% | 0.5531% | 10.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00339 | 119.6% | -0.4054% | -7.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00356 | 95.1% | -0.3379% | -6.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00118 | 281.1% | 0.3321% | 6.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00434 | 76.3% | 0.3312% | 6.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00481 | 68.6% | 0.3304% | 6.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00272 | 120.1% | 0.3267% | 6.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00175 | 168.1% | -0.2941% | -5.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00199 | 140.1% | 0.2791% | 5.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00323 | 83.4% | 0.2691% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 1365% of the gross P&L (11% of the absolute contributions); top 10 names: -397%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.28% against -0.07%).
- Against the market: long side 1.68% a year (Sharpe 0.59), short side -1.75% (Sharpe -0.81; positive = its names lagged the market); long share -2610%. Raw: long 9.54%, short -9.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 171% | -0.12% | -0.12 | 0.24 |
| mid | 44% | -0.03% | -0.03 | 0.30 |
| high | -116% | 0.08% | 0.06 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.105% | -145.3% | 2328 |
| MNK@2013-07-01 | MNK | -0.098% | 135.5% | 1299 |
| SQ@2015-11-19 | SQ | 0.077% | -106.9% | 1277 |
| ENPH@2012-03-30 | ENPH | 0.072% | -100.1% | 982 |
| MU@2004-01-02 | MU | 0.072% | -100.1% | 2517 |
| ARRY@2004-01-02 |  | -0.071% | 98.7% | 1019 |
| EXAS@2004-01-02 | EXAS | 0.069% | -95.7% | 2507 |
| SGMS@2004-01-02 | SGMS | -0.067% | 92.5% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.064% | -88.3% | 1448 |
| PRTA@2012-12-21 | PRTA | 0.063% | -87.3% | 1326 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00239 | 199.7% | 0.4782% | -66.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00286 | 130.4% | 0.3732% | -51.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00431 | 84.2% | 0.3628% | -50.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00128 | 230.9% | -0.2960% | 41.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00417 | 68.6% | 0.2860% | -39.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00230 | 120.1% | 0.2766% | -38.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00228 | 119.6% | -0.2725% | 37.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00138 | 193.5% | -0.2661% | 36.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00266 | 95.1% | -0.2529% | 35.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00324 | 76.3% | 0.2476% | -34.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.08 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **42,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
