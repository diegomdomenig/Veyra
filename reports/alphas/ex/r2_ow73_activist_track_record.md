# r2_ow73_activist_track_record

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; n >= 2, DECAY 126 (catalogue main, a).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.23 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.18 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -79% / 58% / 258% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0085 / 1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -1.72% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.60% / -0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.14 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | -0.18 | -0.17 |
| residual Sharpe after momentum and reversal | -0.23 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | -0.18 | -0.14 |
| rank IC x 100 | -0.19 | -0.22 |
| IC t-stat | -1.01 | -1.32 |
| P&L t-stat, gross, unsmoothed | -0.60 | -0.55 |
| Sharpe, gross, best-net half-life | -0.19 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.25 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.18 | **-0.23** | -0.02 | 0.10 | 0.00 |
| unsmoothed (h0) | -0.18 | -0.23 | -0.02 | 0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.02 | -0.00 | 0.04 | 0.05 | -0.02 | -0.09 | -0.01 | 0.02 | -0.01 | 0.06 | 0.01 | 0.04 | -0.04 | 0.02 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | -0.18 | -2.03% | 0.76% | 6.1% |
| 2 | -0.37 | -0.21 | -2.00% | 0.61% | 4.8% |
| 5 | -0.35 | -0.20 | -1.88% | 0.54% | 4.3% |
| 10 | -0.33 | -0.19 | -1.72% | 0.50% | 3.9% |
| 20 | -0.35 | -0.21 | -1.75% | 0.46% | 3.6% |
| 40 | -0.41 | -0.26 | -1.85% | 0.42% | 3.3% |
| 60 | -0.43 | -0.28 | -1.82% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.16 | -0.14 | -0.20 | -0.20 | -0.14 | -0.16 | -0.14 | -0.13 | -0.14 | -0.11 | -0.15 | -0.15 | -0.17 | -0.19 | -0.23 | -0.28 | -0.25 | -0.25 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.35 | 0.16 | 0.35 | 0.16 | 0.80 | 0.66 |
| 2013 | -0.06 | -1.47 | -1.65 | -1.47 | -1.65 | -1.69 | -1.83 |
| 2014 | 0.09 | 0.29 | 0.06 | 0.29 | 0.06 | 0.25 | 0.08 |
| 2015 | -1.21 | 0.10 | -0.14 | 0.10 | -0.14 | -0.18 | -0.36 |
| 2016 | -0.05 | -0.86 | -1.03 | -0.86 | -1.03 | -0.57 | -0.72 |
| 2017 | -0.14 | 0.25 | 0.08 | 0.25 | 0.08 | -0.13 | -0.25 |
| 2018 | -0.45 | 0.33 | 0.09 | 0.33 | 0.09 | 0.51 | 0.33 |
| 2019 | 0.82 | -0.54 | -0.72 | -0.54 | -0.72 | -0.37 | -0.51 |
| 2020 | -2.09 | -0.07 | -0.21 | -0.07 | -0.21 | 0.11 | -0.01 |
| 2021 | 1.21 | -0.03 | -0.21 | -0.03 | -0.21 | -0.47 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.18

- Top 1% of name-days: -79% of the gross P&L (58% of the absolute contributions); top 10 names: 258%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.96% against -1.02%).
- Against the market: long side -0.49% a year (Sharpe -0.10), short side -0.57% (Sharpe -0.14; positive = its names lagged the market); long share 46%. Raw: long 7.36%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.07% | 0.02 | 0.28 |
| mid | 15% | -0.16% | -0.03 | 0.38 |
| high | 92% | -0.93% | -0.33 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.574% | 56.4% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.540% | 53.0% | 1824 |
| CLDR@2017-04-28 |  | -0.448% | 43.9% | 883 |
| CSTR@2004-01-02 |  | -0.417% | 41.0% | 1196 |
| REZI@2018-10-29 | REZI | 0.402% | -39.5% | 103 |
| ACHC@2011-11-01 | ACHC | -0.380% | 37.3% | 2266 |
| LNG@2004-01-02 | LNG | -0.363% | 35.7% | 2517 |
| CSU@2004-01-02 | CSU | 0.347% | -34.1% | 796 |
| FMI@2013-09-25 |  | -0.331% | 32.5% | 862 |
| GMS@2016-05-26 | GMS | -0.329% | 32.3% | 1090 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.04212 | 71.6% | 3.0147% | -29.6% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | -0.05504 | 42.2% | -2.3240% | 22.8% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.05568 | -34.7% | -1.9308% | 19.0% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.04217 | 43.3% | 1.8270% | -18.0% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.09141 | 19.5% | 1.7855% | -17.5% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.03862 | -45.5% | -1.7569% | 17.3% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.04442 | -37.6% | -1.6698% | 16.4% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.07899 | 20.5% | -1.6231% | 15.9% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.06629 | 24.4% | 1.6150% | -15.9% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.08676 | 17.3% | -1.4992% | 14.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.43 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **64,101**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
