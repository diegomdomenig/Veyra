# r2_ea24_surp_carry_next_window__pre_small

EA24: the latest release's SZ (own scale) held from X - 10 to X - 2 only (X: the next fiscal quarter's release date a year earlier + 364 days), ended by any release; the run-up before the expected date; less liquid half (63-session dollar volume rank through t-1).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.73 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 16% / 39% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0033 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.58 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.50 |
| residual Sharpe after momentum and reversal | 0.73 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.54 |
| rank IC x 100 | 0.04 | 0.07 |
| IC t-stat | 0.85 | 1.35 |
| P&L t-stat, gross, unsmoothed | 1.11 | 1.65 |
| Sharpe, gross, best-net half-life | 0.77 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.77 | **0.73** | 0.12 | -0.02 | 0.09 |
| unsmoothed (h0) | 0.32 | 0.27 | 0.01 | 0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | -0.09 | 0.03 | -0.00 | -0.06 | 0.26 | 0.03 | 0.10 | 0.09 | -0.13 | -0.13 | 0.04 | -0.07 | 0.06 | 0.11 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.32 | -2.30% | 4.20% | 33.3% |
| 2 | 0.07 | 0.44 | 0.48% | 2.52% | 20.0% |
| 5 | 0.01 | 0.50 | 0.03% | 1.37% | 10.9% |
| 10 | 0.13 | 0.64 | 0.26% | 0.84% | 6.7% |
| 20 | 0.25 | 0.70 | 0.46% | 0.61% | 4.8% |
| 40 | 0.38 | 0.75 | 0.67% | 0.46% | 3.7% |
| 60 | 0.43 | 0.77 | 0.76% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.08 | 0.01 | 0.04 | 0.06 | 0.09 | 0.14 | 0.06 | -0.01 | -0.00 | 0.03 | 0.08 | 0.10 | 0.08 | 0.08 | 0.08 | 0.14 | 0.17 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.08 | 1.06 | 0.82 | -0.12 | -0.68 | 1.06 | 0.82 |
| 2014 | 0.06 | 1.00 | 0.53 | 1.46 | 0.27 | 1.00 | 0.53 |
| 2015 | -0.14 | 1.39 | 0.99 | 0.03 | -0.99 | 1.39 | 0.99 |
| 2016 | 0.15 | -0.37 | -0.72 | 0.75 | -0.25 | -0.37 | -0.72 |
| 2017 | 0.15 | 1.26 | 0.88 | -0.01 | -1.11 | 1.26 | 0.88 |
| 2018 | -0.00 | 1.14 | 0.72 | 0.59 | -0.21 | 1.14 | 0.72 |
| 2019 | -0.15 | -1.31 | -1.69 | 0.12 | -0.52 | -1.31 | -1.69 |
| 2020 | 0.09 | 0.91 | 0.56 | -0.28 | -0.70 | 0.91 | 0.56 |
| 2021 | 0.23 | 2.41 | 2.08 | 1.30 | 0.54 | 2.41 | 2.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.77

