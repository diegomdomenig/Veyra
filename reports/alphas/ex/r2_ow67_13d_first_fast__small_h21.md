# r2_ow67_13d_first_fast__small_h21

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, H = 21.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.24 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.35 / -0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -401% / 42% / -69% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0747 / -3.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -1.76% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.81% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | -0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.39 | -0.45 |
| residual Sharpe after momentum and reversal | -0.24 | -0.29 |
| Sharpe, gross, returns clipped at ±30% | -0.35 | -0.32 |
| rank IC x 100 | 0.53 | -0.16 |
| IC t-stat | 2.27 | -1.03 |
| P&L t-stat, gross, unsmoothed | -1.32 | -1.51 |
| Sharpe, gross, best-net half-life | -0.24 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.24 | **-0.24** | -0.11 | 0.06 | 0.02 |
| unsmoothed (h0) | -0.39 | -0.28 | -0.13 | -0.24 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | -0.04 | 0.00 | 0.02 | 0.01 | -0.11 | -0.04 | -0.07 | -0.02 | 0.05 | 0.05 | 0.01 | 0.07 | -0.00 | 0.02 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.39 | -5.60% | 2.03% | 16.1% |
| 2 | -0.61 | -0.41 | -5.12% | 1.43% | 11.4% |
| 5 | -0.52 | -0.34 | -3.76% | 1.08% | 8.6% |
| 10 | -0.45 | -0.27 | -2.73% | 0.83% | 6.6% |
| 20 | -0.47 | -0.30 | -2.43% | 0.63% | 5.0% |
| 40 | -0.43 | -0.27 | -1.96% | 0.51% | 4.0% |
| 60 | -0.41 | -0.24 | -1.76% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.50 | 0.48 | 0.54 | 0.60 | 0.61 | 0.62 | 0.69 | 0.81 | 0.91 | 0.84 | 0.86 | 0.87 | 0.78 | 0.78 | 0.82 | 0.76 | 0.76 | 0.66 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.80 | -0.80 | -1.00 | -2.20 | -2.54 | -0.80 | -1.00 |
| 2013 | 0.64 | -1.44 | -1.66 | -0.38 | -0.76 | -1.44 | -1.66 |
| 2014 | 1.13 | 1.25 | 1.00 | 1.53 | 1.24 | 1.25 | 1.00 |
| 2015 | 0.70 | -0.79 | -0.98 | 0.06 | -0.24 | -0.79 | -0.98 |
| 2016 | -0.67 | 1.48 | 1.32 | 0.81 | 0.60 | 1.48 | 1.32 |
| 2017 | 0.67 | 0.20 | 0.04 | 0.01 | -0.28 | 0.20 | 0.04 |
| 2018 | -0.40 | 0.22 | 0.02 | 0.06 | -0.25 | 0.22 | 0.02 |
| 2019 | 0.86 | -0.96 | -1.12 | -1.47 | -1.79 | -0.96 | -1.12 |
| 2020 | 1.19 | -1.57 | -1.71 | -1.34 | -1.51 | -1.57 | -1.71 |
| 2021 | 1.83 | 0.11 | 0.00 | -1.42 | -1.69 | 0.11 | 0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.24

