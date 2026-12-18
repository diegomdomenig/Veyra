# r2_ow73_activist_track_record__exp2

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; experience only: v for any filer with n >= 2.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.15 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.17 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -596% / 52% / -116% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0204 / 2.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.52 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -1.78% |
| daily turnover | 5.7% |
| cost-model cost a year | 3.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | -0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.16 | -0.08 |
| residual Sharpe after momentum and reversal | -0.15 | -0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.10 |
| rank IC x 100 | 0.07 | -0.23 |
| IC t-stat | 0.40 | -1.45 |
| P&L t-stat, gross, unsmoothed | -0.52 | -0.27 |
| Sharpe, gross, best-net half-life | -0.16 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.16 | **-0.15** | -0.13 | 0.06 | 0.02 |
| unsmoothed (h0) | -0.16 | -0.15 | -0.13 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.12 | 0.07 | 0.01 | 0.05 | -0.13 | -0.05 | -0.05 | 0.06 | 0.04 | 0.07 | 0.08 | 0.10 | -0.06 | 0.04 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | -0.16 | -1.78% | 0.72% | 5.7% |
| 2 | -0.38 | -0.22 | -1.94% | 0.56% | 4.4% |
| 5 | -0.42 | -0.27 | -2.10% | 0.50% | 3.9% |
| 10 | -0.47 | -0.32 | -2.30% | 0.46% | 3.6% |
| 20 | -0.55 | -0.41 | -2.57% | 0.42% | 3.4% |
| 40 | -0.65 | -0.50 | -2.81% | 0.39% | 3.1% |
| 60 | -0.70 | -0.54 | -2.83% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.02 | 0.07 | 0.05 | 0.04 | 0.04 | 0.08 | 0.11 | 0.16 | 0.13 | 0.11 | 0.10 | 0.10 | 0.09 | 0.07 | 0.06 | 0.06 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 0.39 | 0.21 | 0.39 | 0.21 | 0.39 | 0.21 |
| 2013 | 0.39 | 0.14 | -0.06 | 0.14 | -0.06 | 0.14 | -0.06 |
| 2014 | 0.05 | 0.36 | 0.09 | 0.36 | 0.09 | 0.36 | 0.09 |
| 2015 | -0.12 | -0.43 | -0.69 | -0.43 | -0.69 | -0.43 | -0.69 |
| 2016 | -0.42 | 0.40 | 0.23 | 0.40 | 0.23 | 0.40 | 0.23 |
| 2017 | -0.28 | 1.61 | 1.42 | 1.61 | 1.42 | 1.61 | 1.42 |
| 2018 | -0.89 | -0.89 | -1.16 | -0.89 | -1.16 | -0.89 | -1.16 |
| 2019 | 1.02 | 0.23 | 0.05 | 0.23 | 0.05 | 0.23 | 0.05 |
| 2020 | -0.49 | -2.01 | -2.16 | -2.01 | -2.16 | -2.01 | -2.16 |
| 2021 | 1.04 | -0.56 | -0.75 | -0.56 | -0.75 | -0.56 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.16

- Top 1% of name-days: -596% of the gross P&L (52% of the absolute contributions); top 10 names: -116%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.82% against -0.81%).
- Against the market: long side -0.10% a year (Sharpe -0.02), short side -0.62% (Sharpe -0.32; positive = its names lagged the market); long share 14%. Raw: long 7.68%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | -0.74% | -0.22 | 0.28 |
| mid | -61% | 0.49% | 0.12 | 0.37 |
| high | 69% | -0.56% | -0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.528% | -65.2% | 2517 |
| CSTR@2004-01-02 |  | 0.417% | -51.5% | 1196 |
| CLDR@2017-04-28 |  | 0.397% | -49.1% | 883 |
| LNG@2004-01-02 | LNG | -0.365% | 45.1% | 2517 |
| ACHC@2011-11-01 | ACHC | -0.329% | 40.6% | 2266 |
| REZI@2018-10-29 | REZI | -0.324% | 40.0% | 103 |
| BETR@2015-08-05 |  | 0.320% | -39.5% | 356 |
| EHTH@2006-10-13 | EHTH | -0.311% | 38.4% | 1824 |
| GMS@2016-05-26 | GMS | 0.308% | -38.0% | 1090 |
| SWIR@2004-01-02 | SWIR | 0.302% | -37.2% | 1887 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.04074 | 71.6% | 2.9160% | -36.1% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | 0.04896 | 42.2% | 2.0673% | -25.6% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.04989 | -34.7% | -1.7303% | 21.4% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.03662 | 43.3% | 1.5866% | -19.6% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.06454 | 24.4% | 1.5724% | -19.4% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | 0.10362 | 14.4% | 1.4909% | -18.4% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.03256 | -45.5% | -1.4810% | 18.3% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.07213 | 19.5% | 1.4088% | -17.4% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | 0.04177 | 33.7% | 1.4075% | -17.4% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.07890 | 17.3% | 1.3634% | -16.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.06 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **64,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
