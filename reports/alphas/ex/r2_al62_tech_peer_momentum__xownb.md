# r2_al62_tech_peer_momentum__xownb

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, all peers, residual of a daily cross-sectional regression on the company's own summed return over lags 1, 2-5, 6-21 and 22-63.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.55 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.53 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 14% / 37% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.20 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.31% / -0.72% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.50 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.27 | 0.18 |
| residual Sharpe after momentum and reversal | 0.55 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.39 |
| rank IC x 100 | -0.02 | -0.07 |
| IC t-stat | -0.20 | -0.58 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.54 |
| Sharpe, gross, best-net half-life | 0.62 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.62 | **0.55** | 0.14 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.27 | 0.29 | 0.04 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.13 | -0.04 | 0.04 | 0.01 | 0.25 | 0.03 | 0.13 | 0.02 | -0.14 | -0.15 | -0.20 | -0.16 | 0.15 | 0.11 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | 0.27 | -3.66% | 4.03% | 32.0% |
| 2 | -0.81 | 0.09 | -1.88% | 1.84% | 14.6% |
| 5 | -0.48 | 0.19 | -1.12% | 1.32% | 10.5% |
| 10 | -0.16 | 0.39 | -0.38% | 1.04% | 8.3% |
| 20 | 0.11 | 0.54 | 0.26% | 0.83% | 6.6% |
| 40 | 0.27 | 0.62 | 0.68% | 0.66% | 5.2% |
| 60 | 0.30 | 0.62 | 0.76% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.08 | -0.10 | -0.06 | -0.11 | -0.10 | -0.06 | -0.03 | -0.00 | 0.01 | -0.01 | 0.06 | 0.14 | 0.20 | 0.22 | 0.24 | 0.25 | 0.20 | 0.24 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.67 | 0.27 | 0.05 | -2.08 | 0.63 | 0.27 |
| 2013 | 0.26 | 2.27 | 1.85 | 1.81 | -0.41 | 2.39 | 2.01 |
| 2014 | 0.27 | 0.56 | 0.21 | 1.49 | -0.38 | 0.32 | 0.00 |
| 2015 | 0.09 | 0.95 | 0.63 | 0.41 | -1.42 | 1.27 | 1.00 |
| 2016 | -0.66 | -0.79 | -1.20 | -1.74 | -3.57 | -1.11 | -1.49 |
| 2017 | 0.16 | 0.04 | -0.34 | 0.51 | -1.50 | -0.05 | -0.39 |
| 2018 | 0.37 | 0.74 | 0.38 | 0.55 | -1.38 | 0.90 | 0.57 |
| 2019 | -0.43 | 0.32 | -0.11 | 0.04 | -1.80 | 0.27 | -0.11 |
| 2020 | -0.16 | 0.88 | 0.60 | 0.69 | -0.75 | 0.75 | 0.49 |
| 2021 | -0.17 | 0.78 | 0.44 | -0.93 | -2.86 | 0.93 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.62

- Top 1% of name-days: 75% of the gross P&L (14% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.25% against 1.59%).
- Against the market: long side 2.25% a year (Sharpe 0.74), short side -0.67% (Sharpe -0.27; positive = its names lagged the market); long share 143%. Raw: long 10.12%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.01% | 0.74 | 0.26 |
| mid | -2% | -0.04% | -0.03 | 0.30 |
| high | 39% | 0.61% | 0.48 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.150% | 9.5% | 1911 |
| TROX@2012-06-18 | TROX | 0.118% | 7.4% | 1342 |
| DVAX@2004-02-19 | DVAX | -0.100% | -6.3% | 1029 |
| SPWRA@2008-09-30 | SPWR | 0.096% | 6.0% | 2331 |
| MODI@2004-01-02 | MOD | 0.096% | 6.0% | 1985 |
| UBNT@2011-10-14 | UI | -0.085% | -5.4% | 2184 |
| MGNX@2013-10-10 | MGNX | 0.082% | 5.2% | 1742 |
| MRNA@2018-12-07 | MRNA | 0.077% | 4.9% | 525 |
| AVAV@2007-01-23 | AVAV | 0.076% | 4.8% | 2517 |
| WATT@2014-03-28 | WATT | 0.073% | 4.6% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00388 | 295.4% | 1.1462% | 7.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00466 | 230.9% | 1.0770% | 6.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00400 | 168.1% | 0.6722% | 4.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00235 | 199.7% | 0.4696% | 3.0% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00628 | 72.7% | -0.4561% | -2.9% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00909 | -48.4% | -0.4404% | -2.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00446 | 95.1% | -0.4241% | -2.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00301 | 140.1% | 0.4212% | 2.7% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | 0.01052 | 34.5% | 0.3625% | 2.3% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00496 | -69.2% | -0.3433% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 210% of the gross P&L (12% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.29% against 0.61%).
- Against the market: long side 1.71% a year (Sharpe 0.61), short side -1.09% (Sharpe -0.42; positive = its names lagged the market); long share 276%. Raw: long 9.59%, short -8.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.17% | 0.14 | 0.25 |
| mid | 62% | 0.38% | 0.29 | 0.30 |
| high | 10% | 0.06% | 0.05 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.182% | 29.6% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.158% | 25.7% | 2013 |
| SGMS@2004-01-02 | SGMS | -0.142% | -23.0% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.099% | 16.0% | 2517 |
| EDIT@2016-02-03 | EDIT | 0.090% | 14.6% | 735 |
| MGNX@2013-10-10 | MGNX | 0.086% | 14.0% | 1742 |
| ITCI@2014-01-31 | ITCI | 0.081% | 13.2% | 1595 |
| SABR@2014-04-17 | SABR | -0.078% | -12.7% | 1050 |
| PTLA@2013-05-22 |  | -0.071% | -11.5% | 1427 |
| SNTA@2007-02-06 | MDGL | -0.068% | -11.0% | 1319 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00357 | 295.4% | 1.0542% | 17.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00230 | 281.1% | 0.6477% | 10.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00213 | 230.9% | 0.4927% | 8.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00372 | 120.1% | 0.4463% | 7.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00206 | 193.5% | 0.3982% | 6.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00173 | 199.7% | 0.3463% | 5.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00246 | 140.1% | 0.3441% | 5.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00302 | 112.2% | -0.3391% | -5.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00409 | 73.9% | -0.3020% | -4.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00414 | 70.5% | -0.2922% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.01 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **55,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
