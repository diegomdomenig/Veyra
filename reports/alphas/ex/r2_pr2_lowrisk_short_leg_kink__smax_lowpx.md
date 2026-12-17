# r2_pr2_lowrisk_short_leg_kink__smax_lowpx

SMAX hinge among names priced below the universe median.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.96 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.05 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 17% / 2% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 9.5% |
| cost-model cost a year | 4.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 1.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.94 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.90 | 0.84 |
| residual Sharpe after momentum and reversal | 0.96 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.97 |
| rank IC x 100 | -0.11 | -0.14 |
| IC t-stat | -0.86 | -0.96 |
| P&L t-stat, gross, unsmoothed | 2.38 | 2.22 |
| Sharpe, gross, best-net half-life | 0.96 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.29 |
| best-net half-life | 10 | 10 |
| style R² | 0.21 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.05 | **0.96** | -0.09 | 0.18 | 0.13 |
| unsmoothed (h0) | 0.90 | 0.62 | -0.03 | 0.37 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.17 | 0.02 | -0.06 | 0.01 | 0.14 | -0.22 | -0.19 | 0.02 | -0.34 | 0.10 | 0.14 | 0.08 | 0.02 | -0.01 | 0.21 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.90 | -1.79% | 3.90% | 31.0% |
| 2 | 0.09 | 1.05 | 0.21% | 2.12% | 16.8% |
| 5 | 0.28 | 1.05 | 0.65% | 1.53% | 12.1% |
| 10 | 0.32 | 0.96 | 0.72% | 1.20% | 9.5% |
| 20 | 0.22 | 0.74 | 0.52% | 0.94% | 7.4% |
| 40 | 0.04 | 0.45 | 0.10% | 0.75% | 5.9% |
| 60 | -0.06 | 0.30 | -0.15% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.11 | -0.13 | -0.14 | -0.13 | -0.17 | -0.21 | -0.25 | -0.24 | -0.26 | -0.27 | -0.28 | -0.33 | -0.35 | -0.29 | -0.33 | -0.34 | -0.36 | -0.34 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.98 | 0.99 | 2.62 | 0.26 | 1.78 | 0.99 |
| 2013 | 0.21 | -0.12 | -1.14 | -1.21 | -3.67 | -0.10 | -0.94 |
| 2014 | -0.13 | 1.08 | 0.05 | 0.34 | -2.07 | 0.90 | 0.06 |
| 2015 | -0.49 | -1.14 | -2.05 | -0.64 | -2.66 | -0.81 | -1.52 |
| 2016 | 0.23 | 1.62 | 0.75 | 1.07 | -0.85 | 1.29 | 0.59 |
| 2017 | 0.01 | 0.37 | -0.47 | -0.43 | -2.35 | 0.39 | -0.28 |
| 2018 | -0.49 | 0.17 | -0.66 | 0.24 | -1.70 | 0.17 | -0.49 |
| 2019 | -0.16 | 0.98 | 0.19 | 1.62 | -0.26 | 0.69 | 0.04 |
| 2020 | -0.02 | 3.06 | 2.56 | 2.71 | 1.88 | 2.88 | 2.44 |
| 2021 | -0.54 | 1.07 | 0.39 | 0.50 | -1.00 | 1.15 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.05

- Top 1% of name-days: -23% of the gross P&L (17% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.36% against 2.42%).
- Against the market: long side 0.99% a year (Sharpe 0.44), short side 1.45% (Sharpe 0.57; positive = its names lagged the market); long share 41%. Raw: long 8.82%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.90% | 0.59 | 0.47 |
| mid | 40% | 0.98% | 0.75 | 0.34 |
| high | 22% | 0.54% | 0.47 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.085% | -3.5% | 2179 |
| TDSC@2004-01-02 | DDD | -0.078% | -3.2% | 2434 |
| RUBI@2014-04-02 | MGNI | -0.069% | -2.8% | 773 |
| GME@2004-01-02 | GME | -0.064% | -2.6% | 2285 |
| SRNE@2013-10-25 | SRNE | 0.063% | 2.6% | 839 |
| ASPS@2009-08-10 | ASPS | 0.062% | 2.6% | 1432 |
| ECYT@2011-02-04 |  | 0.059% | 2.4% | 939 |
| CARA@2014-01-31 | CARA | 0.058% | 2.4% | 1336 |
| ZONA@2004-01-02 | RPRX | 0.057% | 2.4% | 628 |
| PBYI@2012-10-19 | PBYI | 0.055% | 2.3% | 1388 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00320 | 193.5% | -0.6182% | -2.6% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00470 | -62.9% | 0.2958% | 1.2% |  |
| 2017-03-20 | ESPR@2004-01-02 | ESPR | -0.00392 | 74.1% | -0.2903% | -1.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00313 | 87.7% | -0.2743% | -1.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00322 | 84.4% | -0.2718% | -1.1% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00474 | 56.9% | -0.2698% | -1.1% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00391 | -68.8% | 0.2691% | 1.1% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00464 | 55.7% | -0.2583% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00188 | 134.8% | -0.2535% | -1.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00293 | -84.5% | 0.2479% | 1.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: -84% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.44% against 2.37%).
- Against the market: long side 0.71% a year (Sharpe 0.31), short side 1.69% (Sharpe 0.57; positive = its names lagged the market); long share 30%. Raw: long 8.52%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.76% | 0.47 | 0.47 |
| mid | 52% | 1.24% | 0.85 | 0.33 |
| high | 16% | 0.37% | 0.31 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.087% | -3.7% | 1860 |
| OSTK@2004-01-02 | OSTK | -0.082% | -3.5% | 1750 |
| CARA@2014-01-31 | CARA | 0.080% | 3.4% | 1336 |
| THC@2004-01-02 | THC | 0.078% | 3.3% | 1608 |
| PBYI@2012-10-19 | PBYI | 0.074% | 3.1% | 1000 |
| GME@2004-01-02 | GME | -0.071% | -3.0% | 1662 |
| PCR@2004-01-02 | TPC | 0.068% | 2.9% | 2517 |
| AEL@2004-01-02 | AEL | 0.064% | 2.7% | 2517 |
| AXK@2004-01-02 | AXDX | -0.063% | -2.7% | 1256 |
| ARRY@2004-01-02 | ARRY | -0.063% | -2.7% | 1000 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00307 | 193.5% | -0.5943% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00219 | 230.9% | -0.5067% | -2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00310 | 112.4% | -0.3489% | -1.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00585 | 55.7% | -0.3257% | -1.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00491 | 64.4% | -0.3161% | -1.3% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.00567 | -54.4% | 0.3083% | 1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00304 | 98.0% | -0.2978% | -1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00331 | 87.7% | -0.2901% | -1.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00332 | 85.3% | -0.2831% | -1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00293 | 95.1% | -0.2784% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.03 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **2,312**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