- Top 1% of name-days: 37% of the gross P&L (16% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.17% against 1.37%).
- Against the market: long side 1.63% a year (Sharpe 0.86), short side -0.25% (Sharpe -0.13; positive = its names lagged the market); long share 118%. Raw: long 7.44%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.15% | 0.75 | 0.53 |
| mid | 22% | 0.30% | 0.29 | 0.29 |
| high | -6% | -0.08% | -0.64 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGEN@2004-01-02 | AGEN | 0.083% | 6.1% | 74 |
| PTCT@2013-06-20 | PTCT | 0.076% | 5.5% | 1483 |
| MED@2004-01-02 | MED | 0.071% | 5.1% | 2064 |
| ITCI@2014-01-31 | ITCI | 0.070% | 5.1% | 978 |
| ESPR@2013-06-26 | ESPR | 0.067% | 4.9% | 1731 |
| LPSN@2004-01-02 | LPSN | -0.065% | -4.7% | 2063 |
| QLYS@2012-09-28 | QLYS | 0.063% | 4.6% | 1747 |
| AGS@2018-01-26 | AGS | 0.060% | 4.4% | 241 |
| OFG@2004-01-02 | OFG | 0.059% | 4.3% | 2072 |
| EBIX@2004-01-02 | EBIX | 0.058% | 4.2% | 2061 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00335 | 193.5% | 0.6487% | 4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00223 | 230.9% | 0.5152% | 3.8% |  |
| 2020-02-07 | SVM@2017-05-15 | SVM | 0.01763 | -23.7% | -0.4186% | -3.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00301 | 108.0% | -0.3247% | -2.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00437 | 74.1% | 0.3241% | 2.4% |  |
| 2013-10-07 | AF@2004-01-02 | AF | 0.15089 | -2.0% | -0.3025% | -2.2% |  |
| 2014-02-26 | ANIK@2004-01-02 | ANIK | 0.00912 | 33.2% | 0.3024% | 2.2% |  |
| 2015-04-29 | IG@2004-01-02 | IG | 0.00863 | -34.6% | -0.2985% | -2.2% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | 0.00523 | -53.9% | -0.2820% | -2.1% |  |
| 2013-10-07 | WABC@2004-01-02 | WABC | -0.12439 | -2.1% | 0.2674% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 81% of the gross P&L (28% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.73% against 2.04%).
- Against the market: long side -1.86% a year (Sharpe -0.35), short side 3.90% (Sharpe 0.74; positive = its names lagged the market); long share -91%. Raw: long 2.49%, short -0.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.39% | 0.06 | 0.39 |
| mid | 81% | 1.66% | 0.42 | 0.19 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | -0.573% | -28.1% | 194 |
| MLHR@2004-01-02 | MLHR | 0.488% | 23.9% | 53 |
| EXPR@2010-05-13 | EXPR | 0.456% | 22.3% | 114 |
| DLTH@2015-11-20 | DLTH | 0.433% | 21.2% | 68 |
| GCO@2004-01-02 | GCO | -0.410% | -20.1% | 254 |
| FRAN@2011-07-22 | FRAN | -0.366% | -17.9% | 119 |
| GPAC@2015-10-29 | PRPL | 0.363% | 17.8% | 22 |
| SCS@2004-01-02 | SCS | -0.357% | -17.5% | 61 |
| LCI@2004-01-02 | LCI | 0.332% | 16.2% | 153 |
| WGO@2004-01-02 | WGO | 0.327% | 16.0% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | GIII@2004-01-02 | GIII | 0.12749 | -30.6% | -3.9033% | -19.1% |  |
| 2021-03-04 | GPAC@2015-10-29 | PRPL | -0.11864 | -32.6% | 3.8660% | 18.9% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.06366 | -60.4% | 3.8432% | 18.8% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.06125 | 60.2% | -3.6886% | -18.1% |  |
| 2020-03-16 | GIII@2004-01-02 | GIII | 0.08806 | -30.5% | -2.6857% | -13.2% |  |
| 2019-11-13 | CSIQ@2006-11-09 | CSIQ | 0.15961 | -16.3% | -2.5979% | -12.7% |  |
| 2019-12-03 | LE@2014-04-07 | LE | 0.12353 | 21.0% | 2.5923% | 12.7% |  |
| 2016-10-03 | WGO@2004-01-02 | WGO | 0.10822 | 23.7% | 2.5619% | 12.6% |  |
| 2020-03-17 | SPWH@2014-04-17 | SPWH | -0.12739 | 18.0% | -2.2972% | -11.3% |  |
| 2019-11-13 | SPB@2010-03-18 | SPB | 0.11237 | 18.0% | 2.0256% | 9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.04 | nan |

## Trials

Trials in this window, every evaluation counted: **62,288**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
