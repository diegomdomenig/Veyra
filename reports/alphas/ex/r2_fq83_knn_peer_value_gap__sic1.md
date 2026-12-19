# r2_fq83_knn_peer_value_gap__sic1

As the main score with peers restricted to the same 1-digit SIC (variant c).

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 193% / 12% / -126% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -2.42 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0044 / -2.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / -0.83% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | 0.23 |
| residual Sharpe after momentum and reversal | 0.54 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.21 |
| rank IC x 100 | -0.44 | -0.58 |
| IC t-stat | -2.42 | -2.67 |
| P&L t-stat, gross, unsmoothed | 0.52 | 0.70 |
| Sharpe, gross, best-net half-life | 0.18 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.72 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.18 | **0.54** | -0.52 | 0.07 | 0.49 |
| unsmoothed (h0) | 0.18 | 0.54 | -0.52 | 0.07 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.09 | -0.34 | -0.05 | 0.08 | -0.04 | -0.68 | -0.06 | -0.51 | -0.03 | 0.41 | 0.44 | 0.48 | 0.42 | -0.35 | 0.72 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.18 | -0.25% | 0.60% | 4.8% |
| 2 | -0.08 | 0.11 | -0.27% | 0.39% | 3.1% |
| 5 | -0.12 | 0.05 | -0.41% | 0.34% | 2.7% |
| 10 | -0.15 | 0.01 | -0.52% | 0.31% | 2.5% |
| 20 | -0.18 | -0.01 | -0.60% | 0.30% | 2.4% |
| 40 | -0.21 | -0.04 | -0.69% | 0.29% | 2.3% |
| 60 | -0.22 | -0.06 | -0.74% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.45 | -0.46 | -0.47 | -0.48 | -0.48 | -0.48 | -0.49 | -0.50 | -0.49 | -0.50 | -0.51 | -0.52 | -0.52 | -0.53 | -0.53 | -0.55 | -0.56 | -0.56 | -0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.56 | 0.16 | 0.56 | 0.16 | 0.56 | 0.16 |
| 2013 | 0.44 | 1.08 | 0.64 | 1.08 | 0.64 | 1.08 | 0.64 |
| 2014 | 0.31 | 0.85 | 0.47 | 0.85 | 0.47 | 0.85 | 0.47 |
| 2015 | -0.92 | -0.24 | -0.55 | -0.24 | -0.55 | -0.24 | -0.55 |
| 2016 | 0.67 | 2.34 | 2.02 | 2.34 | 2.02 | 2.34 | 2.02 |
| 2017 | -0.90 | -1.11 | -1.43 | -1.11 | -1.43 | -1.11 | -1.43 |
| 2018 | -1.14 | -0.95 | -1.23 | -0.95 | -1.23 | -0.95 | -1.23 |
| 2019 | -1.36 | -0.42 | -0.65 | -0.42 | -0.65 | -0.42 | -0.65 |
| 2020 | -1.60 | -0.88 | -1.05 | -0.88 | -1.05 | -0.88 | -1.05 |
| 2021 | 0.23 | 1.64 | 1.46 | 1.64 | 1.46 | 1.64 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.18

- Top 1% of name-days: 193% of the gross P&L (12% of the absolute contributions); top 10 names: -126%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.57% against 0.60%).
- Against the market: long side 1.43% a year (Sharpe 0.87), short side -0.83% (Sharpe -0.31; positive = its names lagged the market); long share 237%. Raw: long 9.31%, short -8.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 199% | 1.20% | 1.05 | 0.33 |
| mid | -25% | -0.15% | -0.09 | 0.34 |
| high | -75% | -0.45% | -0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.109% | -18.1% | 544 |
| ENPH@2012-03-30 | ENPH | -0.084% | -13.9% | 907 |
| TWP@2004-01-02 | TREX | -0.078% | -13.0% | 2455 |
| TSLA@2010-06-29 | TSLA | -0.076% | -12.7% | 2477 |
| DXCM@2005-04-14 | DXCM | -0.074% | -12.3% | 2476 |
| EXAS@2004-01-02 | EXAS | -0.071% | -11.9% | 1868 |
| MPWR@2004-11-19 | MPWR | -0.067% | -11.1% | 2455 |
| LULU@2007-07-30 | LULU | -0.066% | -11.0% | 2517 |
| AAON@2004-01-02 | AAON | -0.066% | -11.0% | 2455 |
| UBNT@2011-10-14 | UI | -0.066% | -10.9% | 2287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00284 | 151.2% | -0.4290% | -7.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00233 | 172.2% | -0.4019% | -6.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00233 | 99.8% | -0.2328% | -3.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00229 | 97.6% | -0.2237% | -3.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00189 | 92.5% | 0.1750% | 2.9% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00233 | -73.5% | 0.1711% | 2.9% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00443 | 38.4% | -0.1701% | -2.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00189 | 87.7% | 0.1654% | 2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00141 | 112.4% | 0.1589% | 2.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00173 | 85.3% | 0.1476% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.51 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **80,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
