# r2_ow73_activist_track_record__hold21

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; record value, HOLD 21.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.12 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.06 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -377% / 54% / 40% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 5.6% |
| cost-model cost a year | 2.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / -0.66% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.09 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.24 |
| residual Sharpe after momentum and reversal | -0.12 | -0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.08 |
| rank IC x 100 | 0.24 | -0.26 |
| IC t-stat | 1.10 | -1.71 |
| P&L t-stat, gross, unsmoothed | -0.48 | -0.80 |
| Sharpe, gross, best-net half-life | -0.07 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.21 |
| best-net half-life | 20 | 60 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.07 | **-0.12** | -0.00 | 0.10 | 0.00 |
| unsmoothed (h0) | -0.15 | -0.23 | 0.03 | 0.21 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.05 | 0.00 | 0.03 | 0.05 | -0.00 | -0.08 | -0.03 | 0.04 | 0.02 | 0.06 | 0.04 | 0.01 | -0.07 | 0.03 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.15 | -3.29% | 1.84% | 14.6% |
| 2 | -0.37 | -0.17 | -3.04% | 1.43% | 11.4% |
| 5 | -0.30 | -0.12 | -2.38% | 1.19% | 9.4% |
| 10 | -0.35 | -0.19 | -2.60% | 0.94% | 7.4% |
| 20 | -0.23 | -0.07 | -1.39% | 0.70% | 5.6% |
| 40 | -0.23 | -0.07 | -1.18% | 0.55% | 4.4% |
| 60 | -0.24 | -0.08 | -1.09% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.27 | 0.37 | 0.25 | 0.17 | 0.09 | 0.20 | 0.27 | 0.28 | 0.15 | 0.14 | 0.08 | 0.07 | 0.18 | 0.26 | 0.12 | -0.07 | -0.18 | -0.25 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.03 | -0.17 | -2.12 | -2.35 | -0.03 | -0.17 |
| 2013 | -0.88 | -0.23 | -0.39 | 1.23 | 0.87 | -0.23 | -0.39 |
| 2014 | 0.00 | -0.16 | -0.34 | -1.56 | -1.84 | -0.16 | -0.34 |
| 2015 | 0.39 | 0.56 | 0.35 | -0.29 | -0.67 | 0.56 | 0.35 |
| 2016 | -0.18 | 0.20 | 0.06 | 0.46 | 0.30 | 0.20 | 0.06 |
| 2017 | 0.14 | 0.03 | -0.14 | 0.68 | 0.39 | 0.03 | -0.14 |
| 2018 | -0.16 | -0.33 | -0.52 | 0.31 | -0.03 | -0.33 | -0.52 |
| 2019 | 1.11 | -1.27 | -1.44 | -0.03 | -0.27 | -1.27 | -1.44 |
| 2020 | 1.02 | -0.26 | -0.37 | -0.08 | -0.23 | -0.26 | -0.37 |
| 2021 | 1.65 | 1.09 | 0.92 | -0.03 | -0.26 | 1.09 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.07

- Top 1% of name-days: -377% of the gross P&L (54% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.37% against -0.44%).
- Against the market: long side 0.21% a year (Sharpe 0.04), short side -0.66% (Sharpe -0.15; positive = its names lagged the market); long share -48%. Raw: long 8.08%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72% | 0.32% | 0.08 | 0.28 |
| mid | 28% | -0.12% | -0.02 | 0.37 |
| high | 144% | -0.64% | -0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AOL@2009-12-10 |  | 0.516% | -117.0% | 879 |
| CLDR@2017-04-28 |  | -0.484% | 109.6% | 883 |
| FMI@2013-09-25 |  | -0.465% | 105.4% | 862 |
| CSTR@2004-01-02 |  | -0.443% | 100.4% | 1196 |
| NFLX@2004-01-02 | NFLX | -0.420% | 95.2% | 2517 |
| DGIT@2004-01-02 |  | 0.388% | -87.9% | 543 |
| EHTH@2006-10-13 | EHTH | -0.383% | 86.8% | 1824 |
| SWIR@2004-01-02 | SWIR | 0.376% | -85.2% | 1887 |
| ALKS@2004-01-02 | ALKS | 0.372% | -84.3% | 2517 |
| REZI@2018-10-29 | REZI | 0.369% | -83.5% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.10285 | 43.3% | 4.4556% | -101.1% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.11837 | -28.2% | 3.3350% | -75.7% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.11304 | 24.4% | 2.7541% | -62.5% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.07932 | 32.8% | 2.6029% | -59.0% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.05626 | -45.5% | -2.5589% | 58.0% |  |
| 2016-05-09 | DEPO@2004-01-02 | DEPO | 0.15818 | 15.1% | 2.3865% | -54.1% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.11800 | -19.1% | 2.2549% | -51.2% |  |
| 2019-09-05 | CLDR@2017-04-28 | CLDR | -0.14982 | 14.8% | -2.2234% | 50.4% |  |
| 2020-03-18 | PDX@2004-01-02 | MD | 0.09583 | -22.2% | -2.1265% | 48.2% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.07143 | -29.7% | -2.1228% | 48.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: -70% of the gross P&L (55% of the absolute contributions); top 10 names: 226%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -1.46% against -1.24%).
- Against the market: long side -0.78% a year (Sharpe -0.11), short side -0.44% (Sharpe -0.08; positive = its names lagged the market); long share 64%. Raw: long 4.29%, short -5.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -150% | 1.86% | 0.37 | 0.24 |
| mid | 250% | -3.09% | -0.48 | 0.30 |
| high | 0% | -0.00% | -0.00 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.784% | 143.9% | 2160 |
| GDI@2004-01-02 |  | -0.750% | 60.5% | 352 |
| HAWK@2013-04-19 |  | -0.654% | 52.8% | 953 |
| IDTI@2004-01-02 | IDTI | -0.652% | 52.6% | 1648 |
| PRSP@2018-06-01 |  | -0.645% | 52.0% | 384 |
| DGIT@2004-01-02 |  | 0.561% | -45.3% | 489 |
| BLOX@2012-04-20 |  | 0.548% | -44.2% | 817 |
| NCR@2004-01-02 | NCR | 0.542% | -43.7% | 2160 |
| AMHC@2004-01-02 | TVTY | 0.520% | -41.9% | 2160 |
| CRZO@2004-01-02 |  | -0.483% | 39.0% | 1799 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | -65.7% |  |
| 2020-03-12 | PDX@2004-01-02 | MD | 0.34786 | -13.3% | -4.6249% | 37.3% |  |
| 2012-07-27 | GDI@2004-01-02 | GDI | -0.45036 | 10.1% | -4.5606% | 36.8% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.21466 | 17.3% | -3.7093% | 29.9% |  |
| 2020-03-09 | PDX@2004-01-02 | MD | 0.33885 | -10.9% | -3.6993% | 29.9% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | -0.17244 | 19.9% | -3.4373% | 27.8% |  |
| 2014-10-08 | HAWK@2013-04-19 | HAWK | -0.28118 | 12.0% | -3.3656% | 27.2% |  |
| 2012-05-01 | IDTI@2004-01-02 | IDTI | 0.34124 | -9.5% | -3.2487% | 26.2% |  |
| 2019-05-23 | CRZO@2004-01-02 | CRZO | 0.32258 | -9.7% | -3.1445% | 25.4% |  |
| 2016-05-09 | DEPO@2004-01-02 | DEPO | 0.19641 | 15.1% | 2.9632% | -23.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.24 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **65,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
