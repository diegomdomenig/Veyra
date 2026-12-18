# r2_ow73_activist_track_record__poor

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; poor records only (tr < 0.5): the short side.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.32 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -175% / 53% / -97% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.47 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0101 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | -0.07 |
| residual Sharpe after momentum and reversal | 0.36 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.26 |
| rank IC x 100 | -0.29 | 0.14 |
| IC t-stat | -1.47 | 1.01 |
| P&L t-stat, gross, unsmoothed | -0.12 | -0.23 |
| Sharpe, gross, best-net half-life | 0.33 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.36** | 0.17 | -0.15 | 0.03 |
| unsmoothed (h0) | -0.04 | -0.10 | 0.15 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.06 | -0.03 | 0.01 | -0.05 | 0.15 | 0.11 | 0.05 | -0.03 | -0.08 | -0.08 | -0.11 | -0.07 | 0.01 | 0.05 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | -0.04 | -1.32% | 0.79% | 6.3% |
| 2 | -0.12 | 0.00 | -0.87% | 0.64% | 5.1% |
| 5 | -0.05 | 0.07 | -0.35% | 0.57% | 4.5% |
| 10 | 0.04 | 0.15 | 0.29% | 0.52% | 4.1% |
| 20 | 0.12 | 0.23 | 0.76% | 0.47% | 3.8% |
| 40 | 0.19 | 0.31 | 1.11% | 0.43% | 3.4% |
| 60 | 0.21 | 0.33 | 1.16% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.21 | -0.18 | -0.26 | -0.27 | -0.28 | -0.28 | -0.32 | -0.30 | -0.36 | -0.31 | -0.33 | -0.31 | -0.30 | -0.29 | -0.33 | -0.35 | -0.34 | -0.28 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.62 | 0.35 | 0.23 | -0.28 | -0.42 | 0.35 | 0.23 |
| 2013 | -0.23 | -1.44 | -1.57 | -1.17 | -1.34 | -1.44 | -1.57 |
| 2014 | 0.20 | -0.42 | -0.58 | -0.30 | -0.49 | -0.42 | -0.58 |
| 2015 | -0.72 | 0.38 | 0.23 | 0.25 | 0.07 | 0.38 | 0.23 |
| 2016 | 0.07 | -0.97 | -1.15 | -1.61 | -1.73 | -0.97 | -1.15 |
| 2017 | 0.07 | -0.52 | -0.63 | -0.81 | -0.95 | -0.52 | -0.63 |
| 2018 | 0.57 | 1.65 | 1.51 | 1.18 | 0.97 | 1.65 | 1.51 |
| 2019 | -0.64 | 1.05 | 0.93 | -0.88 | -1.02 | 1.05 | 0.93 |
| 2020 | -0.63 | 1.05 | 0.96 | 1.84 | 1.73 | 1.05 | 0.96 |
| 2021 | -0.99 | 1.18 | 1.06 | 1.25 | 1.09 | 1.18 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -175% of the gross P&L (53% of the absolute contributions); top 10 names: -97%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.74% against 1.82%).
- Against the market: long side 0.90% a year (Sharpe 0.36), short side 0.77% (Sharpe 0.13; positive = its names lagged the market); long share 54%. Raw: long 8.77%, short -6.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.54% | 0.16 | 0.28 |
| mid | 29% | 0.52% | 0.13 | 0.37 |
| high | 42% | 0.76% | 0.27 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REZI@2018-10-29 | REZI | 0.787% | 43.2% | 103 |
| TEN@2004-01-02 | TEN | 0.676% | 37.1% | 2181 |
| FMI@2013-09-25 |  | -0.637% | -34.9% | 862 |
| OXY@2004-01-02 | OXY | -0.624% | -34.2% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.581% | -31.9% | 2517 |
| LPSN@2004-01-02 | LPSN | -0.551% | -30.2% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.467% | 25.6% | 1824 |
| CSTR@2004-01-02 |  | -0.447% | -24.5% | 1196 |
| GMS@2016-05-26 | GMS | -0.436% | -23.9% | 1090 |
| TEX@2004-01-02 | TEX | -0.429% | -23.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | DK@2006-05-04 | DK | -0.10051 | 31.5% | -3.1688% | -17.4% |  |
| 2019-05-09 | TEN@2004-01-02 | TEN | -0.07388 | -37.5% | 2.7697% | 15.2% |  |
| 2020-11-09 | OXY@2004-01-02 | OXY | -0.09750 | 22.2% | -2.1623% | -11.9% |  |
| 2017-05-11 | LPSN@2004-01-02 | LPSN | -0.09273 | 22.6% | -2.0996% | -11.5% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.06090 | 33.7% | -2.0521% | -11.3% |  |
| 2020-05-18 | FSCT@2017-10-27 | FSCT | -0.08045 | -23.5% | 1.8940% | 10.4% |  |
| 2020-02-27 | REZI@2018-10-29 | REZI | -0.08594 | 20.6% | -1.7673% | -9.7% |  |
| 2020-03-19 | CLDR@2017-04-28 | CLDR | -0.06301 | 27.9% | -1.7594% | -9.7% |  |
| 2017-07-05 | DBD@2004-01-02 | DBD | -0.07657 | -22.9% | 1.7502% | 9.6% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.04025 | 42.2% | -1.6996% | -9.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 1251% of the gross P&L (57% of the absolute contributions); top 10 names: 1185%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.28% against -0.28%).
- Against the market: long side 0.07% a year (Sharpe 0.02), short side -0.46% (Sharpe -0.06; positive = its names lagged the market); long share -19%. Raw: long 7.64%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -470% | 1.31% | 0.32 | 0.28 |
| mid | 526% | -1.46% | -0.29 | 0.35 |
| high | 44% | -0.12% | -0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTR@2004-01-02 |  | -1.700% | 612.2% | 1196 |
| REZI@2018-10-29 | REZI | 0.853% | -307.2% | 103 |
| CLDR@2017-04-28 |  | -0.760% | 273.7% | 872 |
| NFLX@2004-01-02 | NFLX | -0.668% | 240.7% | 2506 |
| FMI@2013-09-25 |  | -0.665% | 239.6% | 862 |
| CSU@2004-01-02 | CSU | 0.599% | -215.7% | 796 |
| EHTH@2006-10-13 | EHTH | 0.498% | -179.4% | 1813 |
| GMS@2016-05-26 | GMS | -0.498% | 179.3% | 1079 |
| HLF@2004-12-16 | HLF | -0.485% | 174.7% | 2506 |
| TEX@2004-01-02 | TEX | -0.464% | 167.2% | 2506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.13594 | 33.7% | -4.5808% | 165.2% |  |
| 2016-07-25 | CSTR@2004-01-02 | OUTR | -0.39457 | 11.3% | -4.4411% | 160.1% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.18278 | 20.5% | -3.7558% | 135.4% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.19320 | 17.3% | -3.3384% | 120.4% |  |
| 2017-06-16 | WFMI@2004-01-02 | WFM | -0.08897 | 29.1% | -2.5888% | 93.3% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.06099 | 42.2% | -2.5754% | 92.9% |  |
| 2020-11-06 | ELAN@2018-09-20 | ELAN | -0.36584 | -7.0% | 2.5715% | -92.7% |  |
| 2019-09-05 | CLDR@2017-04-28 | CLDR | -0.17197 | 14.8% | -2.5521% | 92.0% |  |
| 2017-05-11 | LPSN@2004-01-02 | LPSN | -0.11046 | 22.6% | -2.5009% | 90.2% |  |
| 2020-02-27 | REZI@2018-10-29 | REZI | -0.11995 | 20.6% | -2.4667% | 88.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.24 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **64,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
