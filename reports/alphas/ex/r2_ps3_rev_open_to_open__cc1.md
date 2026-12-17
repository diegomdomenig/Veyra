# r2_ps3_rev_open_to_open__cc1

Benchmark: minus the close-to-close residual return of t-1 over sigma (what PS3 must beat on the close panel).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.46 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.88 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 13% / -4% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.81 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 29.1% |
| cost-model cost a year | 9.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 0.99% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.63 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.51 | 0.21 |
| residual Sharpe after momentum and reversal | 0.46 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.66 |
| rank IC x 100 | -0.00 | 0.02 |
| IC t-stat | -0.01 | 0.13 |
| P&L t-stat, gross, unsmoothed | 1.47 | 0.70 |
| Sharpe, gross, best-net half-life | 0.58 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.20 |
| best-net half-life | 20 | 40 |
| style R² | 0.67 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.82 | **0.46** | -0.11 | 0.99 | 0.84 |
| unsmoothed (h0) | 0.51 | 0.00 | 0.02 | 0.51 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | 0.03 | -0.11 | 0.06 | 0.21 | -0.42 | -0.61 | -0.14 | -0.29 | 0.17 | 0.30 | 0.21 | 0.08 | -0.09 | 0.67 | -1.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.34 | 0.51 | -15.67% | 16.92% | 134.3% |
| 2 | -1.88 | 0.82 | -7.21% | 10.12% | 80.3% |
| 5 | -0.92 | 0.82 | -3.79% | 6.91% | 54.9% |
| 10 | -0.50 | 0.77 | -2.07% | 5.04% | 40.0% |
| 20 | -0.33 | 0.58 | -1.42% | 3.66% | 29.1% |
| 40 | -0.34 | 0.32 | -1.52% | 2.69% | 21.3% |
| 60 | -0.37 | 0.17 | -1.74% | 2.28% | 18.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.01 | 0.14 | -0.20 | -0.13 | 0.01 | -0.02 | -0.01 | -0.23 | -0.10 | 0.09 | 0.10 | 0.15 | -0.14 | -0.12 | 0.05 | 0.04 | 0.01 | -0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.94 | -1.56 | 2.70 | -7.94 | 1.77 | 0.36 |
| 2013 | 0.08 | 1.49 | -2.84 | 1.40 | -11.97 | 0.48 | -1.38 |
| 2014 | -0.53 | -0.34 | -2.86 | -1.93 | -11.44 | -0.61 | -1.76 |
| 2015 | 0.23 | 0.33 | -2.05 | 0.65 | -7.03 | -0.65 | -1.64 |
| 2016 | -0.27 | 0.23 | -2.52 | 0.40 | -7.37 | 1.07 | -0.31 |
| 2017 | 0.02 | 1.20 | -2.18 | 0.46 | -9.65 | 0.80 | -0.72 |
| 2018 | 0.44 | 1.25 | -1.84 | 2.01 | -7.31 | 0.14 | -1.21 |
| 2019 | -0.60 | 0.29 | -2.50 | -1.20 | -10.17 | 1.44 | 0.10 |
| 2020 | 0.36 | 1.83 | 1.08 | 1.25 | -1.39 | 1.02 | 0.61 |
| 2021 | -0.31 | 0.53 | -0.85 | -0.08 | -4.41 | 0.84 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.82

- Top 1% of name-days: 87% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.48% against 3.38%).
- Against the market: long side 1.85% a year (Sharpe 0.82), short side 1.54% (Sharpe 0.78; positive = its names lagged the market); long share 55%. Raw: long 9.69%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.65% | 0.44 | 0.34 |
| mid | 41% | 1.37% | 0.87 | 0.34 |
| high | 40% | 1.36% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.048% | -1.4% | 2328 |
| GME@2004-01-02 | GME | -0.046% | -1.4% | 2285 |
| INSM@2004-01-02 | INSM | 0.038% | 1.1% | 2055 |
| ICPT@2004-01-02 | ICPT | -0.038% | -1.1% | 2014 |
| IPOA@2017-09-29 | SPCE | -0.033% | -1.0% | 545 |
| BZH@2004-01-02 | BZH | 0.032% | 0.9% | 2307 |
| MGNX@2013-10-10 | MGNX | 0.029% | 0.9% | 1742 |
| CLF@2004-01-02 | CLF | -0.028% | -0.8% | 2223 |
| OSTK@2004-01-02 | OSTK | -0.028% | -0.8% | 2181 |
| CVI@2007-10-23 | CVI | -0.027% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00232 | 199.7% | -0.4634% | -1.4% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00145 | 281.1% | -0.4077% | -1.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00672 | -41.2% | 0.2768% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00156 | 171.6% | 0.2680% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00184 | 134.8% | -0.2476% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00207 | 95.2% | -0.1974% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00141 | 130.4% | 0.1834% | 0.5% |  |
| 2019-12-03 | CLVS@2011-11-16 | CLVS | -0.00573 | -29.0% | 0.1659% | 0.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00233 | 67.9% | -0.1580% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00110 | 140.1% | 0.1539% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 47% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.47% against 1.50%).
- Against the market: long side 0.72% a year (Sharpe 0.45), short side 0.78% (Sharpe 0.55; positive = its names lagged the market); long share 48%. Raw: long 8.57%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.58% | 0.48 | 0.34 |
| mid | 33% | 0.50% | 0.38 | 0.34 |
| high | 28% | 0.42% | 0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.091% | -6.0% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.034% | -2.3% | 2013 |
| LCI@2004-01-02 | LCI | 0.029% | 2.0% | 1639 |
| WATT@2014-03-28 | WATT | 0.028% | 1.9% | 669 |
| ZAGG@2009-11-10 | ZAGG | 0.028% | 1.9% | 1087 |
| ACHC@2011-11-01 | ACHC | 0.027% | 1.8% | 2266 |
| BWS@2004-01-02 | CAL | 0.026% | 1.8% | 2517 |
| GDP@2004-01-02 | GDP | -0.026% | -1.7% | 755 |
| NAHC@2005-04-21 | HOLI | 0.025% | 1.7% | 2390 |
| CHRS@2014-11-06 | CHRS | 0.025% | 1.7% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00093 | 281.1% | -0.2605% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00095 | 230.9% | -0.2198% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00112 | 168.1% | 0.1877% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00096 | 193.5% | 0.1858% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00103 | 171.6% | 0.1766% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00156 | 103.9% | -0.1617% | -1.1% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00081 | 188.8% | 0.1538% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00114 | 134.8% | -0.1532% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00085 | 145.0% | 0.1232% | 0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00097 | 124.5% | 0.1212% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.05 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
