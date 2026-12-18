# r2_ea5_surp_rev_margin_split__mar

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(margin) alone, linear decay over 42 sessions (the catalogue's doubt test).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -566% / 15% / -62% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.29 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / -0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.32 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.14 | 0.29 |
| residual Sharpe after momentum and reversal | 0.11 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.26 |
| rank IC x 100 | 0.14 | 0.12 |
| IC t-stat | 2.33 | 1.83 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.87 |
| Sharpe, gross, best-net half-life | 0.11 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.11** | 0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.14 | 0.11 | 0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.13 | -0.06 | 0.09 | 0.02 | 0.11 | 0.02 | -0.21 | 0.10 | 0.01 | 0.04 | 0.13 | 0.10 | -0.09 | 0.14 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | 0.14 | -1.96% | 1.94% | 15.4% |
| 2 | -1.18 | -0.11 | -1.66% | 1.26% | 10.0% |
| 5 | -0.85 | 0.00 | -1.10% | 0.87% | 6.9% |
| 10 | -0.61 | 0.06 | -0.78% | 0.61% | 4.9% |
| 20 | -0.45 | 0.09 | -0.59% | 0.46% | 3.7% |
| 40 | -0.36 | 0.10 | -0.49% | 0.38% | 3.0% |
| 60 | -0.31 | 0.11 | -0.44% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.10 | 0.09 | 0.05 | 0.06 | 0.08 | 0.09 | 0.07 | 0.09 | 0.11 | 0.10 | 0.09 | 0.07 | 0.06 | 0.06 | 0.04 | 0.03 | 0.00 | 0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -1.40 | -2.19 | -1.40 | -2.19 | -1.26 | -1.60 |
| 2013 | 0.42 | 2.13 | 0.07 | 2.13 | 0.07 | 1.24 | 0.62 |
| 2014 | 0.07 | 0.86 | -1.01 | 0.86 | -1.01 | 0.92 | 0.33 |
| 2015 | 0.31 | 1.72 | -0.02 | 1.72 | -0.02 | 0.68 | 0.19 |
| 2016 | 0.26 | 0.96 | -0.81 | 0.96 | -0.81 | 0.12 | -0.36 |
| 2017 | 0.36 | 1.48 | -0.50 | 1.48 | -0.50 | 0.50 | -0.06 |
| 2018 | 0.04 | 0.02 | -1.63 | 0.02 | -1.63 | -0.86 | -1.37 |
| 2019 | -0.62 | -3.45 | -4.95 | -3.45 | -4.95 | -1.24 | -1.72 |
| 2020 | -0.10 | -1.39 | -2.55 | -1.39 | -2.55 | -0.45 | -0.86 |
| 2021 | 0.67 | 1.63 | 0.51 | 1.63 | 0.51 | 1.31 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -566% of the gross P&L (15% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.18% against 0.22%).
- Against the market: long side 0.51% a year (Sharpe 0.30), short side -0.29% (Sharpe -0.18; positive = its names lagged the market); long share 236%. Raw: long 8.16%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -177% | -0.39% | -0.39 | 0.31 |
| mid | 165% | 0.36% | 0.36 | 0.32 |
| high | 112% | 0.25% | 0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVAV@2007-01-23 | AVAV | -0.076% | -34.7% | 896 |
| TITN@2007-12-06 | TITN | -0.075% | -34.2% | 373 |
| WOR@2004-01-02 | WOR | 0.063% | 28.7% | 1470 |
| VRA@2010-10-21 | VRA | -0.060% | -27.5% | 998 |
| SVU@2004-01-02 | SVU | 0.059% | 26.8% | 631 |
| WGO@2004-01-02 | WGO | 0.053% | 24.4% | 1216 |
| VRNT@2004-01-02 | VRNT | -0.052% | -24.0% | 1488 |
| GS@2004-01-02 | GS | 0.050% | 22.7% | 1596 |
| RECN@2004-01-02 | RGP | -0.049% | -22.4% | 1302 |
| APOL@2004-01-02 |  | -0.048% | -22.0% | 664 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.15840 | -3.5% | -0.5542% | -25.4% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.03579 | -13.8% | 0.4923% | 22.6% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.10430 | 4.6% | -0.4772% | -21.9% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.09338 | -5.0% | 0.4708% | 21.6% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | 0.06692 | -6.9% | -0.4612% | -21.1% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | 0.07280 | 5.7% | 0.4145% | 19.0% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | -0.00885 | 43.4% | -0.3844% | -17.6% |  |
| 2021-01-27 | PETS@2004-01-23 | PETS | -0.00959 | 33.6% | -0.3227% | -14.8% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.04506 | 6.7% | 0.3005% | 13.8% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | -0.04703 | -6.4% | 0.3003% | 13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.21 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **39,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
