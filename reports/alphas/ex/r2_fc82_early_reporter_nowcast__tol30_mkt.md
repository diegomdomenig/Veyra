# r2_fc82_early_reporter_nowcast__tol30_mkt

The main with peer period ends within 30 days of the expected one (plateau); while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names; neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 24% / 26% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0151 / 4.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.30% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 58% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.46.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.65 |
| residual Sharpe after momentum and reversal | 0.72 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.71 |
| rank IC x 100 | 0.42 | 0.42 |
| IC t-stat | 4.64 | 4.14 |
| P&L t-stat, gross, unsmoothed | 2.36 | 1.99 |
| Sharpe, gross, best-net half-life | 0.42 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.16 |
| best-net half-life | 40 | 0 |
| style R² | 0.47 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.72** | 0.19 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.77 | 0.72 | 0.19 | -0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | 0.17 | 0.06 | -0.05 | 0.09 | 0.45 | -0.01 | 0.49 | -0.02 | -0.41 | -0.39 | -0.30 | -0.31 | 0.39 | 0.47 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.77 | 1.25% | 3.52% | 27.9% |
| 2 | -0.02 | 0.41 | -0.11% | 2.24% | 17.8% |
| 5 | -0.08 | 0.38 | -0.32% | 1.70% | 13.5% |
| 10 | -0.04 | 0.43 | -0.16% | 1.52% | 12.0% |
| 20 | 0.20 | 0.43 | 0.70% | 0.54% | 4.3% |
| 40 | 0.23 | 0.42 | 0.81% | 0.41% | 3.2% |
| 60 | 0.23 | 0.41 | 0.81% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.31 | 0.23 | 0.18 | 0.17 | 0.20 | 0.22 | 0.15 | 0.15 | 0.14 | 0.18 | 0.20 | 0.16 | 0.28 | 0.22 | 0.26 | 0.15 | 0.12 | 0.15 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.72 | 0.97 | 1.72 | 0.97 | 1.44 | 1.18 |
| 2013 | 0.38 | 0.78 | 0.04 | 0.78 | 0.04 | 0.72 | 0.40 |
| 2014 | 0.43 | 0.75 | -0.17 | 0.75 | -0.17 | -0.09 | -0.40 |
| 2015 | 0.39 | 0.80 | 0.22 | 0.80 | 0.22 | 0.60 | 0.43 |
| 2016 | -0.03 | 0.24 | -0.36 | 0.24 | -0.36 | -1.82 | -1.97 |
| 2017 | 0.63 | 1.24 | 0.57 | 1.24 | 0.57 | 2.10 | 1.90 |
| 2018 | 0.80 | 2.36 | 1.67 | 2.36 | 1.67 | 2.15 | 1.94 |
| 2019 | 0.69 | -0.64 | -1.09 | -0.64 | -1.09 | -0.14 | -0.35 |
| 2020 | 0.72 | 1.45 | 1.06 | 1.45 | 1.06 | 1.61 | 1.45 |
| 2021 | -0.16 | -0.09 | -0.66 | -0.09 | -0.66 | -1.33 | -1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 22% of the gross P&L (24% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 5.28% against 4.91%).
- Against the market: long side 0.96% a year (Sharpe 0.19), short side 3.95% (Sharpe 0.88; positive = its names lagged the market); long share 20%. Raw: long 4.62%, short 0.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.95% | 0.28 | 0.19 |
| mid | 18% | 0.91% | 0.23 | 0.19 |
| high | 62% | 3.06% | 0.98 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.821% | -16.7% | 182 |
| RAD@2004-01-02 | RAD | 0.363% | 7.4% | 169 |
| SFIX@2017-11-17 | SFIX | 0.332% | 6.8% | 97 |
| GIII@2004-01-02 | GIII | 0.319% | 6.5% | 768 |
| LW@2016-11-10 | LW | 0.312% | 6.4% | 36 |
| VRA@2010-10-21 | VRA | 0.275% | 5.6% | 347 |
| AIR@2004-01-02 | AIR | 0.265% | 5.4% | 11 |
| YEXT@2017-04-13 | YEXT | -0.263% | -5.4% | 184 |
| ULTA@2007-10-25 | ULTA | 0.256% | 5.2% | 408 |
| GCO@2004-01-02 | GCO | 0.244% | 5.0% | 304 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.06032 | -57.2% | -3.4481% | -7.0% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.05503 | -40.8% | -2.2450% | -4.6% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.05020 | -34.4% | 1.7243% | 3.5% |  |
| 2020-03-18 | HIBB@2004-01-02 | HIBB | 0.05677 | -29.7% | -1.6846% | -3.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02646 | 62.1% | 1.6434% | 3.3% |  |
| 2020-03-18 | GIII@2004-01-02 | GIII | -0.04042 | -38.5% | 1.5572% | 3.2% |  |
| 2016-03-22 | GIII@2004-01-02 | GIII | -0.07473 | -19.4% | 1.4491% | 3.0% |  |
| 2018-09-07 | KFY@2004-01-02 | KFY | 0.06166 | -23.4% | -1.4458% | -2.9% |  |
| 2018-09-07 | OKTA@2017-04-07 | OKTA | 0.06821 | 19.5% | 1.3280% | 2.7% |  |
| 2020-03-17 | GIII@2004-01-02 | GIII | -0.04184 | -30.6% | 1.2809% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.39 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **90,736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
