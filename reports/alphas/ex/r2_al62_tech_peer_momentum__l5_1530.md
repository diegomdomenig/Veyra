# r2_al62_tech_peer_momentum__l5_1530

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 5 sessions ending at 15:30 of t, all peers.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.60 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.94% / -0.89% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.49 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.49 |
| residual Sharpe after momentum and reversal | 0.72 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.47 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 0.98 | 0.77 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.66 |
| Sharpe, gross, best-net half-life | 0.34 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.72** | -0.02 | -0.20 | 0.09 |
| unsmoothed (h0) | 0.45 | 0.72 | -0.02 | -0.20 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.08 | -0.01 | 0.03 | -0.03 | 0.27 | 0.07 | 0.12 | 0.06 | -0.14 | -0.14 | -0.14 | -0.15 | 0.12 | 0.10 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.60 | 0.45 | -6.70% | 7.61% | 60.4% |
| 2 | -1.72 | 0.02 | -4.41% | 4.22% | 33.5% |
| 5 | -1.32 | -0.06 | -3.42% | 3.02% | 23.9% |
| 10 | -0.91 | 0.03 | -2.43% | 2.27% | 18.0% |
| 20 | -0.50 | 0.19 | -1.42% | 1.69% | 13.4% |
| 40 | -0.19 | 0.32 | -0.58% | 1.28% | 10.2% |
| 60 | -0.10 | 0.34 | -0.30% | 1.10% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.02 | -0.08 | -0.04 | -0.02 | -0.03 | -0.02 | -0.04 | -0.13 | -0.13 | -0.13 | -0.09 | -0.06 | 0.04 | 0.06 | 0.11 | 0.03 | 0.04 | -0.11 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.18 | -3.47 | 0.18 | -3.47 | -0.66 | -1.02 |
| 2013 | 0.25 | 1.98 | -2.40 | 1.98 | -2.40 | 2.53 | 1.97 |
| 2014 | 0.57 | 1.69 | -1.82 | 1.69 | -1.82 | 1.03 | 0.64 |
| 2015 | -0.39 | 0.02 | -3.20 | 0.02 | -3.20 | 0.79 | 0.41 |
| 2016 | 0.07 | 0.65 | -2.41 | 0.65 | -2.41 | -1.60 | -2.13 |
| 2017 | 0.41 | 0.82 | -2.36 | 0.82 | -2.36 | -0.33 | -0.87 |
| 2018 | -0.15 | -0.44 | -3.94 | -0.44 | -3.94 | 0.50 | 0.03 |
| 2019 | 0.56 | 2.27 | -0.75 | 2.27 | -0.75 | 0.59 | 0.04 |
| 2020 | -0.50 | -1.21 | -3.25 | -1.21 | -3.25 | 0.20 | -0.15 |
| 2021 | 0.19 | 0.02 | -2.76 | 0.02 | -2.76 | 1.01 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 1% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.08% against 1.16%).
- Against the market: long side 1.87% a year (Sharpe 0.68), short side -0.70% (Sharpe -0.26; positive = its names lagged the market); long share 160%. Raw: long 9.72%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.86% | 0.70 | 0.25 |
| mid | 27% | 0.31% | 0.23 | 0.30 |
| high | -1% | -0.01% | -0.01 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.104% | 9.0% | 1742 |
| PTLA@2013-05-22 |  | -0.082% | -7.1% | 1446 |
| SPWRA@2008-09-30 | SPWR | 0.080% | 6.9% | 2331 |
| WDC@2004-01-02 | WDC | 0.078% | 6.8% | 2517 |
| MLNX@2007-02-08 |  | 0.076% | 6.5% | 2096 |
| JUNO@2014-12-19 |  | -0.074% | -6.4% | 545 |
| SSYS@2004-01-02 | SSYS | -0.073% | -6.3% | 2517 |
| APA@2004-01-02 | APA | -0.070% | -6.1% | 1487 |
| ITCI@2014-01-31 | ITCI | 0.067% | 5.8% | 1595 |
| DBD@2004-01-02 | DBD | 0.067% | 5.8% | 1932 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00337 | 199.7% | -0.6730% | -5.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00277 | 230.9% | 0.6404% | 5.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00186 | 281.1% | 0.5232% | 4.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00269 | 168.1% | -0.4514% | -3.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00371 | 120.1% | 0.4460% | 3.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00250 | 172.2% | 0.4304% | 3.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00338 | 119.6% | -0.4039% | -3.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00391 | 89.7% | 0.3511% | 3.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00397 | 87.3% | 0.3464% | 3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00251 | 130.0% | -0.3268% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.14 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **55,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
