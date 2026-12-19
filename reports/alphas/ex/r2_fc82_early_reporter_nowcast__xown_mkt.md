# r2_fc82_early_reporter_nowcast__xown_mkt

N residualised each session (OLS over live names) on the firm's own last clipped revenue_sue; while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names; neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 23% / 16% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 3.69 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0106 / 3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.99 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 66% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.89.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.66 |
| residual Sharpe after momentum and reversal | 0.97 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.77 |
| rank IC x 100 | 0.27 | 0.26 |
| IC t-stat | 3.69 | 3.21 |
| P&L t-stat, gross, unsmoothed | 2.99 | 2.20 |
| Sharpe, gross, best-net half-life | 0.53 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.31 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.97** | 0.07 | -0.32 | 0.05 |
| unsmoothed (h0) | 0.82 | 0.97 | 0.07 | -0.32 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | 0.16 | 0.06 | -0.06 | 0.07 | 0.35 | 0.01 | 0.41 | -0.04 | -0.34 | -0.32 | -0.29 | -0.26 | 0.27 | 0.31 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.82 | 1.71% | 3.68% | 29.2% |
| 2 | 0.24 | 0.72 | 1.28% | 2.37% | 18.8% |
| 5 | 0.20 | 0.74 | 0.75% | 1.77% | 14.1% |
| 10 | 0.22 | 0.71 | 0.71% | 1.30% | 10.3% |
| 20 | 0.27 | 0.55 | 0.78% | 0.56% | 4.5% |
| 40 | 0.30 | 0.53 | 0.85% | 0.41% | 3.3% |
| 60 | 0.27 | 0.48 | 0.78% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.22 | 0.21 | 0.20 | 0.19 | 0.18 | 0.14 | 0.11 | 0.11 | 0.13 | 0.14 | 0.15 | 0.18 | 0.24 | 0.22 | 0.21 | 0.17 | 0.19 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.43 | -0.33 | 0.43 | -0.33 | 1.33 | 1.05 |
| 2013 | 0.04 | -0.05 | -1.00 | -0.05 | -1.00 | 0.04 | -0.34 |
| 2014 | 0.17 | 0.67 | -0.15 | 0.67 | -0.15 | -0.00 | -0.35 |
| 2015 | -0.00 | 0.19 | -0.50 | 0.19 | -0.50 | 0.11 | -0.10 |
| 2016 | 0.09 | 1.11 | 0.41 | 1.11 | 0.41 | -1.33 | -1.54 |
| 2017 | 0.56 | 1.45 | 0.72 | 1.45 | 0.72 | 2.13 | 1.90 |
| 2018 | 0.56 | 2.58 | 1.76 | 2.58 | 1.76 | 2.54 | 2.30 |
| 2019 | 0.56 | 0.95 | 0.22 | 0.95 | 0.22 | 0.24 | 0.00 |
| 2020 | 0.48 | 0.94 | 0.67 | 0.94 | 0.67 | 1.65 | 1.45 |
| 2021 | 0.07 | 0.75 | 0.13 | 0.75 | 0.13 | -1.11 | -1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 67% of the gross P&L (23% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 6.13% against 5.55%).
- Against the market: long side 3.88% a year (Sharpe 0.87), short side 1.69% (Sharpe 0.32; positive = its names lagged the market); long share 70%. Raw: long 7.68%, short -2.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 1.69% | 0.48 | 0.20 |
| mid | 19% | 1.04% | 0.29 | 0.21 |
| high | 51% | 2.83% | 0.88 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRA@2010-10-21 | VRA | 0.350% | 6.3% | 845 |
| HOME@2016-08-04 | HOME | -0.349% | -6.3% | 217 |
| LE@2014-04-07 | LE | 0.285% | 5.1% | 345 |
| GES@2004-01-02 | GES | -0.284% | -5.1% | 989 |
| PSMT@2004-01-02 | PSMT | 0.233% | 4.2% | 252 |
| AIR@2004-01-02 | AIR | 0.232% | 4.2% | 24 |
| BBBY@2004-01-02 | BBBY | 0.228% | 4.1% | 605 |
| LW@2016-11-10 | LW | 0.219% | 3.9% | 54 |
| GEF@2004-01-02 | GEF | -0.214% | -3.8% | 1149 |
| OXM@2004-01-02 | OXM | 0.203% | 3.7% | 1101 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.05976 | 124.5% | -7.4395% | -13.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.03538 | 76.6% | 2.7101% | 4.9% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.03461 | -57.2% | -1.9788% | -3.6% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.03065 | 62.1% | 1.9033% | 3.4% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.04572 | -38.1% | 1.7407% | 3.1% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.02486 | 69.1% | -1.7178% | -3.1% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | -0.03802 | -33.8% | 1.2833% | 2.3% |  |
| 2020-03-17 | RAD@2004-01-02 | RAD | 0.04217 | 29.2% | 1.2310% | 2.2% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | -0.03352 | 36.4% | -1.2215% | -2.2% |  |
| 2016-03-22 | GIII@2004-01-02 | GIII | -0.06268 | -19.4% | 1.2154% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.20 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **90,750**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
