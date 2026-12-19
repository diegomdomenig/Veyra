# r2_an14_rc_valuation_vs_fundamental__upx

Within upgrades: +1 with a raised target (F), -1 without one (N or V), DECAY 42 (gated z: upgraded names only).

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 12% / -38% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.38 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.35 | 0.33 |
| residual Sharpe after momentum and reversal | 0.30 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.37 |
| rank IC x 100 | 0.08 | 0.11 |
| IC t-stat | 1.84 | 2.39 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.07 |
| Sharpe, gross, best-net half-life | 0.28 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.30** | 0.13 | -0.03 | 0.07 |
| unsmoothed (h0) | 0.35 | 0.30 | 0.13 | -0.03 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | 0.10 | 0.04 | -0.05 | 0.06 | 0.43 | -0.00 | 0.17 | 0.13 | -0.19 | -0.21 | -0.19 | -0.16 | 0.15 | 0.23 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.35 | -1.38% | 1.92% | 15.3% |
| 2 | -0.44 | 0.31 | -0.93% | 1.34% | 10.7% |
| 5 | -0.33 | 0.31 | -0.68% | 1.07% | 8.5% |
| 10 | -0.24 | 0.32 | -0.47% | 0.85% | 6.7% |
| 20 | -0.21 | 0.28 | -0.39% | 0.64% | 5.1% |
| 40 | -0.16 | 0.27 | -0.27% | 0.48% | 3.8% |
| 60 | -0.12 | 0.28 | -0.20% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.08 | 0.08 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.09 | 0.07 | 0.08 | 0.08 | 0.05 | 0.05 | 0.05 | 0.06 | 0.04 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.05 | 0.15 | 1.05 | 0.15 | 0.14 | -0.26 |
| 2013 | 0.05 | 0.39 | -0.79 | 0.39 | -0.79 | 0.28 | -0.23 |
| 2014 | -0.01 | 0.26 | -0.89 | 0.26 | -0.89 | 0.26 | -0.26 |
| 2015 | 0.04 | -0.33 | -1.35 | -0.33 | -1.35 | -0.76 | -1.23 |
| 2016 | 0.02 | -0.26 | -1.24 | -0.26 | -1.24 | -2.12 | -2.55 |
| 2017 | -0.05 | 0.70 | -0.57 | 0.70 | -0.57 | 0.17 | -0.29 |
| 2018 | 0.18 | 1.31 | 0.07 | 1.31 | 0.07 | 0.01 | -0.44 |
| 2019 | 0.19 | 0.55 | -0.37 | 0.55 | -0.37 | 0.68 | 0.34 |
| 2020 | -0.14 | -0.65 | -1.38 | -0.65 | -1.38 | 1.65 | 1.33 |
| 2021 | 0.30 | 0.89 | 0.14 | 0.89 | 0.14 | 1.52 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: -3% of the gross P&L (12% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.76% against 0.79%).
- Against the market: long side 1.11% a year (Sharpe 0.54), short side -0.31% (Sharpe -0.16; positive = its names lagged the market); long share 139%. Raw: long 8.99%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.32% | 0.31 | 0.14 |
| mid | 27% | 0.21% | 0.14 | 0.30 |
| high | 33% | 0.26% | 0.15 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | 0.091% | 11.5% | 1374 |
| SNAP@2017-03-02 | SNAP | -0.088% | -11.1% | 743 |
| SN@2011-12-14 | SN | 0.085% | 10.8% | 260 |
| SAVE@2011-05-26 | SAVE | -0.081% | -10.3% | 1023 |
| APA@2004-01-02 | APA | -0.080% | -10.1% | 828 |
| XENT@2014-07-24 | XENT | 0.079% | 10.1% | 244 |
| APPN@2017-05-25 | APPN | -0.079% | -10.0% | 211 |
| CMA@2004-01-02 | CMA | -0.078% | -9.9% | 1421 |
| SQ@2015-11-19 | SQ | -0.075% | -9.6% | 800 |
| REXX@2007-07-25 | REXX | -0.074% | -9.3% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.00844 | 55.3% | -0.4662% | -5.9% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | -0.00976 | -46.1% | 0.4503% | 5.7% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00876 | 48.1% | 0.4220% | 5.3% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.00743 | 44.9% | 0.3334% | 4.2% |  |
| 2021-08-05 | VNE@2018-07-02 | VNE | 0.01170 | 28.5% | 0.3334% | 4.2% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.00457 | -71.0% | -0.3242% | -4.1% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | -0.00886 | -36.0% | 0.3188% | 4.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00294 | 106.0% | -0.3119% | -4.0% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.00995 | 30.5% | 0.3039% | 3.9% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.00643 | 46.6% | -0.2999% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.07 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **90,127**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
