# r2_fq66_value_remeasured_composite__small

The main score outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 6.7% |
| cost-model cost a year | 3.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / -0.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.22 |
| residual Sharpe after momentum and reversal | 0.61 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.31 |
| rank IC x 100 | 0.22 | 0.30 |
| IC t-stat | 1.78 | 2.19 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.63 |
| Sharpe, gross, best-net half-life | 0.31 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.71 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.61** | -0.58 | 0.05 | 0.33 |
| unsmoothed (h0) | 0.31 | 0.61 | -0.58 | 0.05 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | -0.42 | 0.01 | 0.05 | -0.19 | -0.54 | -0.03 | -0.43 | 0.08 | 0.42 | 0.47 | 0.62 | 0.40 | -0.40 | 0.71 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.31 | 0.33% | 0.85% | 6.7% |
| 2 | 0.05 | 0.22 | 0.23% | 0.50% | 4.0% |
| 5 | 0.01 | 0.16 | 0.05% | 0.42% | 3.3% |
| 10 | -0.03 | 0.11 | -0.14% | 0.38% | 3.0% |
| 20 | -0.07 | 0.06 | -0.33% | 0.36% | 2.8% |
| 40 | -0.11 | 0.03 | -0.47% | 0.35% | 2.7% |
| 60 | -0.12 | 0.01 | -0.54% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.19 | 0.18 | 0.17 | 0.16 | 0.15 | 0.14 | 0.14 | 0.14 | 0.13 | 0.14 | 0.13 | 0.14 | 0.13 | 0.14 | 0.13 | 0.14 | 0.14 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 1.23 | 0.74 | 1.23 | 0.74 | 1.23 | 0.74 |
| 2013 | 0.60 | 0.71 | 0.29 | 0.71 | 0.29 | 0.71 | 0.29 |
| 2014 | 0.42 | 0.30 | -0.03 | 0.30 | -0.03 | 0.30 | -0.03 |
| 2015 | 0.17 | 0.10 | -0.12 | 0.10 | -0.12 | 0.10 | -0.12 |
| 2016 | 0.76 | 2.18 | 1.94 | 2.18 | 1.94 | 2.18 | 1.94 |
| 2017 | -0.27 | -1.16 | -1.43 | -1.16 | -1.43 | -1.16 | -1.43 |
| 2018 | 0.08 | -0.23 | -0.51 | -0.23 | -0.51 | -0.23 | -0.51 |
| 2019 | -0.35 | -0.35 | -0.59 | -0.35 | -0.59 | -0.35 | -0.59 |
| 2020 | -0.68 | -0.79 | -0.95 | -0.79 | -0.95 | -0.79 | -0.95 |
| 2021 | 0.89 | 2.02 | 1.81 | 2.02 | 1.81 | 2.02 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 3% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.76% against 1.43%).
- Against the market: long side 1.54% a year (Sharpe 0.45), short side -0.11% (Sharpe -0.03; positive = its names lagged the market); long share 108%. Raw: long 9.43%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 1.65% | 0.62 | 0.63 |
| mid | -13% | -0.18% | -0.08 | 0.34 |
| high | -3% | -0.04% | -0.06 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOOT@2014-10-30 | BOOT | -0.115% | -8.1% | 1471 |
| ICPT@2012-10-11 | ICPT | -0.094% | -6.6% | 891 |
| STRP@2013-08-01 |  | -0.088% | -6.2% | 562 |
| MYGN@2004-01-02 | MYGN | 0.087% | 6.1% | 1728 |
| HEES@2006-01-31 | HEES | 0.082% | 5.7% | 2412 |
| GBX@2004-01-02 | GBX | 0.080% | 5.6% | 2306 |
| USNA@2004-01-02 | USNA | 0.079% | 5.5% | 2431 |
| OYOG@2004-01-02 | GEOS | -0.078% | -5.5% | 1298 |
| KLIC@2004-01-02 | KLIC | 0.075% | 5.2% | 2507 |
| SANM@2004-01-02 | SANM | 0.067% | 4.7% | 2090 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00223 | 281.1% | -0.6260% | -4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00233 | 230.9% | -0.5386% | -3.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00302 | 168.1% | -0.5076% | -3.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00422 | 87.7% | 0.3704% | 2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00214 | 151.2% | -0.3243% | -2.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00359 | 83.0% | 0.2981% | 2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00248 | 114.4% | -0.2834% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00212 | 130.0% | -0.2753% | -1.9% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00384 | 71.5% | -0.2747% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00150 | 172.2% | -0.2583% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | -0.05 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **78,129**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
