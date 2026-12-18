# r2_pr17_predicted_jump_premium__annual_q12

Any event 364, 728 or 1,092 days back (window -9..+3); the 1,092-day events found on a 126-session residual fit (the 4-year cap).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 118% / 15% / 15% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.75 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.46 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 0.93 |
| residual Sharpe after momentum and reversal | 0.91 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.86 |
| rank IC x 100 | 0.14 | 0.17 |
| IC t-stat | 1.38 | 1.65 |
| P&L t-stat, gross, unsmoothed | 2.75 | 2.50 |
| Sharpe, gross, best-net half-life | 0.23 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.91** | 0.00 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.97 | 0.91 | 0.00 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.12 | -0.17 | 0.03 | 0.01 | 0.04 | -0.20 | 0.04 | -0.35 | 0.11 | 0.11 | 0.13 | 0.24 | 0.17 | -0.19 | 0.19 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 0.97 | -1.87% | 2.86% | 22.7% |
| 2 | -1.17 | 0.70 | -1.51% | 2.16% | 17.2% |
| 5 | -1.25 | 0.32 | -1.59% | 1.76% | 13.9% |
| 10 | -1.28 | 0.05 | -1.61% | 1.42% | 11.3% |
| 20 | -1.05 | -0.01 | -1.37% | 1.11% | 8.8% |
| 40 | -0.62 | 0.14 | -0.87% | 0.82% | 6.5% |
| 60 | -0.39 | 0.23 | -0.58% | 0.67% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.10 | -0.00 | -0.06 | -0.09 | -0.14 | -0.20 | -0.28 | -0.29 | -0.24 | -0.26 | -0.31 | -0.25 | -0.27 | -0.25 | -0.17 | -0.19 | -0.20 | -0.19 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 1.93 | -0.75 | 1.93 | -0.75 | -0.94 | -1.69 |
| 2013 | 0.05 | 0.11 | -3.19 | 0.11 | -3.19 | 1.24 | 0.45 |
| 2014 | 0.35 | 0.85 | -2.31 | 0.85 | -2.31 | 0.54 | -0.25 |
| 2015 | 0.45 | 0.86 | -1.73 | 0.86 | -1.73 | 0.14 | -0.50 |
| 2016 | 0.32 | 2.40 | -0.25 | 2.40 | -0.25 | 2.20 | 1.64 |
| 2017 | 0.00 | 0.70 | -1.95 | 0.70 | -1.95 | -0.98 | -1.66 |
| 2018 | -0.20 | 0.09 | -2.63 | 0.09 | -2.63 | -1.26 | -1.97 |
| 2019 | -0.14 | -0.33 | -2.86 | -0.33 | -2.86 | -1.09 | -1.76 |
| 2020 | 0.16 | 2.74 | 1.11 | 2.74 | 1.11 | -0.59 | -1.09 |
| 2021 | -0.11 | -0.36 | -2.49 | -0.36 | -2.49 | 2.21 | 1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 118% of the gross P&L (15% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.09% against 1.24%).
- Against the market: long side 1.24% a year (Sharpe 1.01), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 9.10%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.48% | 0.56 | 0.32 |
| mid | 37% | 0.46% | 0.57 | 0.33 |
| high | 24% | 0.29% | 0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VNDA@2006-04-12 | VNDA | 0.058% | 4.7% | 2098 |
| GIII@2004-01-02 | GIII | 0.054% | 4.4% | 2517 |
| MOV@2004-01-02 | MOV | 0.048% | 3.9% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.045% | -3.6% | 2496 |
| NFLX@2004-01-02 | NFLX | 0.042% | 3.4% | 2517 |
| ATU@2004-01-02 | EPAC | -0.041% | -3.3% | 2517 |
| SM@2004-01-02 | SM | -0.040% | -3.2% | 2307 |
| PLAY@2014-10-10 | PLAY | 0.039% | 3.2% | 1391 |
| PLUG@2004-01-02 | PLUG | 0.035% | 2.9% | 379 |
| RUN@2015-08-05 | RUN | 0.032% | 2.6% | 1117 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00240 | 146.0% | 0.3510% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00167 | 171.6% | 0.2868% | 2.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00216 | 95.9% | 0.2073% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00164 | 121.7% | 0.1992% | 1.6% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00248 | 78.7% | 0.1951% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1835% | 1.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00231 | 76.6% | 0.1769% | 1.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00189 | 92.4% | 0.1747% | 1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00126 | 130.0% | 0.1644% | 1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00132 | 124.5% | 0.1639% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.01 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **6,498**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
