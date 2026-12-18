# r2_xs19_ea_drift_short_response__disagree_rev

As __disagree with S from revenue_sue only.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 22% / 5% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 4.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.81% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.26% / 0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.85 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.96 | 0.83 |
| residual Sharpe after momentum and reversal | 0.87 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.88 |
| rank IC x 100 | 0.25 | 0.26 |
| IC t-stat | 4.60 | 4.17 |
| P&L t-stat, gross, unsmoothed | 2.83 | 2.50 |
| Sharpe, gross, best-net half-life | 0.79 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.87** | 0.42 | 0.02 | 0.23 |
| unsmoothed (h0) | 0.96 | 0.87 | 0.42 | 0.02 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.26 | 0.06 | -0.07 | 0.12 | 0.61 | -0.07 | 0.53 | 0.01 | -0.43 | -0.41 | -0.32 | -0.33 | 0.54 | 0.67 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.96 | 0.48% | 3.13% | 24.8% |
| 2 | 0.36 | 0.94 | 1.36% | 1.92% | 15.2% |
| 5 | 0.34 | 0.78 | 1.16% | 1.25% | 9.9% |
| 10 | 0.45 | 0.79 | 1.45% | 0.81% | 6.5% |
| 20 | 0.54 | 0.80 | 1.68% | 0.57% | 4.5% |
| 40 | 0.58 | 0.80 | 1.78% | 0.42% | 3.4% |
| 60 | 0.59 | 0.79 | 1.81% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.28 | 0.31 | 0.31 | 0.31 | 0.29 | 0.25 | 0.24 | 0.22 | 0.20 | 0.22 | 0.18 | 0.16 | 0.16 | 0.12 | 0.11 | 0.15 | 0.16 | 0.18 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.05 | -0.92 | 0.05 | -0.92 | 0.89 | 0.59 |
| 2013 | -0.03 | -0.88 | -2.12 | -0.88 | -2.12 | -1.50 | -1.89 |
| 2014 | 0.11 | 1.16 | 0.02 | 1.16 | 0.02 | 1.95 | 1.63 |
| 2015 | 0.41 | 1.77 | 0.85 | 1.77 | 0.85 | 1.39 | 1.15 |
| 2016 | 0.21 | -1.80 | -2.73 | -1.80 | -2.73 | -1.49 | -1.70 |
| 2017 | 0.54 | 4.56 | 3.46 | 4.56 | 3.46 | 3.17 | 2.93 |
| 2018 | 0.21 | 1.05 | -0.06 | 1.05 | -0.06 | 2.25 | 2.01 |
| 2019 | 0.28 | 0.96 | 0.11 | 0.96 | 0.11 | -0.29 | -0.51 |
| 2020 | 0.43 | 2.15 | 1.64 | 2.15 | 1.64 | 1.61 | 1.48 |
| 2021 | 0.30 | 0.40 | -0.30 | 0.40 | -0.30 | 0.11 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 61% of the gross P&L (22% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.78% against 3.86%).
- Against the market: long side 2.20% a year (Sharpe 0.62), short side 1.68% (Sharpe 0.63; positive = its names lagged the market); long share 57%. Raw: long 10.06%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.71% | 0.35 | 0.28 |
| mid | 68% | 2.62% | 1.09 | 0.33 |
| high | 14% | 0.53% | 0.21 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.298% | -7.7% | 592 |
| HOME@2016-08-04 | HOME | 0.198% | 5.1% | 149 |
| PRGS@2004-01-02 | PRGS | -0.164% | -4.3% | 630 |
| HELE@2004-01-02 | HELE | 0.163% | 4.2% | 480 |
| KMRT@2004-01-02 | SHLD | 0.161% | 4.2% | 449 |
| LULU@2007-07-30 | LULU | 0.149% | 3.9% | 491 |
| WDAY@2012-10-12 | WDAY | 0.142% | 3.7% | 625 |
| NMBL@2013-12-13 | NMBL | -0.140% | -3.6% | 180 |
| ORCL@2004-01-02 | ORCL | -0.134% | -3.5% | 578 |
| WGO@2004-01-02 | WGO | 0.131% | 3.4% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-13 | GME@2004-01-02 | GME | -0.02356 | 57.4% | -1.3524% | -3.5% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | -0.09184 | -13.8% | 1.2656% | 3.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01122 | 98.0% | 1.0991% | 2.9% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.03974 | 24.8% | -0.9861% | -2.6% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.02121 | 42.6% | 0.9034% | 2.3% |  |
| 2012-07-06 | RHAT@2004-01-02 | RHT | 0.12084 | -6.6% | -0.7954% | -2.1% |  |
| 2012-06-29 | RHAT@2004-01-02 | RHT | 0.10588 | 7.2% | 0.7637% | 2.0% |  |
| 2012-07-13 | RHAT@2004-01-02 | RHT | 0.18752 | 4.0% | 0.7429% | 1.9% |  |
| 2015-04-27 | AKN@2004-11-24 | AKRX | 0.03244 | -22.0% | -0.7130% | -1.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00821 | 85.3% | 0.7000% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.33 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **35,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
