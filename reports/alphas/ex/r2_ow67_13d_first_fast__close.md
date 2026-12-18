# r2_ow67_13d_first_fast__close

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; close clock: entry the session after acceptance.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.32** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.25 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.28 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -149% / 48% / -53% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | -3.26% |
| daily turnover | 9.7% |
| cost-model cost a year | 6.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.05% / -0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.32 | -0.28 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.34 | -0.32 |
| residual Sharpe after momentum and reversal | -0.25 | -0.32 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | -0.28 |
| rank IC x 100 | 0.71 | -0.02 |
| IC t-stat | 2.58 | -0.10 |
| P&L t-stat, gross, unsmoothed | -1.03 | -0.96 |
| Sharpe, gross, best-net half-life | -0.32 | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.47 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.32 | **-0.25** | -0.17 | -0.03 | 0.02 |
| unsmoothed (h0) | -0.34 | -0.28 | -0.06 | -0.13 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | -0.05 | 0.02 | 0.00 | -0.01 | -0.12 | -0.02 | -0.05 | 0.04 | 0.06 | 0.06 | 0.01 | 0.07 | -0.04 | 0.02 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.34 | -8.41% | 5.11% | 40.6% |
| 2 | -0.82 | -0.42 | -6.91% | 3.14% | 24.9% |
| 5 | -0.62 | -0.32 | -4.35% | 1.89% | 15.0% |
| 10 | -0.58 | -0.32 | -3.26% | 1.22% | 9.7% |
| 20 | -0.65 | -0.42 | -3.03% | 0.82% | 6.5% |
| 40 | -0.73 | -0.52 | -3.06% | 0.61% | 4.8% |
| 60 | -0.76 | -0.57 | -3.12% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.80 | 0.61 | 0.44 | 0.27 | 0.11 | -0.13 | 0.18 | 0.34 | 0.53 | 0.53 | 0.69 | 0.73 | 0.68 | 0.69 | 0.60 | 0.47 | 0.50 | 0.41 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | -0.92 | -1.29 | -2.59 | -3.31 | -0.92 | -1.29 |
| 2013 | 1.13 | -0.65 | -1.02 | -0.12 | -0.52 | -0.65 | -1.02 |
| 2014 | 1.23 | 0.49 | 0.15 | -1.52 | -2.44 | 0.49 | 0.15 |
| 2015 | 1.16 | 0.51 | 0.22 | 1.64 | 1.00 | 0.51 | 0.22 |
| 2016 | 0.34 | 1.92 | 1.64 | 0.23 | -0.41 | 1.92 | 1.64 |
| 2017 | -0.34 | -1.50 | -1.74 | -0.25 | -1.00 | -1.50 | -1.74 |
| 2018 | -0.51 | 1.02 | 0.78 | 0.80 | 0.16 | 1.02 | 0.78 |
| 2019 | 0.09 | -0.99 | -1.23 | -0.91 | -1.57 | -0.99 | -1.23 |
| 2020 | 1.89 | -1.12 | -1.29 | -1.65 | -2.00 | -1.12 | -1.29 |
| 2021 | 2.85 | -1.42 | -1.67 | 0.59 | 0.05 | -1.42 | -1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.32

- Top 1% of name-days: -149% of the gross P&L (48% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -1.55% against -1.79%).
- Against the market: long side -1.05% a year (Sharpe -0.18), short side -0.71% (Sharpe -0.30; positive = its names lagged the market); long share 60%. Raw: long 6.78%, short -8.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.07% | 0.02 | 0.34 |
| mid | 100% | -1.79% | -0.37 | 0.36 |
| high | 4% | -0.07% | -0.03 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.627% | -35.0% | 1340 |
| FLGT@2016-09-29 | FLGT | 0.498% | -27.8% | 442 |
| AXON@2015-06-11 | AXON | -0.399% | 22.2% | 190 |
| PDX@2004-01-02 | MD | -0.375% | 20.9% | 2517 |
| FD@2004-01-02 | M | 0.347% | -19.4% | 2496 |
| TRNE@2019-05-03 | DM | -0.344% | 19.2% | 232 |
| SEND@2017-11-15 |  | 0.330% | -18.4% | 80 |
| SWIR@2004-01-02 | SWIR | 0.269% | -15.0% | 1887 |
| NCS@2004-01-02 | CNR | -0.263% | 14.7% | 690 |
| DESP@2017-09-20 | DESP | 0.254% | -14.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.15897 | 35.5% | 5.6502% | -31.5% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.05564 | -73.9% | -4.1115% | 23.0% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.11356 | -29.8% | -3.3894% | 18.9% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.06849 | 28.5% | 1.9504% | -10.9% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | 0.06176 | -31.4% | -1.9405% | 10.8% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.07432 | -24.6% | -1.8278% | 10.2% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.07964 | 22.6% | 1.8026% | -10.1% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.07114 | 24.4% | 1.7331% | -9.7% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.04533 | 37.4% | 1.6971% | -9.5% |  |
| 2019-09-09 | MW@2004-01-02 | TLRD | 0.12425 | 12.1% | 1.5081% | -8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 36% of the gross P&L (54% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -2.73% against -3.10%).
- Against the market: long side -3.23% a year (Sharpe -0.33), short side 0.18% (Sharpe 0.05; positive = its names lagged the market); long share 106%. Raw: long 3.20%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | 0.04% | 0.01 | 0.26 |
| mid | 114% | -3.54% | -0.56 | 0.27 |
| high | -13% | 0.40% | 0.07 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.109% | 35.8% | 1978 |
| NCLH@2013-01-18 | NCLH | 0.806% | -26.0% | 1592 |
| ARIA@2004-01-02 |  | -0.799% | 25.8% | 1003 |
| BLI@2004-01-02 | BIG | -0.731% | 23.6% | 1978 |
| TERP@2014-07-18 | TERP | 0.688% | -22.2% | 1019 |
| CUTR@2004-03-31 | CUTR | 0.595% | -19.2% | 765 |
| TOH@2007-10-08 |  | 0.516% | -16.6% | 1076 |
| CRSP@2016-10-19 | CRSP | 0.491% | -15.8% | 727 |
| BWLD@2004-01-02 |  | 0.486% | -15.7% | 1251 |
| HZNP@2011-07-28 | HZNP | -0.463% | 14.9% | 1594 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 34.4% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 24.1% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.14808 | 37.4% | 5.5443% | -17.9% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 16.0% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.14779 | -27.5% | -4.0630% | 13.1% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.11164 | 35.5% | 3.9679% | -12.8% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | -12.0% |  |
| 2020-06-05 | NCLH@2013-01-18 | NCLH | 0.24567 | 14.5% | 3.5615% | -11.5% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.17424 | -20.1% | -3.4966% | 11.3% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.13906 | -24.6% | -3.4199% | 11.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.33 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **52,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
