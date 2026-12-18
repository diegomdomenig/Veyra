# r2_ow67_13d_first_fast__pos

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; events with a positive day-K reaction to 15:30.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.35 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.01 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.05 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -871% / 49% / -668% |
| rank IC (1 session ahead), mean | 0.0087 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 2.79 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.22 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 8.5% |
| cost-model cost a year | 5.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -1.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.06 |
| best-gross half-life | 10 | 40 |
| Sharpe, gross, unsmoothed | -0.35 | -0.47 |
| residual Sharpe after momentum and reversal | -0.01 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | -0.16 |
| rank IC x 100 | 0.87 | -0.26 |
| IC t-stat | 2.79 | -1.32 |
| P&L t-stat, gross, unsmoothed | -1.22 | -1.61 |
| Sharpe, gross, best-net half-life | -0.07 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.20 |
| best-net half-life | 10 | 40 |
| style R² | 0.03 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.07 | **-0.01** | -0.17 | -0.03 | 0.02 |
| unsmoothed (h0) | -0.35 | -0.24 | -0.13 | -0.28 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.02 | -0.11 | 0.06 | -0.03 | -0.02 | -0.13 | -0.01 | -0.05 | 0.03 | 0.07 | 0.03 | 0.03 | 0.08 | -0.03 | 0.03 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.35 | -7.32% | 3.93% | 31.2% |
| 2 | -0.79 | -0.44 | -6.80% | 2.76% | 21.9% |
| 5 | -0.64 | -0.37 | -4.66% | 1.75% | 13.8% |
| 10 | -0.30 | -0.07 | -1.72% | 1.07% | 8.5% |
| 20 | -0.33 | -0.13 | -1.58% | 0.71% | 5.6% |
| 40 | -0.33 | -0.14 | -1.35% | 0.53% | 4.2% |
| 60 | -0.35 | -0.16 | -1.36% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.87 | 0.65 | 0.58 | 0.34 | 0.36 | 0.12 | 0.04 | 0.03 | 0.19 | 0.28 | 0.50 | 0.57 | 0.72 | 0.90 | 0.63 | 0.52 | 0.32 | 0.18 | 0.18 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | -0.95 | -1.22 | -2.09 | -2.49 | -0.95 | -1.22 |
| 2013 | 1.34 | -1.20 | -1.54 | -0.04 | -0.38 | -1.20 | -1.54 |
| 2014 | 0.51 | -0.10 | -0.39 | -0.95 | -1.67 | -0.10 | -0.39 |
| 2015 | 1.68 | 0.60 | 0.35 | 0.43 | -0.14 | 0.60 | 0.35 |
| 2016 | 0.14 | 1.00 | 0.76 | 0.41 | -0.07 | 1.00 | 0.76 |
| 2017 | 0.25 | -1.22 | -1.47 | -0.48 | -1.03 | -1.22 | -1.47 |
| 2018 | -0.80 | 1.38 | 1.19 | 0.38 | -0.07 | 1.38 | 1.19 |
| 2019 | 0.32 | -0.23 | -0.44 | -0.17 | -0.72 | -0.23 | -0.44 |
| 2020 | 1.56 | -0.75 | -0.92 | -1.42 | -1.71 | -0.75 | -0.92 |
| 2021 | 4.66 | 0.18 | -0.05 | 0.70 | 0.27 | 0.18 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.07

- Top 1% of name-days: -871% of the gross P&L (49% of the absolute contributions); top 10 names: -668%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.27% against -0.41%).
- Against the market: long side 0.96% a year (Sharpe 0.16), short side -1.38% (Sharpe -0.58; positive = its names lagged the market); long share -229%. Raw: long 8.93%, short -9.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | -1.15% | -0.32 | 0.32 |
| mid | -13% | 0.05% | 0.01 | 0.36 |
| high | -170% | 0.69% | 0.24 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALKS@2004-01-02 | ALKS | 0.400% | -98.7% | 2493 |
| AVZ@2004-01-02 | IVZ | 0.391% | -96.3% | 2493 |
| SEND@2017-11-15 |  | 0.370% | -91.2% | 80 |
| WGO@2004-01-02 | WGO | 0.356% | -87.9% | 1990 |
| SCH@2004-01-02 | SCHW | 0.339% | -83.7% | 2493 |
| OVAS@2013-04-30 | OVAS | -0.311% | 76.7% | 462 |
| BSFT@2010-06-16 |  | 0.309% | -76.1% | 1550 |
| TERP@2014-07-18 |  | 0.306% | -75.5% | 1271 |
| CRSP@2016-10-19 | CRSP | 0.285% | -70.4% | 934 |
| CSOD@2011-03-17 |  | 0.266% | -65.6% | 2364 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.16629 | 35.5% | 5.9101% | -145.9% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.12227 | -29.8% | -3.6494% | 90.1% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.10127 | 24.4% | 2.4673% | -60.9% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.06619 | 28.5% | 1.8849% | -46.5% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.10672 | 17.3% | 1.8441% | -45.5% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.09106 | -20.1% | -1.8273% | 45.1% |  |
| 2014-11-05 | BSFT@2010-06-16 | BSFT | 0.10149 | 17.8% | 1.8030% | -44.5% |  |
| 2015-12-09 | TERP@2014-07-18 | TERP | 0.07324 | 24.0% | 1.7591% | -43.4% |  |
| 2020-03-24 | BLI@2004-01-02 | BIG | 0.05353 | 32.7% | 1.7521% | -43.2% |  |
| 2017-11-03 | P@2011-06-15 | P | 0.06987 | -24.6% | -1.7162% | 42.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.35

- Top 1% of name-days: 56% of the gross P&L (56% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -2.77% against -3.24%).
- Against the market: long side -3.75% a year (Sharpe -0.40), short side 0.53% (Sharpe 0.15; positive = its names lagged the market); long share 116%. Raw: long -0.25%, short -2.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | -0.23% | -0.04 | 0.20 |
| mid | 77% | -2.48% | -0.39 | 0.22 |
| high | 16% | -0.52% | -0.09 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | -0.796% | 24.6% | 844 |
| DRIV@2004-01-02 |  | -0.620% | 19.1% | 525 |
| TERP@2014-07-18 | TERP | 0.525% | -16.2% | 809 |
| DK@2006-05-04 | DK | -0.507% | 15.7% | 1572 |
| BLI@2004-01-02 | BIG | -0.497% | 15.4% | 1572 |
| CRSP@2016-10-19 | CRSP | 0.494% | -15.3% | 538 |
| MW@2004-01-02 | TLRD | 0.488% | -15.1% | 1276 |
| BWLD@2004-01-02 |  | 0.445% | -13.8% | 1034 |
| DVN@2004-01-02 | DVN | -0.444% | 13.7% | 1572 |
| MGLN@2004-01-06 | MGLN | -0.441% | 13.6% | 1572 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 33.0% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.34505 | -20.1% | -6.9243% | 21.4% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32374 | 17.3% | 5.5942% | -17.3% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -16.1% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 15.3% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.11164 | 35.5% | 3.9679% | -12.3% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | 11.9% |  |
| 2012-07-16 | GDI@2004-01-02 | GDI | 0.44481 | -8.6% | -3.8430% | 11.9% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | -11.5% |  |
| 2020-05-01 | CAKE@2004-01-02 | CAKE | 0.37473 | -9.7% | -3.6313% | 11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.44 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **53,762**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
