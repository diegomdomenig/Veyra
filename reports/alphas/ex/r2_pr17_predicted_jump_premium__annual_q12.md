# r2_pr17_predicted_jump_premium__annual_q12

Any event 364, 728 or 1,092 days back (window -9..+3).

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.96 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 15% / 12% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.35 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.19% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 0.99 |
| residual Sharpe after momentum and reversal | 0.96 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.89 |
| rank IC x 100 | 0.15 | 0.17 |
| IC t-stat | 1.39 | 1.66 |
| P&L t-stat, gross, unsmoothed | 2.90 | 2.69 |
| Sharpe, gross, best-net half-life | 0.34 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **0.96** | 0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.02 | 0.96 | 0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.11 | -0.15 | 0.04 | 0.00 | 0.07 | -0.19 | 0.01 | -0.34 | 0.09 | 0.08 | 0.12 | 0.24 | 0.09 | -0.19 | 0.19 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | 1.02 | -1.77% | 2.86% | 22.7% |
| 2 | -1.07 | 0.77 | -1.40% | 2.16% | 17.2% |
| 5 | -1.15 | 0.40 | -1.49% | 1.76% | 13.9% |
| 10 | -1.19 | 0.12 | -1.51% | 1.42% | 11.3% |
| 20 | -0.95 | 0.08 | -1.25% | 1.11% | 8.8% |
| 40 | -0.51 | 0.24 | -0.73% | 0.82% | 6.5% |
| 60 | -0.26 | 0.34 | -0.40% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.12 | 0.02 | -0.02 | -0.05 | -0.11 | -0.16 | -0.25 | -0.29 | -0.23 | -0.24 | -0.28 | -0.23 | -0.24 | -0.23 | -0.15 | -0.17 | -0.19 | -0.18 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 2.04 | -0.61 | 2.04 | -0.61 | -0.64 | -1.35 |
| 2013 | -0.05 | -0.55 | -3.92 | -0.55 | -3.92 | 0.88 | 0.10 |
| 2014 | 0.35 | 1.19 | -1.63 | 1.19 | -1.63 | 0.80 | 0.05 |
| 2015 | 0.54 | 1.29 | -1.25 | 1.29 | -1.25 | 0.55 | -0.05 |
| 2016 | 0.28 | 2.91 | 0.23 | 2.91 | 0.23 | 2.17 | 1.64 |
| 2017 | -0.02 | 0.69 | -1.90 | 0.69 | -1.90 | -0.77 | -1.46 |
| 2018 | -0.17 | -0.19 | -2.89 | -0.19 | -2.89 | -1.08 | -1.80 |
| 2019 | -0.12 | -0.33 | -2.84 | -0.33 | -2.84 | -1.08 | -1.76 |
| 2020 | 0.18 | 2.76 | 1.20 | 2.76 | 1.20 | -0.58 | -1.07 |
| 2021 | -0.07 | -0.41 | -2.47 | -0.41 | -2.47 | 2.22 | 1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: 119% of the gross P&L (15% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.14% against 1.34%).
- Against the market: long side 1.37% a year (Sharpe 1.07), short side -0.01% (Sharpe -0.02; positive = its names lagged the market); long share 101%. Raw: long 9.19%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.51% | 0.59 | 0.31 |
| mid | 36% | 0.49% | 0.60 | 0.33 |
| high | 25% | 0.34% | 0.47 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.059% | 4.4% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.047% | -3.5% | 2496 |
| NFLX@2004-01-02 | NFLX | 0.044% | 3.3% | 2517 |
| ATU@2004-01-02 | EPAC | -0.041% | -3.1% | 2517 |
| MOV@2004-01-02 | MOV | 0.041% | 3.1% | 2517 |
| SM@2004-01-02 | SM | -0.040% | -3.0% | 2307 |
| PLAY@2014-10-10 | PLAY | 0.040% | 3.0% | 1391 |
| PLUG@2004-01-02 | PLUG | 0.037% | 2.8% | 442 |
| AVII@2004-01-02 | SRPT | 0.034% | 2.5% | 2328 |
| BWS@2004-01-02 | CAL | 0.032% | 2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | 0.00188 | 229.0% | 0.4314% | 3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00247 | 146.0% | 0.3606% | 2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00168 | 171.6% | 0.2876% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00117 | 199.7% | 0.2346% | 1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00163 | 121.7% | 0.1989% | 1.5% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00247 | 78.7% | 0.1946% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1864% | 1.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00236 | 76.6% | 0.1809% | 1.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00190 | 92.4% | 0.1757% | 1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00135 | 124.5% | 0.1676% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.00 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **3,698**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
