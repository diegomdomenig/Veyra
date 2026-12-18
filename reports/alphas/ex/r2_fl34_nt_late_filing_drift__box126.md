# r2_fl34_nt_late_filing_drift__box126

FL34 late-filing drift: minus the sum of notice weights (1.5 NT 10-Q, 1 NT 10-K) over notices known on rows t-125 .. t (box(e, 0, 126)); others 0, sessions with no live notice NaN.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.63 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -89% / 43% / -41% |
| rank IC (1 session ahead), mean | -0.0053 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -2.74 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0032 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.96% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / 2.81% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.67 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.66 | 0.62 |
| residual Sharpe after momentum and reversal | 0.63 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.66 |
| rank IC x 100 | -0.53 | 0.10 |
| IC t-stat | -2.74 | 0.69 |
| P&L t-stat, gross, unsmoothed | 2.25 | 1.98 |
| Sharpe, gross, best-net half-life | 0.70 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.55 |
| best-net half-life | 20 | 10 |
| style R² | 0.06 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.70 | **0.63** | 0.16 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.66 | 0.59 | 0.18 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.03 | 0.04 | -0.01 | -0.07 | 0.18 | -0.00 | 0.04 | 0.09 | -0.09 | -0.09 | -0.08 | -0.09 | 0.02 | 0.06 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.45 | 0.66 | 1.79% | 0.62% | 4.9% |
| 2 | 0.45 | 0.64 | 1.79% | 0.49% | 3.9% |
| 5 | 0.48 | 0.66 | 1.91% | 0.45% | 3.6% |
| 10 | 0.53 | 0.70 | 2.03% | 0.41% | 3.3% |
| 20 | 0.53 | 0.70 | 1.96% | 0.38% | 3.0% |
| 40 | 0.48 | 0.66 | 1.63% | 0.35% | 2.8% |
| 60 | 0.44 | 0.63 | 1.39% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.53 | -0.55 | -0.57 | -0.56 | -0.57 | -0.55 | -0.56 | -0.54 | -0.54 | -0.55 | -0.53 | -0.51 | -0.51 | -0.49 | -0.47 | -0.46 | -0.48 | -0.48 | -0.48 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.03 | -0.88 | -1.06 | -0.67 | -0.91 | -0.88 | -1.06 |
| 2013 | -0.49 | 0.84 | 0.63 | 0.84 | 0.57 | 0.84 | 0.63 |
| 2014 | -1.13 | 2.27 | 2.04 | 1.99 | 1.70 | 2.27 | 2.04 |
| 2015 | -0.39 | 0.34 | 0.17 | 0.64 | 0.42 | 0.34 | 0.17 |
| 2016 | 0.26 | -0.25 | -0.44 | -0.69 | -0.92 | -0.25 | -0.44 |
| 2017 | -0.13 | 2.04 | 1.84 | 2.09 | 1.86 | 2.04 | 1.84 |
| 2018 | 0.12 | 3.26 | 3.08 | 2.92 | 2.69 | 3.26 | 3.08 |
| 2019 | 0.41 | -0.48 | -0.65 | -0.00 | -0.27 | -0.48 | -0.65 |
| 2020 | -0.60 | 1.35 | 1.21 | 0.73 | 0.55 | 1.35 | 1.21 |
| 2021 | -2.36 | -0.46 | -0.59 | -0.36 | -0.53 | -0.46 | -0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.70

- Top 1% of name-days: -89% of the gross P&L (43% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.23% against 2.60%).
- Against the market: long side -0.23% a year (Sharpe -0.14), short side 2.81% (Sharpe 0.71; positive = its names lagged the market); long share -9%. Raw: long 7.63%, short -5.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.65% | 0.60 | 0.45 |
| mid | -3% | -0.07% | -0.03 | 0.32 |
| high | 39% | 1.02% | 0.56 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.289% | -11.1% | 2517 |
| BE@2018-07-25 | BE | -0.285% | -11.0% | 547 |
| CRS@2004-01-02 | CRS | -0.267% | -10.3% | 2517 |
| GVA@2004-01-02 | GVA | -0.265% | -10.2% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.237% | 9.1% | 525 |
| CWEI@2004-01-02 |  | -0.236% | -9.1% | 1340 |
| AEGR@2010-10-22 | AEGR | 0.230% | 8.9% | 817 |
| XON@2013-08-08 |  | 0.224% | 8.6% | 1343 |
| NVAX@2004-01-02 | NVAX | -0.216% | -8.3% | 985 |
| WCC@2004-01-02 | WCC | -0.208% | -8.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02857 | 64.9% | -1.8533% | -7.1% |  |
| 2019-03-01 | XON@2013-08-08 | XON | -0.03214 | -36.5% | 1.1737% | 4.5% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.02588 | -41.2% | 1.0650% | 4.1% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.03351 | 30.5% | -1.0232% | -3.9% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02667 | -36.9% | 0.9844% | 3.8% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01967 | -49.9% | 0.9823% | 3.8% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02345 | -41.8% | 0.9794% | 3.8% |  |
| 2020-03-09 | APYw@2018-04-27 | APY | -0.02158 | -44.2% | 0.9534% | 3.7% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.02441 | -35.0% | 0.8546% | 3.3% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.02108 | 39.7% | -0.8376% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: -86% of the gross P&L (46% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.41% against 2.66%).
- Against the market: long side -0.23% a year (Sharpe -0.13), short side 2.83% (Sharpe 0.66; positive = its names lagged the market); long share -9%. Raw: long 7.64%, short -4.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.74% | 0.58 | 0.44 |
| mid | 11% | 0.29% | 0.12 | 0.32 |
| high | 24% | 0.63% | 0.31 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.294% | -11.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.281% | -10.6% | 985 |
| BE@2018-07-25 | BE | -0.281% | -10.6% | 547 |
| CRS@2004-01-02 | CRS | -0.273% | -10.3% | 2517 |
| GVA@2004-01-02 | GVA | -0.258% | -9.7% | 2517 |
| SUPN@2012-05-01 | SUPN | -0.256% | -9.6% | 1638 |
| TDSC@2004-01-02 | DDD | -0.233% | -8.8% | 2434 |
| CWEI@2004-01-02 |  | -0.232% | -8.7% | 1340 |
| AEGR@2010-10-22 | AEGR | 0.231% | 8.7% | 817 |
| PUMP@2017-03-17 | PUMP | 0.229% | 8.6% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03399 | 64.9% | -2.2049% | -8.3% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.03306 | 45.2% | -1.4946% | -5.6% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03270 | -41.2% | 1.3458% | 5.1% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02633 | -49.9% | 1.3149% | 5.0% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.03158 | -36.9% | 1.1654% | 4.4% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01799 | -62.3% | 1.1211% | 4.2% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.03173 | -35.0% | 1.1110% | 4.2% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.01728 | -57.2% | 0.9894% | 3.7% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.01872 | 52.4% | -0.9804% | -3.7% |  |
| 2018-09-24 | XON@2013-08-08 | XON | -0.02870 | 31.5% | -0.9047% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.46 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **39,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
