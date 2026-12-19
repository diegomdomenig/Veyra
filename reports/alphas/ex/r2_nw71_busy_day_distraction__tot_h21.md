# r2_nw71_busy_day_distraction__tot_h21

Post-hoc: as __tot, decayed over 21 sessions.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 16% / 18% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.46 |
| residual Sharpe after momentum and reversal | 0.70 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.45 |
| rank IC x 100 | 0.07 | 0.10 |
| IC t-stat | 1.52 | 2.05 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.42 |
| Sharpe, gross, best-net half-life | 0.17 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.70** | 0.03 | -0.34 | 0.14 |
| unsmoothed (h0) | 0.38 | 0.70 | 0.03 | -0.34 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | -0.04 | 0.08 | -0.03 | -0.02 | 0.34 | 0.02 | 0.12 | 0.13 | -0.14 | -0.13 | -0.07 | -0.06 | 0.09 | 0.15 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.38 | -2.20% | 3.25% | 25.8% |
| 2 | -0.47 | 0.30 | -1.41% | 2.07% | 16.4% |
| 5 | -0.62 | 0.05 | -1.65% | 1.52% | 12.1% |
| 10 | -0.68 | -0.10 | -1.61% | 1.12% | 8.9% |
| 20 | -0.55 | -0.06 | -1.16% | 0.79% | 6.3% |
| 40 | -0.31 | 0.11 | -0.61% | 0.58% | 4.6% |
| 60 | -0.22 | 0.17 | -0.42% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.03 | 0.03 | 0.05 | 0.08 | 0.09 | 0.07 | 0.03 | 0.01 | 0.03 | 0.02 | 0.04 | 0.02 | 0.05 | 0.02 | 0.02 | -0.02 | -0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.73 | -2.12 | -0.73 | -2.12 | 0.16 | -0.30 |
| 2013 | 0.12 | 1.02 | -0.41 | 1.02 | -0.41 | 0.17 | -0.28 |
| 2014 | -0.17 | -1.38 | -2.80 | -1.38 | -2.80 | -0.82 | -1.21 |
| 2015 | -0.01 | -0.28 | -1.43 | -0.28 | -1.43 | -0.15 | -0.60 |
| 2016 | -0.17 | -0.10 | -1.13 | -0.10 | -1.13 | -0.12 | -0.54 |
| 2017 | 0.11 | 1.98 | 0.87 | 1.98 | 0.87 | 2.04 | 1.58 |
| 2018 | 0.24 | 0.31 | -0.77 | 0.31 | -0.77 | 0.91 | 0.51 |
| 2019 | -0.04 | -0.20 | -1.17 | -0.20 | -1.17 | 0.41 | -0.01 |
| 2020 | 0.38 | 1.42 | 0.78 | 1.42 | 0.78 | -0.88 | -1.18 |
| 2021 | 0.23 | 0.67 | -0.26 | 0.67 | -0.26 | 0.77 | 0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 49% of the gross P&L (16% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.20% against 1.30%).
- Against the market: long side -0.21% a year (Sharpe -0.08), short side 1.50% (Sharpe 0.51; positive = its names lagged the market); long share -17%. Raw: long 7.67%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.84% | 0.43 | 0.24 |
| mid | 81% | 1.05% | 0.45 | 0.32 |
| high | -45% | -0.58% | -0.31 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.317% | 24.3% | 204 |
| SSYS@2004-01-02 | SSYS | 0.164% | 12.6% | 441 |
| PTIE@2004-01-02 | SAVA | -0.117% | -9.0% | 112 |
| TLRY@2018-07-19 | TLRY | -0.112% | -8.6% | 105 |
| ALNY@2004-05-28 | ALNY | -0.111% | -8.5% | 1192 |
| ALDR@2014-05-08 | ALDR | -0.110% | -8.5% | 288 |
| IMMU@2004-01-02 | IMMU | 0.107% | 8.2% | 299 |
| FSLR@2006-11-17 | FSLR | -0.104% | -8.0% | 712 |
| MNK@2013-07-01 | MNK | 0.103% | 7.9% | 748 |
| DRNA@2014-01-30 | DRNA | 0.101% | 7.8% | 288 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02259 | 57.0% | 1.2877% | 9.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00731 | 121.7% | 0.8896% | 6.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01382 | -61.9% | 0.8563% | 6.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01625 | 51.7% | -0.8400% | -6.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01015 | 77.5% | -0.7872% | -6.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01185 | 64.4% | 0.7626% | 5.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00606 | 124.5% | -0.7545% | -5.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01292 | 57.0% | -0.7363% | -5.7% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01531 | -40.7% | 0.6226% | 4.8% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.01220 | -50.7% | -0.6188% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.07 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **81,993**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
