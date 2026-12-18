# r2_nw19_news_day_momentum__listonly

Main with NMOM over LIST-only days (only movers lists, wraps or 6+ ticker items), names with 10+ news days.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.40** |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.20 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.52 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -223% / 16% / -49% |
| rank IC (1 session ahead), mean | -0.0071 |
| IC information ratio, annualised | -2.02 |
| IC t-stat (Newey-West, 10 lags) | -6.93 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0071 / -6.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / -0.66% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.40 | -0.48 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.48 | -0.59 |
| residual Sharpe after momentum and reversal | -0.20 | -0.55 |
| Sharpe, gross, returns clipped at ±30% | -0.52 | -0.61 |
| rank IC x 100 | -0.71 | -0.86 |
| IC t-stat | -6.93 | -7.15 |
| P&L t-stat, gross, unsmoothed | -1.49 | -1.80 |
| Sharpe, gross, best-net half-life | -0.40 | -0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.66 |
| best-net half-life | 60 | 40 |
| style R² | 0.41 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.40 | **-0.20** | -0.40 | -0.01 | 0.40 |
| unsmoothed (h0) | -0.48 | -0.30 | -0.44 | -0.01 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.13 | 0.04 | -0.01 | -0.02 | 0.17 | -0.55 | 0.02 | -0.32 | -0.13 | 0.25 | 0.27 | 0.14 | 0.19 | -0.21 | 0.41 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | -0.48 | -2.95% | 1.24% | 9.9% |
| 2 | -0.77 | -0.47 | -2.35% | 0.67% | 5.3% |
| 5 | -0.70 | -0.45 | -2.12% | 0.53% | 4.2% |
| 10 | -0.64 | -0.41 | -1.93% | 0.45% | 3.6% |
| 20 | -0.65 | -0.43 | -1.92% | 0.40% | 3.2% |
| 40 | -0.61 | -0.40 | -1.77% | 0.36% | 2.9% |
| 60 | -0.60 | -0.40 | -1.75% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.71 | -0.69 | -0.69 | -0.68 | -0.67 | -0.67 | -0.68 | -0.67 | -0.66 | -0.66 | -0.66 | -0.64 | -0.64 | -0.65 | -0.65 | -0.65 | -0.64 | -0.65 | -0.63 | -0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.75 | -1.41 | -1.70 | -1.81 | -2.48 | -1.41 | -1.70 |
| 2013 | -0.54 | -0.91 | -1.23 | -0.60 | -1.35 | -0.91 | -1.23 |
| 2014 | -0.68 | -0.05 | -0.29 | -0.53 | -1.16 | -0.05 | -0.29 |
| 2015 | -1.34 | -1.98 | -2.17 | -1.84 | -2.26 | -1.98 | -2.17 |
| 2016 | -0.29 | 0.78 | 0.58 | 0.53 | 0.04 | 0.78 | 0.58 |
| 2017 | -0.64 | -1.22 | -1.50 | -1.39 | -2.00 | -1.22 | -1.50 |
| 2018 | -1.08 | -0.83 | -1.06 | -1.52 | -2.03 | -0.83 | -1.06 |
| 2019 | -0.50 | 0.56 | 0.39 | 0.13 | -0.28 | 0.56 | 0.39 |
| 2020 | -0.57 | -0.04 | -0.23 | 0.93 | 0.51 | -0.04 | -0.23 |
| 2021 | -0.67 | -0.09 | -0.26 | 0.04 | -0.35 | -0.09 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.40

- Top 1% of name-days: -223% of the gross P&L (16% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe -0.52 (return a year -1.45% against -1.15%).
- Against the market: long side -0.49% a year (Sharpe -0.18), short side -0.66% (Sharpe -0.24; positive = its names lagged the market); long share 43%. Raw: long 7.37%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | -0.76% | -0.67 | 0.19 |
| mid | 32% | -0.37% | -0.24 | 0.35 |
| high | 1% | -0.02% | -0.01 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.126% | -11.0% | 985 |
| PBYI@2012-10-19 | PBYI | 0.125% | -10.9% | 1821 |
| GME@2004-01-02 | GME | 0.100% | -8.7% | 2285 |
| TNDM@2013-11-14 | TNDM | -0.082% | 7.1% | 890 |
| MRNA@2018-12-07 | MRNA | 0.081% | -7.0% | 525 |
| SHOP@2015-05-21 | SHOP | -0.080% | 7.0% | 1407 |
| AVII@2004-01-02 | SRPT | 0.078% | -6.8% | 2328 |
| X@2004-01-02 | X | 0.076% | -6.6% | 2517 |
| BE@2018-07-25 | BE | 0.071% | -6.2% | 525 |
| SQ@2015-11-19 | SQ | 0.068% | -5.9% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00336 | 295.4% | 0.9940% | -8.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00306 | 168.1% | 0.5151% | -4.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00248 | 199.7% | -0.4962% | 4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00204 | 193.5% | 0.3947% | -3.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00373 | 87.3% | 0.3255% | -2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00211 | 145.0% | 0.3053% | -2.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00309 | 95.9% | 0.2961% | -2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00209 | 134.8% | 0.2819% | -2.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00320 | 85.3% | 0.2728% | -2.4% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00332 | 81.6% | -0.2709% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.48

- Top 1% of name-days: -171% of the gross P&L (16% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.67% against -1.45%).
- Against the market: long side -0.87% a year (Sharpe -0.29), short side -0.57% (Sharpe -0.21; positive = its names lagged the market); long share 60%. Raw: long 6.98%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | -0.77% | -0.67 | 0.15 |
| mid | 19% | -0.27% | -0.18 | 0.32 |
| high | 28% | -0.41% | -0.21 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.126% | -8.7% | 2285 |
| PBYI@2012-10-19 | PBYI | 0.116% | -8.0% | 1821 |
| NVAX@2004-01-02 | NVAX | 0.098% | -6.7% | 985 |
| X@2004-01-02 | X | 0.097% | -6.7% | 2517 |
| TLRY@2018-07-19 | TLRY | 0.096% | -6.6% | 588 |
| MRNA@2018-12-07 | MRNA | 0.086% | -5.9% | 525 |
| SHOP@2015-05-21 | SHOP | -0.077% | 5.3% | 1407 |
| EXAS@2004-01-02 | EXAS | -0.072% | 5.0% | 2151 |
| PCYC@2004-01-02 |  | -0.068% | 4.7% | 856 |
| CPE@2004-01-02 | CPE | 0.068% | -4.7% | 1187 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00290 | 295.4% | 0.8577% | -5.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00331 | 168.1% | 0.5568% | -3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00261 | 199.7% | -0.5206% | 3.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00191 | 193.5% | 0.3699% | -2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00266 | 134.8% | 0.3593% | -2.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00408 | 87.7% | 0.3578% | -2.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00425 | 81.6% | -0.3464% | 2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00389 | 87.3% | 0.3400% | -2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00116 | 281.1% | -0.3274% | 2.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00330 | 95.9% | 0.3161% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.75 | -0.63 | -0.78 |

## Trials

Trials in this window, every evaluation counted: **71,339**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
