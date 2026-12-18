# r2_fl34_nt_late_filing_drift__bin_d21

FL34 late-filing drift, plain: -1 for a firm with an NT 10-K / NT 10-Q notice (known by 15:30, member on the known day) known on rows t-146 .. t-21 (entered 21 sessions after the notice, held 126); others 0, sessions with none NaN.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.66 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 45% / -35% |
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.54 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0060 / -1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.31 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 2.18% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / 3.12% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.68 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.69 | 0.64 |
| residual Sharpe after momentum and reversal | 0.66 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.66 |
| rank IC x 100 | -0.48 | 0.08 |
| IC t-stat | -2.54 | 0.50 |
| P&L t-stat, gross, unsmoothed | 2.31 | 2.07 |
| Sharpe, gross, best-net half-life | 0.71 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.56 |
| best-net half-life | 5 | 5 |
| style R² | 0.05 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.71 | **0.66** | 0.15 | 0.00 | 0.03 |
| unsmoothed (h0) | 0.69 | 0.62 | 0.15 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.03 | 0.05 | -0.02 | -0.07 | 0.15 | 0.01 | 0.05 | 0.08 | -0.09 | -0.09 | -0.08 | -0.09 | 0.01 | 0.05 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.69 | 2.01% | 0.62% | 4.9% |
| 2 | 0.53 | 0.71 | 2.18% | 0.50% | 3.9% |
| 5 | 0.54 | 0.71 | 2.18% | 0.45% | 3.6% |
| 10 | 0.52 | 0.69 | 2.04% | 0.41% | 3.3% |
| 20 | 0.48 | 0.65 | 1.80% | 0.38% | 3.0% |
| 40 | 0.41 | 0.59 | 1.39% | 0.35% | 2.8% |
| 60 | 0.36 | 0.55 | 1.14% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.45 | -0.45 | -0.46 | -0.44 | -0.45 | -0.46 | -0.45 | -0.45 | -0.47 | -0.48 | -0.47 | -0.48 | -0.45 | -0.46 | -0.46 | -0.45 | -0.45 | -0.47 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.84 | -0.79 | -0.96 | -0.62 | -0.84 | -0.79 | -0.96 |
| 2013 | -0.44 | 0.71 | 0.49 | 0.52 | 0.25 | 0.71 | 0.49 |
| 2014 | -0.80 | 2.32 | 2.09 | 2.53 | 2.25 | 2.32 | 2.09 |
| 2015 | -0.29 | 0.26 | 0.08 | 0.05 | -0.17 | 0.26 | 0.08 |
| 2016 | 0.35 | 0.01 | -0.18 | -0.28 | -0.51 | 0.01 | -0.18 |
| 2017 | -0.09 | 2.04 | 1.84 | 2.24 | 2.00 | 2.04 | 1.84 |
| 2018 | 0.09 | 3.34 | 3.15 | 3.26 | 3.03 | 3.34 | 3.15 |
| 2019 | 0.04 | -0.67 | -0.82 | -0.60 | -0.78 | -0.67 | -0.82 |
| 2020 | -0.39 | 1.62 | 1.46 | 1.65 | 1.48 | 1.62 | 1.46 |
| 2021 | -2.38 | -0.46 | -0.60 | -0.50 | -0.67 | -0.46 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.71

- Top 1% of name-days: -72% of the gross P&L (45% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.52% against 2.88%).
- Against the market: long side -0.25% a year (Sharpe -0.15), short side 3.12% (Sharpe 0.73; positive = its names lagged the market); long share -9%. Raw: long 7.62%, short -4.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.91% | 0.62 | 0.44 |
| mid | -5% | -0.14% | -0.06 | 0.32 |
| high | 39% | 1.11% | 0.56 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRS@2004-01-02 | CRS | -0.299% | -10.4% | 2517 |
| FLR@2004-01-02 | FLR | -0.284% | -9.8% | 2517 |
| GVA@2004-01-02 | GVA | -0.261% | -9.1% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.256% | 8.9% | 817 |
| XON@2013-08-08 |  | 0.254% | 8.8% | 1343 |
| NVAX@2004-01-02 | NVAX | -0.246% | -8.5% | 985 |
| TERP@2014-07-18 |  | -0.220% | -7.6% | 1281 |
| MDP@2004-01-02 |  | 0.219% | 7.6% | 2517 |
| WCC@2004-01-02 | WCC | -0.213% | -7.4% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.202% | -7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03414 | 64.9% | -2.2147% | -7.7% |  |
| 2019-03-01 | XON@2013-08-08 | XON | -0.04452 | -36.5% | 1.6254% | 5.6% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.04779 | 30.5% | -1.4592% | -5.1% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03003 | -41.2% | 1.2359% | 4.3% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.03167 | -36.9% | 1.1689% | 4.1% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | -0.02809 | 40.6% | -1.1406% | -4.0% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01646 | -62.3% | 1.0261% | 3.6% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.02829 | -35.0% | 0.9904% | 3.4% |  |
| 2020-03-24 | APYw@2018-04-27 | APY | -0.02545 | 38.7% | -0.9861% | -3.4% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.01705 | -57.2% | 0.9762% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: -73% of the gross P&L (46% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 2.62% against 2.88%).
- Against the market: long side -0.23% a year (Sharpe -0.14), short side 3.08% (Sharpe 0.70; positive = its names lagged the market); long share -8%. Raw: long 7.64%, short -4.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.97% | 0.61 | 0.44 |
| mid | 3% | 0.09% | 0.04 | 0.32 |
| high | 28% | 0.82% | 0.40 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.332% | -11.5% | 2517 |
| CRS@2004-01-02 | CRS | -0.293% | -10.2% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.277% | -9.6% | 985 |
| GVA@2004-01-02 | GVA | -0.274% | -9.5% | 2517 |
| BE@2018-07-25 | BE | -0.267% | -9.3% | 547 |
| MDP@2004-01-02 |  | 0.265% | 9.2% | 2517 |
| XON@2013-08-08 |  | 0.249% | 8.6% | 1343 |
| PUMP@2017-03-17 | PUMP | 0.226% | 7.9% | 525 |
| TERP@2014-07-18 |  | -0.216% | -7.5% | 1281 |
| TSLA@2010-06-29 | TSLA | -0.214% | -7.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03459 | 64.9% | -2.2438% | -7.8% |  |
| 2019-03-25 | AVYA@2018-01-17 | AVYA | -0.06620 | 32.6% | -2.1550% | -7.5% |  |
| 2019-03-01 | XON@2013-08-08 | XON | -0.04454 | -36.5% | 1.6264% | 5.7% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.04784 | 30.5% | -1.4607% | -5.1% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.03110 | -41.2% | 1.2798% | 4.5% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.03377 | -36.9% | 1.2465% | 4.3% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | -0.02987 | 40.6% | -1.2128% | -4.2% |  |
| 2018-10-26 | FLEX@2004-01-02 | FLEX | -0.03193 | -35.0% | 1.1179% | 3.9% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.02774 | 39.7% | -1.1022% | -3.8% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01731 | -62.3% | 1.0789% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.41 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **40,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
