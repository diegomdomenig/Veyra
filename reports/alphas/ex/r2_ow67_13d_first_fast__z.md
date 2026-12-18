# r2_ow67_13d_first_fast__z

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; z transform (stake-size weight kept in the book).

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.32** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.25 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.29 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -147% / 48% / -23% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.61 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.01 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.50 |
| annual return, net of 5 bps | -3.30% |
| daily turnover | 9.7% |
| cost-model cost a year | 6.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.07% / -0.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.32 | -0.28 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.33 | -0.42 |
| residual Sharpe after momentum and reversal | -0.25 | -0.32 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | -0.29 |
| rank IC x 100 | 0.72 | -0.07 |
| IC t-stat | 2.61 | -0.36 |
| P&L t-stat, gross, unsmoothed | -1.01 | -1.29 |
| Sharpe, gross, best-net half-life | -0.32 | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.48 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.32 | **-0.25** | -0.17 | -0.05 | 0.02 |
| unsmoothed (h0) | -0.33 | -0.26 | -0.09 | -0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.05 | 0.03 | 0.00 | -0.01 | -0.12 | -0.01 | -0.05 | 0.04 | 0.06 | 0.06 | 0.01 | 0.07 | -0.04 | 0.02 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.33 | -8.47% | 5.15% | 40.9% |
| 2 | -0.93 | -0.53 | -7.74% | 3.12% | 24.8% |
| 5 | -0.66 | -0.35 | -4.58% | 1.89% | 15.0% |
| 10 | -0.58 | -0.32 | -3.30% | 1.22% | 9.7% |
| 20 | -0.66 | -0.43 | -3.05% | 0.82% | 6.5% |
| 40 | -0.73 | -0.52 | -3.07% | 0.61% | 4.8% |
| 60 | -0.76 | -0.57 | -3.12% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.72 | 0.45 | 0.54 | 0.27 | 0.10 | 0.02 | 0.15 | 0.40 | 0.45 | 0.54 | 0.55 | 0.62 | 0.93 | 0.61 | 0.50 | 0.56 | 0.55 | 0.33 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.54 | -1.07 | -1.42 | -2.64 | -3.33 | -1.07 | -1.42 |
| 2013 | 1.03 | -0.59 | -0.96 | 0.02 | -0.38 | -0.59 | -0.96 |
| 2014 | 0.95 | 0.48 | 0.13 | -1.16 | -2.08 | 0.48 | 0.13 |
| 2015 | 1.10 | 0.58 | 0.28 | 0.80 | 0.11 | 0.58 | 0.28 |
| 2016 | 0.59 | 2.01 | 1.74 | 0.32 | -0.29 | 2.01 | 1.74 |
| 2017 | -0.65 | -1.56 | -1.80 | 0.24 | -0.46 | -1.56 | -1.80 |
| 2018 | -0.28 | 1.03 | 0.79 | 0.76 | 0.12 | 1.03 | 0.79 |
| 2019 | 0.11 | -1.16 | -1.40 | -1.44 | -2.08 | -1.16 | -1.40 |
| 2020 | 2.09 | -1.13 | -1.30 | -1.46 | -1.80 | -1.13 | -1.30 |
| 2021 | 3.11 | -1.36 | -1.61 | 1.10 | 0.52 | -1.36 | -1.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.32

- Top 1% of name-days: -147% of the gross P&L (48% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.58% against -1.83%).
- Against the market: long side -1.07% a year (Sharpe -0.18), short side -0.72% (Sharpe -0.30; positive = its names lagged the market); long share 60%. Raw: long 6.76%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.06% | 0.02 | 0.34 |
| mid | 99% | -1.80% | -0.38 | 0.36 |
| high | 5% | -0.09% | -0.03 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.645% | -35.3% | 1340 |
| FLGT@2016-09-29 | FLGT | 0.504% | -27.6% | 442 |
| AXON@2015-06-11 | AXON | -0.377% | 20.6% | 190 |
| PDX@2004-01-02 | MD | -0.374% | 20.5% | 2517 |
| TRNE@2019-05-03 | DM | -0.356% | 19.5% | 232 |
| SEND@2017-11-15 |  | 0.326% | -17.9% | 80 |
| FD@2004-01-02 | M | 0.312% | -17.1% | 2496 |
| NCS@2004-01-02 | CNR | -0.266% | 14.6% | 690 |
| SWIR@2004-01-02 | SWIR | 0.262% | -14.4% | 1887 |
| OLN@2004-01-02 | OLN | -0.255% | 14.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.15642 | 35.5% | 5.5593% | -30.5% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.05150 | -73.9% | -3.8058% | 20.9% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.11487 | -29.8% | -3.4285% | 18.8% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.06589 | 28.5% | 1.8764% | -10.3% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.07668 | 24.4% | 1.8681% | -10.2% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | 0.05899 | -31.4% | -1.8536% | 10.2% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.07192 | -24.6% | -1.7688% | 9.7% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.07800 | 22.6% | 1.7654% | -9.7% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.04589 | 37.4% | 1.7181% | -9.4% |  |
| 2019-09-09 | MW@2004-01-02 | TLRD | 0.12571 | 12.1% | 1.5258% | -8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 38% of the gross P&L (55% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -2.76% against -3.12%).
- Against the market: long side -3.40% a year (Sharpe -0.34), short side 0.30% (Sharpe 0.08; positive = its names lagged the market); long share 110%. Raw: long 2.25%, short -5.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | 0.00 | 0.26 |
| mid | 103% | -3.22% | -0.50 | 0.27 |
| high | -3% | 0.10% | 0.02 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.117% | 35.8% | 1979 |
| NCLH@2013-01-18 | NCLH | 0.806% | -25.8% | 1592 |
| ARIA@2004-01-02 |  | -0.800% | 25.6% | 1000 |
| CUTR@2004-03-31 | CUTR | 0.596% | -19.1% | 770 |
| TERP@2014-07-18 | TERP | 0.591% | -18.9% | 1020 |
| BLI@2004-01-02 | BIG | -0.530% | 17.0% | 1979 |
| BNFT@2013-09-18 | BNFT | -0.527% | 16.9% | 1103 |
| CRSP@2016-10-19 | CRSP | 0.492% | -15.8% | 732 |
| MW@2004-01-02 | TLRD | 0.463% | -14.9% | 1561 |
| BWLD@2004-01-02 |  | 0.444% | -14.2% | 1247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 34.2% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 23.9% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | 18.3% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.14800 | 37.4% | 5.5411% | -17.8% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 15.9% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | -14.0% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.14771 | -27.5% | -4.0606% | 13.0% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.11165 | 35.5% | 3.9681% | -12.7% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | 12.4% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | -11.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.38 | 0.84 |

## Trials

Trials in this window, every evaluation counted: **53,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
