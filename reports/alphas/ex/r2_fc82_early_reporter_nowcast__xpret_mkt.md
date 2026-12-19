# r2_fc82_early_reporter_nowcast__xpret_mkt

N residualised each session (OLS over live names) on the KNN peers' mean 21-session return through the previous close; while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names; neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.89 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 24% / -2% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 3.99 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0134 / 4.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.38 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.72 | 0.37 |
| residual Sharpe after momentum and reversal | 0.79 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.43 |
| rank IC x 100 | 0.33 | 0.34 |
| IC t-stat | 3.99 | 3.77 |
| P&L t-stat, gross, unsmoothed | 2.55 | 1.27 |
| Sharpe, gross, best-net half-life | 0.42 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.42 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.79** | 0.18 | -0.26 | 0.06 |
| unsmoothed (h0) | 0.72 | 0.79 | 0.18 | -0.26 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.16 | 0.05 | -0.06 | 0.11 | 0.44 | -0.04 | 0.45 | 0.01 | -0.39 | -0.36 | -0.27 | -0.27 | 0.37 | 0.42 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.72 | 0.47% | 4.04% | 32.1% |
| 2 | 0.02 | 0.52 | 0.09% | 2.47% | 19.6% |
| 5 | 0.16 | 0.67 | 0.62% | 1.81% | 14.3% |
| 10 | 0.15 | 0.60 | 0.52% | 1.32% | 10.5% |
| 20 | 0.19 | 0.45 | 0.59% | 0.57% | 4.5% |
| 40 | 0.21 | 0.42 | 0.65% | 0.42% | 3.3% |
| 60 | 0.19 | 0.39 | 0.60% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.28 | 0.24 | 0.22 | 0.10 | 0.14 | 0.07 | 0.11 | 0.08 | 0.12 | 0.20 | 0.17 | 0.22 | 0.24 | 0.21 | 0.22 | 0.13 | 0.16 | 0.12 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.06 | 0.22 | 1.06 | 0.22 | 1.48 | 1.19 |
| 2013 | 0.02 | -0.72 | -1.67 | -0.72 | -1.67 | 0.13 | -0.23 |
| 2014 | 0.45 | 1.47 | 0.63 | 1.47 | 0.63 | 0.31 | -0.03 |
| 2015 | 0.22 | 0.22 | -0.48 | 0.22 | -0.48 | 0.55 | 0.35 |
| 2016 | -0.08 | 0.42 | -0.33 | 0.42 | -0.33 | -1.70 | -1.88 |
| 2017 | 0.56 | 0.70 | -0.19 | 0.70 | -0.19 | 2.15 | 1.91 |
| 2018 | 0.78 | 2.23 | 1.36 | 2.23 | 1.36 | 2.39 | 2.15 |
| 2019 | 0.79 | 0.88 | 0.17 | 0.88 | 0.17 | -0.03 | -0.25 |
| 2020 | 0.54 | 0.29 | -0.05 | 0.29 | -0.05 | 1.06 | 0.89 |
| 2021 | -0.13 | 1.70 | 1.04 | 1.70 | 1.04 | -0.93 | -1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 46% of the gross P&L (24% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 5.31% against 4.68%).
- Against the market: long side 2.70% a year (Sharpe 0.60), short side 1.96% (Sharpe 0.38; positive = its names lagged the market); long share 58%. Raw: long 6.43%, short -1.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.26% | 0.08 | 0.20 |
| mid | 18% | 0.84% | 0.23 | 0.21 |
| high | 77% | 3.58% | 1.11 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.319% | -6.8% | 217 |
| GEF@2004-01-02 | GEF | -0.249% | -5.3% | 1152 |
| ULTA@2007-10-25 | ULTA | 0.241% | 5.2% | 922 |
| MOV@2004-01-02 | MOV | -0.237% | -5.1% | 929 |
| PSMT@2004-01-02 | PSMT | 0.236% | 5.0% | 260 |
| GES@2004-01-02 | GES | -0.228% | -4.9% | 990 |
| GIII@2004-01-02 | GIII | 0.226% | 4.8% | 1039 |
| AIR@2004-01-02 | AIR | 0.224% | 4.8% | 25 |
| STZ@2004-01-02 | STZ | 0.223% | 4.8% | 226 |
| FRAN@2011-07-22 | FRAN | -0.218% | -4.7% | 264 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.05601 | 124.5% | -6.9733% | -14.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03551 | 76.6% | 2.7194% | 5.8% |  |
| 2016-01-11 | SHLM@2004-01-02 | SHLM | -0.07954 | -24.9% | 1.9794% | 4.2% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.05020 | -38.1% | 1.9113% | 4.1% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02981 | 62.1% | 1.8515% | 4.0% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.03149 | -57.2% | -1.8002% | -3.9% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | -0.07274 | 20.4% | -1.4847% | -3.2% |  |
| 2018-06-12 | LE@2014-04-07 | LE | -0.04794 | 27.2% | -1.3055% | -2.8% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | 0.03149 | -41.1% | -1.2943% | -2.8% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | -0.03244 | 39.7% | -1.2870% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.35 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **90,547**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
