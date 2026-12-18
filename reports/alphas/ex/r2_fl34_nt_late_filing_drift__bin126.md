# r2_fl34_nt_late_filing_drift__bin126

FL34 late-filing drift, plain: -1 for a firm with an NT 10-K / NT 10-Q notice (known by 15:30, member on the known day) known on rows t-125 .. t (held 126 sessions); others 0, sessions with none NaN.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.63 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -89% / 43% / -42% |
| rank IC (1 session ahead), mean | -0.0053 |
| IC information ratio, annualised | -0.85 |
| IC t-stat (Newey-West, 10 lags) | -2.74 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0044 / -0.96 |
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
| 0.01 | -0.02 | -0.03 | 0.03 | -0.01 | -0.07 | 0.18 | -0.00 | 0.04 | 0.09 | -0.09 | -0.09 | -0.08 | -0.09 | 0.02 | 0.06 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.66 | 1.79% | 0.62% | 4.9% |
| 2 | 0.45 | 0.63 | 1.78% | 0.49% | 3.9% |
| 5 | 0.48 | 0.66 | 1.91% | 0.45% | 3.6% |
| 10 | 0.52 | 0.70 | 2.03% | 0.42% | 3.3% |
| 20 | 0.53 | 0.70 | 1.96% | 0.38% | 3.0% |
| 40 | 0.48 | 0.66 | 1.62% | 0.35% | 2.8% |
| 60 | 0.44 | 0.63 | 1.39% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.53 | -0.55 | -0.57 | -0.56 | -0.57 | -0.55 | -0.56 | -0.54 | -0.54 | -0.55 | -0.53 | -0.51 | -0.51 | -0.49 | -0.47 | -0.46 | -0.48 | -0.48 | -0.48 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.03 | -0.87 | -1.05 | -0.67 | -0.90 | -0.87 | -1.05 |
| 2013 | -0.50 | 0.84 | 0.62 | 0.83 | 0.56 | 0.84 | 0.62 |
| 2014 | -1.13 | 2.27 | 2.05 | 1.98 | 1.70 | 2.27 | 2.05 |
| 2015 | -0.39 | 0.33 | 0.16 | 0.63 | 0.41 | 0.33 | 0.16 |
| 2016 | 0.26 | -0.25 | -0.44 | -0.69 | -0.93 | -0.25 | -0.44 |
| 2017 | -0.13 | 2.05 | 1.85 | 2.09 | 1.86 | 2.05 | 1.85 |
| 2018 | 0.12 | 3.27 | 3.09 | 2.92 | 2.70 | 3.27 | 3.09 |
| 2019 | 0.41 | -0.48 | -0.65 | 0.00 | -0.26 | -0.48 | -0.65 |
| 2020 | -0.59 | 1.35 | 1.20 | 0.72 | 0.54 | 1.35 | 1.20 |
| 2021 | -2.36 | -0.46 | -0.60 | -0.37 | -0.53 | -0.46 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.70

- Top 1% of name-days: -89% of the gross P&L (43% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.22% against 2.59%).
- Against the market: long side -0.23% a year (Sharpe -0.14), short side 2.81% (Sharpe 0.71; positive = its names lagged the market); long share -9%. Raw: long 7.63%, short -5.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 1.65% | 0.59 | 0.45 |
| mid | -3% | -0.07% | -0.03 | 0.32 |
| high | 39% | 1.02% | 0.56 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.288% | -11.1% | 2517 |
| BE@2018-07-25 | BE | -0.286% | -11.0% | 547 |
| CRS@2004-01-02 | CRS | -0.268% | -10.3% | 2517 |
| GVA@2004-01-02 | GVA | -0.264% | -10.2% | 2517 |
| CWEI@2004-01-02 |  | -0.238% | -9.2% | 1340 |
| PUMP@2017-03-17 | PUMP | 0.235% | 9.1% | 525 |
| AEGR@2010-10-22 | AEGR | 0.231% | 8.9% | 817 |
| XON@2013-08-08 |  | 0.224% | 8.6% | 1343 |
| NVAX@2004-01-02 | NVAX | -0.216% | -8.3% | 985 |
| WCC@2004-01-02 | WCC | -0.208% | -8.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02860 | 64.9% | -1.8551% | -7.2% |  |
| 2019-03-01 | XON@2013-08-08 | XON | -0.03216 | -36.5% | 1.1740% | 4.5% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.02583 | -41.2% | 1.0631% | 4.1% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.03331 | 30.5% | -1.0171% | -3.9% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02666 | -36.9% | 0.9838% | 3.8% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.01949 | -49.9% | 0.9732% | 3.8% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02328 | -41.8% | 0.9721% | 3.8% |  |
| 2020-03-09 | APYw@2018-04-27 | APY | -0.02152 | -44.2% | 0.9507% | 3.7% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.02456 | -35.0% | 0.8598% | 3.3% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.02090 | 39.7% | -0.8303% | -3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: -86% of the gross P&L (46% of the absolute contributions); top 10 names: -62%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.41% against 2.66%).
- Against the market: long side -0.23% a year (Sharpe -0.13), short side 2.83% (Sharpe 0.66; positive = its names lagged the market); long share -9%. Raw: long 7.64%, short -4.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.73% | 0.58 | 0.44 |
| mid | 11% | 0.29% | 0.12 | 0.32 |
| high | 24% | 0.64% | 0.31 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.292% | -11.0% | 2517 |
| BE@2018-07-25 | BE | -0.282% | -10.6% | 547 |
| NVAX@2004-01-02 | NVAX | -0.282% | -10.6% | 985 |
| CRS@2004-01-02 | CRS | -0.274% | -10.3% | 2517 |
| SUPN@2012-05-01 | SUPN | -0.256% | -9.7% | 1638 |
| GVA@2004-01-02 | GVA | -0.256% | -9.6% | 2517 |
| TDSC@2004-01-02 | DDD | -0.234% | -8.8% | 2434 |
| CWEI@2004-01-02 |  | -0.234% | -8.8% | 1340 |
| AEGR@2010-10-22 | AEGR | 0.231% | 8.7% | 817 |
| PUMP@2017-03-17 | PUMP | 0.227% | 8.6% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03401 | 64.9% | -2.2063% | -8.3% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.03305 | 45.2% | -1.4944% | -5.6% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03274 | -41.2% | 1.3473% | 5.1% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.02631 | -49.9% | 1.3136% | 5.0% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.03156 | -36.9% | 1.1647% | 4.4% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01797 | -62.3% | 1.1202% | 4.2% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.03193 | -35.0% | 1.1179% | 4.2% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.01729 | -57.2% | 0.9900% | 3.7% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.01865 | 52.4% | -0.9768% | -3.7% |  |
| 2018-09-24 | XON@2013-08-08 | XON | -0.02875 | 31.5% | -0.9062% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.46 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **40,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