- Top 1% of name-days: -401% of the gross P&L (42% of the absolute contributions); top 10 names: -69%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -1.37% against -1.05%).
- Against the market: long side -0.81% a year (Sharpe -0.18), short side -0.18% (Sharpe -0.10; positive = its names lagged the market); long share 82%. Raw: long 6.99%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | -0.46% | -0.13 | 0.50 |
| mid | 50% | -0.53% | -0.19 | 0.33 |
| high | 6% | -0.06% | -0.05 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.426% | -40.6% | 1340 |
| IPOA@2017-09-29 | SPCE | 0.370% | -35.3% | 545 |
| SIEN@2014-10-29 | SIEN | -0.275% | 26.2% | 292 |
| AXON@2015-06-11 | AXON | -0.253% | 24.2% | 191 |
| GLNG@2004-01-02 | GLNG | 0.237% | -22.6% | 2517 |
| DESP@2017-09-20 | DESP | 0.219% | -20.9% | 442 |
| CSU@2004-01-02 | CSU | -0.217% | 20.7% | 796 |
| DNJR@2018-03-20 | BTBT | 0.216% | -20.6% | 190 |
| REZI@2018-10-29 | REZI | -0.215% | 20.5% | 103 |
| ATRO@2004-01-02 | ATRO | 0.211% | -20.2% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.04015 | 109.7% | 4.4041% | -42.1% |  |
| 2021-07-28 | DNJR@2018-03-20 | BTBT | 0.03822 | 35.8% | 1.3692% | -13.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00808 | 168.1% | 1.3577% | -13.0% |  |
| 2019-03-13 | SIEN@2014-10-29 | SIEN | 0.04632 | -28.6% | -1.3268% | 12.7% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.01817 | -72.3% | -1.3138% | 12.5% |  |
| 2021-07-27 | DNJR@2018-03-20 | BTBT | 0.03898 | -33.6% | -1.3097% | 12.5% |  |
| 2015-02-06 | RENT@2004-01-02 | RENT | 0.04234 | -29.7% | -1.2569% | 12.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.01619 | 76.6% | 1.2396% | -11.8% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | 0.01864 | 65.4% | 1.2191% | -11.6% |  |
| 2019-12-09 | IPOA@2017-09-29 | SPCE | 0.07630 | 16.0% | 1.2191% | -11.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.39

- Top 1% of name-days: 4% of the gross P&L (52% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.35 (return a year -2.96% against -3.32%).
- Against the market: long side -3.63% a year (Sharpe -0.42), short side 0.37% (Sharpe 0.12; positive = its names lagged the market); long share 111%. Raw: long 3.68%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | -0.72% | -0.11 | 0.43 |
| mid | 72% | -2.41% | -0.38 | 0.33 |
| high | 6% | -0.19% | -0.12 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.730% | 52.1% | 2441 |
| NCS@2004-01-02 | CNR | -0.985% | 29.6% | 682 |
| CWEI@2004-01-02 |  | 0.736% | -22.2% | 1293 |
| GORO@2010-08-30 | GORO | -0.641% | 19.3% | 477 |
| GLNG@2004-01-02 | GLNG | -0.602% | 18.1% | 2441 |
| BSFT@2010-06-16 |  | 0.490% | -14.8% | 1498 |
| CRSP@2016-10-19 | CRSP | 0.463% | -14.0% | 943 |
| CBEY@2005-11-02 |  | 0.435% | -13.1% | 602 |
| BLOX@2012-04-20 |  | 0.429% | -12.9% | 897 |
| STRP@2013-08-01 |  | 0.419% | -12.6% | 560 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | -24.6% |  |
| 2020-03-12 | PDX@2004-01-02 | MD | 0.34786 | -13.3% | -4.6249% | 13.9% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.05884 | -73.9% | -4.3480% | 13.1% |  |
| 2014-04-21 | CBEY@2005-11-02 | CBEY | 0.11052 | 38.6% | 4.2614% | -12.8% |  |
| 2020-03-16 | PDX@2004-01-02 | MD | 0.36851 | -11.0% | -4.0425% | 12.2% |  |
| 2020-03-17 | PDX@2004-01-02 | MD | 0.38274 | -9.5% | -3.6224% | 10.9% |  |
| 2018-12-04 | NCS@2004-01-02 | NCS | 0.34022 | -9.9% | -3.3703% | 10.2% |  |
| 2020-04-07 | GLNG@2004-01-02 | GLNG | 0.13918 | -24.1% | -3.3539% | 10.1% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.18581 | 17.3% | 3.2108% | -9.7% |  |
| 2014-11-05 | BSFT@2010-06-16 | BSFT | 0.17407 | 17.8% | 3.0922% | -9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.30 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **54,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
