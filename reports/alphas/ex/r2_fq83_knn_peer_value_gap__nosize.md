# r2_fq83_knn_peer_value_gap__nosize

As the main score with peers found without size (ln assets): neighbours by economics only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 188% / 12% / -202% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -2.44 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0042 / -2.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / -0.92% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.19 |
| residual Sharpe after momentum and reversal | 0.41 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.17 |
| rank IC x 100 | -0.42 | -0.59 |
| IC t-stat | -2.44 | -2.77 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.59 |
| Sharpe, gross, best-net half-life | 0.12 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.68 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.41** | -0.48 | 0.09 | 0.49 |
| unsmoothed (h0) | 0.12 | 0.41 | -0.48 | 0.09 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | -0.32 | -0.05 | 0.08 | -0.01 | -0.67 | -0.09 | -0.49 | -0.04 | 0.38 | 0.44 | 0.46 | 0.41 | -0.31 | 0.68 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.12 | -0.52% | 0.64% | 5.1% |
| 2 | -0.17 | 0.04 | -0.54% | 0.40% | 3.2% |
| 5 | -0.21 | -0.02 | -0.66% | 0.35% | 2.7% |
| 10 | -0.24 | -0.06 | -0.75% | 0.32% | 2.5% |
| 20 | -0.25 | -0.07 | -0.77% | 0.30% | 2.4% |
| 40 | -0.26 | -0.09 | -0.80% | 0.29% | 2.3% |
| 60 | -0.27 | -0.10 | -0.84% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.44 | -0.45 | -0.46 | -0.46 | -0.47 | -0.47 | -0.48 | -0.49 | -0.49 | -0.49 | -0.49 | -0.51 | -0.52 | -0.52 | -0.52 | -0.54 | -0.54 | -0.55 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.70 | 0.27 | 0.70 | 0.27 | 0.70 | 0.27 |
| 2013 | 0.46 | 1.13 | 0.66 | 1.13 | 0.66 | 1.13 | 0.66 |
| 2014 | 0.28 | 0.65 | 0.25 | 0.65 | 0.25 | 0.65 | 0.25 |
| 2015 | -1.09 | -0.54 | -0.88 | -0.54 | -0.88 | -0.54 | -0.88 |
| 2016 | 0.70 | 2.11 | 1.77 | 2.11 | 1.77 | 2.11 | 1.77 |
| 2017 | -0.76 | -0.99 | -1.35 | -0.99 | -1.35 | -0.99 | -1.35 |
| 2018 | -1.22 | -1.16 | -1.46 | -1.16 | -1.46 | -1.16 | -1.46 |
| 2019 | -1.24 | -0.40 | -0.65 | -0.40 | -0.65 | -0.40 | -0.65 |
| 2020 | -1.43 | -0.90 | -1.09 | -0.90 | -1.09 | -0.90 | -1.09 |
| 2021 | 0.15 | 1.55 | 1.34 | 1.55 | 1.34 | 1.55 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: 188% of the gross P&L (12% of the absolute contributions); top 10 names: -202%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.36% against 0.37%).
- Against the market: long side 1.29% a year (Sharpe 0.83), short side -0.92% (Sharpe -0.35; positive = its names lagged the market); long share 348%. Raw: long 9.18%, short -8.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 251% | 0.92% | 0.81 | 0.33 |
| mid | -7% | -0.03% | -0.02 | 0.33 |
| high | -143% | -0.53% | -0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.128% | -34.8% | 544 |
| TSLA@2010-06-29 | TSLA | -0.073% | -19.7% | 2477 |
| UBNT@2011-10-14 | UI | -0.071% | -19.4% | 2287 |
| CVNA@2017-04-28 | CVNA | -0.071% | -19.3% | 883 |
| DXCM@2005-04-14 | DXCM | -0.071% | -19.2% | 2476 |
| POOL@2004-01-02 | POOL | -0.070% | -18.9% | 2517 |
| AAON@2004-01-02 | AAON | -0.067% | -18.3% | 2455 |
| MPWR@2004-11-19 | MPWR | -0.066% | -17.8% | 2455 |
| IMMU@2004-01-02 | IMMU | -0.065% | -17.8% | 640 |
| EXAS@2004-01-02 | EXAS | -0.063% | -17.2% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00338 | 151.2% | -0.5103% | -13.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00236 | 172.2% | -0.4064% | -11.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00272 | 99.8% | -0.2710% | -7.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00248 | 85.3% | 0.2114% | 5.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00151 | 134.8% | -0.2036% | -5.5% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00269 | -73.5% | 0.1978% | 5.4% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00444 | 38.4% | -0.1706% | -4.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1697% | 4.6% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00228 | -73.9% | 0.1687% | 4.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00128 | 130.0% | 0.1669% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.49 | -0.68 |

## Trials

Trials in this window, every evaluation counted: **81,657**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
