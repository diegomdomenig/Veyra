# r2_ow73_activist_track_record__clout

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; clout: record of ar[k] + ar[k + 1] (c).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.35** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.41 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.31 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -148% / 56% / -49% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -1.76 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0094 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.50 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -2.64% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.96% / -0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.35 | -0.18 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | -0.36 | -0.22 |
| residual Sharpe after momentum and reversal | -0.41 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.14 |
| rank IC x 100 | -0.36 | -0.37 |
| IC t-stat | -1.76 | -2.17 |
| P&L t-stat, gross, unsmoothed | -1.09 | -0.70 |
| Sharpe, gross, best-net half-life | -0.35 | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.50 | -0.29 |
| best-net half-life | 5 | 10 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.35 | **-0.41** | -0.04 | 0.13 | 0.01 |
| unsmoothed (h0) | -0.36 | -0.41 | -0.05 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.02 | -0.08 | 0.03 | 0.01 | 0.06 | -0.04 | -0.10 | -0.04 | 0.03 | 0.03 | 0.06 | 0.06 | 0.06 | -0.07 | 0.03 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | -0.36 | -2.95% | 0.76% | 6.1% |
| 2 | -0.53 | -0.37 | -2.85% | 0.60% | 4.8% |
| 5 | -0.50 | -0.35 | -2.64% | 0.53% | 4.2% |
| 10 | -0.50 | -0.36 | -2.59% | 0.49% | 3.9% |
| 20 | -0.59 | -0.45 | -2.89% | 0.45% | 3.6% |
| 40 | -0.72 | -0.58 | -3.22% | 0.41% | 3.3% |
| 60 | -0.78 | -0.63 | -3.24% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.37 | -0.32 | -0.36 | -0.36 | -0.33 | -0.35 | -0.31 | -0.31 | -0.29 | -0.31 | -0.30 | -0.29 | -0.34 | -0.40 | -0.35 | -0.35 | -0.30 | -0.32 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.59 | -0.73 | -0.67 | -0.86 | -0.59 | -0.73 |
| 2013 | 0.87 | 0.47 | 0.32 | 0.49 | 0.29 | 0.47 | 0.32 |
| 2014 | -1.34 | -0.98 | -1.17 | -1.16 | -1.41 | -0.98 | -1.17 |
| 2015 | -0.94 | -0.21 | -0.39 | 0.12 | -0.11 | -0.21 | -0.39 |
| 2016 | -0.00 | 0.10 | -0.05 | -0.07 | -0.26 | 0.10 | -0.05 |
| 2017 | -0.87 | -0.09 | -0.23 | 0.39 | 0.21 | -0.09 | -0.23 |
| 2018 | -0.89 | -1.09 | -1.27 | -1.30 | -1.53 | -1.09 | -1.27 |
| 2019 | -0.16 | -0.44 | -0.59 | -0.87 | -1.06 | -0.44 | -0.59 |
| 2020 | -2.08 | -0.54 | -0.66 | -0.66 | -0.80 | -0.54 | -0.66 |
| 2021 | 2.06 | -0.37 | -0.52 | -0.08 | -0.27 | -0.37 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.35

- Top 1% of name-days: -148% of the gross P&L (56% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -1.59% against -1.86%).
- Against the market: long side -0.96% a year (Sharpe -0.20), short side -0.85% (Sharpe -0.24; positive = its names lagged the market); long share 53%. Raw: long 6.84%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | -1.50% | -0.42 | 0.28 |
| mid | -58% | 1.07% | 0.24 | 0.38 |
| high | 77% | -1.43% | -0.52 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.613% | -33.0% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.476% | 25.6% | 1824 |
| CSTR@2004-01-02 |  | 0.385% | -20.7% | 1196 |
| REZI@2018-10-29 | REZI | 0.384% | -20.7% | 103 |
| CLDR@2017-04-28 |  | -0.371% | 20.0% | 883 |
| EVH@2015-06-05 | EVH | 0.359% | -19.4% | 1300 |
| CSU@2004-01-02 | CSU | 0.335% | -18.1% | 796 |
| FMI@2013-09-25 |  | -0.322% | 17.4% | 862 |
| GMS@2016-05-26 | GMS | 0.321% | -17.3% | 1090 |
| WBMD@2005-09-29 |  | -0.314% | 16.9% | 1447 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.04376 | 71.6% | -3.1318% | 16.9% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | 0.05601 | 42.2% | 2.3647% | -12.8% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.04122 | 43.3% | 1.7858% | -9.6% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | -0.09123 | 19.5% | -1.7819% | 9.6% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.03908 | -45.5% | -1.7777% | 9.6% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.04977 | -34.7% | -1.7258% | 9.3% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | 0.05687 | -28.2% | -1.6022% | 8.6% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | 0.10741 | 14.4% | 1.5454% | -8.3% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.04452 | 33.7% | -1.5002% | 8.1% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.03752 | -37.6% | -1.4105% | 7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: -125% of the gross P&L (56% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -1.69% against -1.93%).
- Against the market: long side -0.87% a year (Sharpe -0.18), short side -1.02% (Sharpe -0.28; positive = its names lagged the market); long share 46%. Raw: long 6.93%, short -8.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | -1.78% | -0.50 | 0.28 |
| mid | -48% | 0.93% | 0.21 | 0.38 |
| high | 56% | -1.08% | -0.38 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.585% | -30.3% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.518% | 26.8% | 1824 |
| CLDR@2017-04-28 |  | -0.419% | 21.7% | 883 |
| CSTR@2004-01-02 |  | 0.413% | -21.4% | 1196 |
| REZI@2018-10-29 | REZI | 0.363% | -18.8% | 103 |
| LNG@2004-01-02 | LNG | -0.360% | 18.7% | 2517 |
| GMS@2016-05-26 | GMS | 0.349% | -18.0% | 1090 |
| ACHC@2011-11-01 | ACHC | -0.343% | 17.7% | 2266 |
| FMI@2013-09-25 |  | -0.337% | 17.5% | 862 |
| SWIR@2004-01-02 | SWIR | -0.335% | 17.4% | 1887 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.04335 | 71.6% | -3.1026% | 16.1% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | 0.05218 | 42.2% | 2.2033% | -11.4% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.05313 | -34.7% | -1.8427% | 9.6% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.04160 | 43.3% | 1.8022% | -9.3% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.03483 | -45.5% | -1.5842% | 8.2% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | -0.08028 | 19.5% | -1.5680% | 8.1% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.06355 | 24.4% | 1.5482% | -8.0% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.04540 | 33.7% | -1.5300% | 7.9% |  |
| 2020-11-09 | PRSP@2018-06-01 | PRSP | 0.10362 | 14.4% | 1.4909% | -7.7% |  |
| 2012-10-25 | GDI@2004-01-02 | GDI | -0.07120 | 20.5% | -1.4631% | 7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.38 | -0.57 |

## Trials

Trials in this window, every evaluation counted: **64,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
