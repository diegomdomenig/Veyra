# r2_ea5_surp_rev_margin_split__mar_h21vs

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(margin) alone, held 21 sessions (the event study puts its drift in a+1 ... a+21), inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.01** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.00 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1831% / 22% / -839% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.45 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.22% / -0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.25 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.01 | 0.17 |
| residual Sharpe after momentum and reversal | -0.01 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.21 |
| rank IC x 100 | 0.09 | 0.10 |
| IC t-stat | 1.57 | 1.70 |
| P&L t-stat, gross, unsmoothed | 0.05 | 0.54 |
| Sharpe, gross, best-net half-life | -0.01 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.01 | **-0.01** | 0.05 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.01 | -0.01 | 0.05 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.07 | -0.09 | 0.09 | 0.03 | 0.14 | -0.01 | -0.20 | 0.11 | -0.01 | 0.02 | 0.10 | 0.08 | -0.04 | 0.14 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.45 | 0.01 | -3.71% | 3.51% | 27.9% |
| 2 | -1.42 | -0.18 | -2.63% | 2.06% | 16.4% |
| 5 | -1.28 | -0.17 | -1.75% | 1.27% | 10.1% |
| 10 | -0.95 | -0.04 | -1.08% | 0.80% | 6.4% |
| 20 | -0.75 | -0.02 | -0.84% | 0.58% | 4.6% |
| 40 | -0.62 | -0.01 | -0.72% | 0.47% | 3.7% |
| 60 | -0.56 | -0.01 | -0.67% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.06 | 0.06 | 0.05 | 0.03 | 0.06 | 0.05 | 0.04 | 0.03 | 0.02 | 0.01 | 0.02 | -0.01 | -0.03 | -0.01 | -0.02 | -0.03 | -0.02 | -0.00 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -1.79 | -2.62 | -1.79 | -2.62 | -1.71 | -2.10 |
| 2013 | 0.25 | 0.66 | -1.34 | 0.66 | -1.34 | 1.52 | 0.66 |
| 2014 | -0.02 | 0.90 | -1.04 | 0.90 | -1.04 | 0.34 | -0.55 |
| 2015 | 0.38 | 2.78 | 0.68 | 2.78 | 0.68 | 0.41 | -0.35 |
| 2016 | 0.19 | 1.46 | -0.07 | 1.46 | -0.07 | -0.25 | -0.94 |
| 2017 | 0.23 | 0.48 | -1.42 | 0.48 | -1.42 | 1.15 | 0.31 |
| 2018 | 0.12 | -0.46 | -2.31 | -0.46 | -2.31 | -0.78 | -1.49 |
| 2019 | -0.57 | -4.32 | -6.29 | -4.32 | -6.29 | -1.46 | -2.14 |
| 2020 | -0.12 | -0.23 | -1.12 | -0.23 | -1.12 | -0.40 | -0.84 |
| 2021 | 0.54 | 0.93 | -0.45 | 0.93 | -0.45 | 1.52 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.01

- Top 1% of name-days: -1831% of the gross P&L (22% of the absolute contributions); top 10 names: -839%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.04%).
- Against the market: long side 0.33% a year (Sharpe 0.12), short side -0.29% (Sharpe -0.11; positive = its names lagged the market); long share 810%. Raw: long 7.98%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1583% | -0.61% | -0.36 | 0.30 |
| mid | 1998% | 0.76% | 0.46 | 0.31 |
| high | -315% | -0.12% | -0.08 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MW@2004-01-02 | TLRD | -0.238% | -622.1% | 439 |
| WGO@2004-01-02 | WGO | 0.209% | 546.6% | 597 |
| AZZ@2004-01-02 | AZZ | -0.186% | -487.3% | 735 |
| PRGS@2004-01-02 | PRGS | 0.160% | 418.3% | 756 |
| CIEN@2004-01-02 | CIEN | -0.145% | -378.2% | 687 |
| TPNL@2018-08-10 | PAYS | -0.127% | -331.8% | 63 |
| ORCL@2004-01-02 | ORCL | 0.122% | 318.9% | 791 |
| SGH@2017-05-24 | SGH | -0.115% | -300.6% | 294 |
| GMS@2016-05-26 | GMS | -0.109% | -286.0% | 374 |
| GIII@2004-01-02 | GIII | 0.108% | 282.9% | 609 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | MW@2004-01-02 | MW | -0.04314 | 27.8% | -1.1984% | -313.7% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.07871 | -13.8% | 1.0826% | 283.3% |  |
| 2016-01-12 | SHLM@2004-01-02 | SHLM | -0.05702 | 15.1% | -0.8597% | -225.0% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.03133 | 22.2% | -0.6963% | -182.2% |  |
| 2020-07-15 | HRB@2004-01-02 | HRB | 0.05716 | 12.1% | 0.6930% | 181.4% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.02407 | 27.1% | 0.6536% | 171.1% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.15853 | -3.5% | -0.5546% | -145.2% |  |
| 2020-06-24 | LAKE@2004-01-02 | LAKE | 0.03337 | 16.3% | 0.5429% | 142.1% |  |
| 2020-04-08 | TPNL@2018-08-10 | PAYS | -0.02974 | 17.5% | -0.5217% | -136.6% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | 0.03505 | -13.8% | -0.4831% | -126.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.14 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **40,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
