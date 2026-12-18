# r2_ow67_13d_first_fast__decay10

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; DECAY(v, K, 10).

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.28** |
| Sharpe, gross, unsmoothed | -0.59 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.21 / -0.53 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.24 / -0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -182% / 48% / -33% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.52 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.1455 / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.80 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -2.94% |
| daily turnover | 9.1% |
| cost-model cost a year | 5.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.91% / -0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.28 | -0.25 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.59 | -0.67 |
| residual Sharpe after momentum and reversal | -0.21 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | -0.24 | -0.25 |
| rank IC x 100 | 0.61 | -0.20 |
| IC t-stat | 2.52 | -1.22 |
| P&L t-stat, gross, unsmoothed | -1.80 | -2.00 |
| Sharpe, gross, best-net half-life | -0.28 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.44 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.28 | **-0.21** | -0.17 | -0.03 | 0.02 |
| unsmoothed (h0) | -0.59 | -0.53 | -0.09 | -0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | -0.06 | 0.03 | -0.01 | -0.02 | -0.13 | -0.02 | -0.05 | 0.03 | 0.07 | 0.06 | 0.01 | 0.07 | -0.05 | 0.03 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | -0.59 | -9.22% | 3.76% | 29.9% |
| 2 | -0.80 | -0.48 | -6.53% | 2.35% | 18.7% |
| 5 | -0.58 | -0.30 | -3.88% | 1.62% | 12.8% |
| 10 | -0.53 | -0.28 | -2.94% | 1.15% | 9.1% |
| 20 | -0.62 | -0.38 | -2.79% | 0.81% | 6.4% |
| 40 | -0.72 | -0.51 | -2.90% | 0.60% | 4.8% |
| 60 | -0.77 | -0.57 | -2.98% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.49 | 0.35 | 0.40 | 0.29 | 0.30 | 0.29 | 0.38 | 0.62 | 0.55 | 0.60 | 0.64 | 0.60 | 0.54 | 0.42 | 0.43 | 0.35 | 0.36 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.31 | -0.66 | -2.03 | -2.55 | -0.31 | -0.66 |
| 2013 | 0.69 | -0.52 | -0.87 | -0.93 | -1.46 | -0.52 | -0.87 |
| 2014 | 1.13 | 0.60 | 0.28 | -0.38 | -1.04 | 0.60 | 0.28 |
| 2015 | 0.82 | 0.40 | 0.12 | 0.24 | -0.26 | 0.40 | 0.12 |
| 2016 | -0.64 | 1.84 | 1.59 | 1.70 | 1.25 | 1.84 | 1.59 |
| 2017 | 0.17 | -1.48 | -1.73 | -0.83 | -1.25 | -1.48 | -1.73 |
| 2018 | -0.14 | 1.03 | 0.75 | 0.72 | 0.26 | 1.03 | 0.75 |
| 2019 | 0.80 | -0.88 | -1.12 | -1.28 | -1.70 | -0.88 | -1.12 |
| 2020 | 0.96 | -0.98 | -1.14 | -1.78 | -2.09 | -0.98 | -1.14 |
| 2021 | 2.28 | -1.75 | -1.99 | -1.02 | -1.47 | -1.75 | -1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.28

- Top 1% of name-days: -182% of the gross P&L (48% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -1.28% against -1.54%).
- Against the market: long side -0.91% a year (Sharpe -0.16), short side -0.59% (Sharpe -0.25; positive = its names lagged the market); long share 60%. Raw: long 6.92%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.25% | -0.07 | 0.33 |
| mid | 81% | -1.24% | -0.26 | 0.36 |
| high | 3% | -0.05% | -0.02 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.553% | -36.0% | 1340 |
| FLGT@2016-09-29 | FLGT | 0.499% | -32.5% | 442 |
| FD@2004-01-02 | M | 0.406% | -26.4% | 2496 |
| TRNE@2019-05-03 | DM | -0.346% | 22.5% | 232 |
| AXON@2015-06-11 | AXON | -0.341% | 22.2% | 191 |
| PDX@2004-01-02 | MD | -0.314% | 20.4% | 2517 |
| WGO@2004-01-02 | WGO | 0.299% | -19.4% | 2014 |
| STRP@2013-08-01 |  | 0.265% | -17.2% | 565 |
| NCS@2004-01-02 | CNR | -0.262% | 17.0% | 690 |
| RDC@2004-01-02 |  | -0.247% | 16.1% | 1843 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.11043 | 35.5% | 3.9247% | -25.6% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.04531 | -73.9% | -3.3484% | 21.8% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.08177 | -29.8% | -2.4406% | 15.9% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.09909 | 24.4% | 2.4141% | -15.7% |  |
| 2020-03-24 | BLI@2004-01-02 | BIG | 0.06368 | 32.7% | 2.0844% | -13.6% |  |
| 2020-05-26 | FD@2004-01-02 | M | 0.10137 | 18.4% | 1.8678% | -12.2% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.06301 | 28.5% | 1.7944% | -11.7% |  |
| 2020-05-27 | FD@2004-01-02 | M | 0.08981 | 19.6% | 1.7613% | -11.5% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | 0.05424 | -31.4% | -1.7043% | 11.1% |  |
| 2020-04-07 | GLNG@2004-01-02 | GLNG | 0.07040 | -24.1% | -1.6965% | 11.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.59

- Top 1% of name-days: 46% of the gross P&L (54% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe -0.53 (return a year -4.50% against -5.22%).
- Against the market: long side -4.78% a year (Sharpe -0.52), short side -0.27% (Sharpe -0.08; positive = its names lagged the market); long share 95%. Raw: long 2.23%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | 0.07% | 0.01 | 0.32 |
| mid | 138% | -7.19% | -1.04 | 0.34 |
| high | -37% | 1.91% | 0.41 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OLN@2004-01-02 | OLN | -1.371% | 26.3% | 2419 |
| CWEI@2004-01-02 |  | 1.082% | -20.7% | 1291 |
| HZNP@2011-07-28 | HZNP | -0.640% | 12.3% | 1945 |
| CRSP@2016-10-19 | CRSP | 0.635% | -12.2% | 920 |
| BLI@2004-01-02 | BIG | -0.632% | 12.1% | 2419 |
| TERP@2014-07-18 |  | 0.584% | -11.2% | 1240 |
| ATRO@2004-01-02 | ATRO | -0.571% | 10.9% | 1821 |
| PDX@2004-01-02 | MD | -0.566% | 10.8% | 2419 |
| OCN@2004-01-02 | OCN | 0.520% | -10.0% | 1085 |
| SWIR@2004-01-02 | SWIR | 0.509% | -9.8% | 1820 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.09036 | -73.9% | -6.6773% | 12.8% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.16950 | -29.8% | -5.0589% | 9.7% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 9.5% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.10246 | 37.4% | 3.8361% | -7.4% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.08477 | -44.4% | -3.7675% | 7.2% |  |
| 2020-03-05 | OLN@2004-01-02 | OLN | 0.34699 | -10.4% | -3.6186% | 6.9% |  |
| 2020-06-10 | NCLH@2013-01-18 | NCLH | 0.23937 | -14.4% | -3.4521% | 6.6% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.13906 | -24.6% | -3.4199% | 6.6% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.09598 | 35.5% | 3.4111% | -6.5% |  |
| 2016-04-06 | CWEI@2004-01-02 | CWEI | 0.15094 | 22.5% | 3.3998% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.44 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **53,622**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
