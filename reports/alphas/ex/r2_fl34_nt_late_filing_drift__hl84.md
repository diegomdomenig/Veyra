# r2_fl34_nt_late_filing_drift__hl84

FL34 late-filing drift: minus the sum over the firm's NT 10-K / NT 10-Q notices (known by 15:30, member on the known day, same form within 5 sessions counted once) of weight x 0.5^((t - t0)/h), weight 1.5 for an NT 10-Q and 1 for an NT 10-K, traded from the close of the known day; others 0, sessions with no live notice NaN; half-life 84 sessions, kernel cut at 420.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.41 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.41 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -333% / 34% / -57% |
| rank IC (1 session ahead), mean | -0.0025 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.80% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.43 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.48 | 0.38 |
| residual Sharpe after momentum and reversal | 0.41 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.39 |
| rank IC x 100 | -0.25 | 0.41 |
| IC t-stat | -1.46 | 3.39 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.22 |
| Sharpe, gross, best-net half-life | 0.50 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.26 |
| best-net half-life | 10 | 20 |
| style R² | 0.06 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.50 | **0.41** | 0.11 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.48 | 0.39 | 0.11 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.00 | 0.02 | -0.00 | -0.05 | 0.18 | 0.00 | 0.09 | 0.05 | -0.10 | -0.12 | -0.06 | -0.13 | 0.04 | 0.06 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.48 | 0.57% | 0.38% | 3.0% |
| 2 | 0.24 | 0.47 | 0.59% | 0.34% | 2.7% |
| 5 | 0.25 | 0.48 | 0.63% | 0.32% | 2.6% |
| 10 | 0.27 | 0.50 | 0.67% | 0.31% | 2.5% |
| 20 | 0.27 | 0.49 | 0.66% | 0.30% | 2.4% |
| 40 | 0.24 | 0.47 | 0.59% | 0.30% | 2.3% |
| 60 | 0.22 | 0.45 | 0.53% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.25 | -0.25 | -0.25 | -0.25 | -0.23 | -0.23 | -0.22 | -0.21 | -0.21 | -0.21 | -0.21 | -0.22 | -0.22 | -0.21 | -0.20 | -0.19 | -0.18 | -0.19 | -0.20 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | -1.36 | -1.56 | -1.22 | -1.46 | -1.36 | -1.56 |
| 2013 | -0.20 | 1.60 | 1.33 | 1.59 | 1.28 | 1.60 | 1.33 |
| 2014 | -0.83 | 1.49 | 1.25 | 1.47 | 1.21 | 1.49 | 1.25 |
| 2015 | -0.53 | 0.77 | 0.55 | 0.62 | 0.38 | 0.77 | 0.55 |
| 2016 | 0.56 | -0.04 | -0.29 | -0.03 | -0.31 | -0.04 | -0.29 |
| 2017 | 0.03 | 1.21 | 0.97 | 1.29 | 1.03 | 1.21 | 0.97 |
| 2018 | 0.25 | 1.92 | 1.66 | 1.63 | 1.36 | 1.92 | 1.66 |
| 2019 | 0.20 | -0.81 | -1.04 | -0.55 | -0.81 | -0.81 | -1.04 |
| 2020 | 0.17 | 0.47 | 0.27 | 0.24 | 0.02 | 0.47 | 0.27 |
| 2021 | -1.26 | 0.48 | 0.27 | 0.49 | 0.26 | 0.48 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.50

- Top 1% of name-days: -333% of the gross P&L (34% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.98% against 1.23%).
- Against the market: long side 0.42% a year (Sharpe 0.30), short side 0.80% (Sharpe 0.29; positive = its names lagged the market); long share 34%. Raw: long 8.28%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.29% | 0.16 | 0.46 |
| mid | -23% | -0.29% | -0.19 | 0.33 |
| high | 100% | 1.23% | 1.00 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.188% | -15.3% | 547 |
| CWEI@2004-01-02 |  | -0.177% | -14.4% | 1340 |
| TSLA@2010-06-29 | TSLA | -0.171% | -13.9% | 2517 |
| CSC@2004-01-02 |  | -0.157% | -12.8% | 1340 |
| OMI@2004-01-02 | OMI | -0.141% | -11.4% | 2367 |
| SOLR@2008-07-24 |  | 0.134% | 10.9% | 506 |
| TEN@2004-01-02 | TEN | 0.131% | 10.6% | 2181 |
| FLR@2004-01-02 | FLR | -0.129% | -10.5% | 2517 |
| HIBB@2004-01-02 | HIBB | -0.128% | -10.4% | 2517 |
| OCN@2004-01-02 | OCN | 0.124% | 10.1% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00986 | 64.9% | -0.6399% | -5.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00659 | -92.8% | 0.6116% | 5.0% | yes |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00724 | 81.4% | -0.5892% | -4.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00643 | 84.2% | -0.5418% | -4.4% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01108 | -47.8% | 0.5293% | 4.3% |  |
| 2012-01-13 | GGC@2004-01-02 | GGC | -0.01468 | 34.5% | -0.5066% | -4.1% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.01055 | 40.0% | -0.4217% | -3.4% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.00831 | -49.6% | 0.4122% | 3.4% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.00822 | -49.9% | 0.4102% | 3.3% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.01105 | -36.9% | 0.4078% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -342% of the gross P&L (34% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.96% against 1.20%).
- Against the market: long side 0.36% a year (Sharpe 0.25), short side 0.83% (Sharpe 0.30; positive = its names lagged the market); long share 30%. Raw: long 8.23%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.37% | 0.20 | 0.46 |
| mid | -24% | -0.29% | -0.18 | 0.33 |
| high | 93% | 1.11% | 0.91 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.244% | -20.4% | 547 |
| CWEI@2004-01-02 |  | -0.183% | -15.3% | 1340 |
| TSLA@2010-06-29 | TSLA | -0.178% | -14.9% | 2517 |
| CSC@2004-01-02 |  | -0.147% | -12.3% | 1340 |
| TEN@2004-01-02 | TEN | 0.139% | 11.6% | 2181 |
| CRVL@2004-01-02 | CRVL | -0.132% | -11.1% | 2517 |
| SOLR@2008-07-24 |  | 0.130% | 10.9% | 506 |
| PBYI@2012-10-19 | PBYI | 0.125% | 10.4% | 1951 |
| NVAX@2004-01-02 | NVAX | -0.124% | -10.4% | 985 |
| FLR@2004-01-02 | FLR | -0.123% | -10.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01026 | 64.9% | -0.6657% | -5.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00648 | -92.8% | 0.6012% | 5.0% | yes |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00706 | 81.4% | -0.5744% | -4.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00642 | 84.2% | -0.5403% | -4.5% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01116 | -47.8% | 0.5331% | 4.5% |  |
| 2012-01-13 | GGC@2004-01-02 | GGC | -0.01408 | 34.5% | -0.4861% | -4.1% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | -0.00982 | -48.0% | 0.4713% | 3.9% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.01197 | -36.9% | 0.4419% | 3.7% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | -0.00565 | 76.2% | -0.4307% | -3.6% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.00716 | -57.2% | 0.4096% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.23 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **39,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
