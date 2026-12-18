# r2_ow73_activist_track_record__exp2_small

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; n >= 2, v, less liquid half.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.02 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4226% / 48% / 2375% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.1240 / 1.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.64% / -1.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | 0.08 |
| residual Sharpe after momentum and reversal | -0.02 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.11 |
| rank IC x 100 | -0.04 | -0.65 |
| IC t-stat | -0.22 | -4.41 |
| P&L t-stat, gross, unsmoothed | 0.06 | 0.28 |
| Sharpe, gross, best-net half-life | 0.02 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **-0.02** | -0.06 | 0.11 | 0.01 |
| unsmoothed (h0) | 0.02 | -0.01 | -0.06 | 0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.00 | -0.07 | 0.01 | 0.04 | 0.04 | -0.06 | -0.07 | -0.05 | 0.05 | 0.03 | 0.07 | 0.05 | 0.07 | -0.03 | 0.02 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.02 | -0.79% | 0.68% | 5.4% |
| 2 | -0.16 | -0.05 | -1.17% | 0.57% | 4.5% |
| 5 | -0.15 | -0.05 | -1.10% | 0.51% | 4.1% |
| 10 | -0.12 | -0.02 | -0.87% | 0.48% | 3.8% |
| 20 | -0.14 | -0.03 | -0.86% | 0.44% | 3.5% |
| 40 | -0.13 | -0.01 | -0.72% | 0.41% | 3.3% |
| 60 | -0.10 | 0.02 | -0.52% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.07 | -0.08 | -0.05 | -0.02 | -0.01 | 0.01 | 0.07 | 0.12 | 0.12 | 0.12 | 0.09 | 0.05 | 0.05 | 0.07 | 0.05 | 0.04 | 0.07 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | -0.20 | -0.31 | -0.97 | -1.09 | -0.20 | -0.31 |
| 2013 | 0.10 | -0.37 | -0.47 | -0.47 | -0.59 | -0.37 | -0.47 |
| 2014 | 0.91 | 0.25 | 0.11 | -0.22 | -0.37 | 0.25 | 0.11 |
| 2015 | -0.16 | -0.57 | -0.71 | 0.80 | 0.64 | -0.57 | -0.71 |
| 2016 | -0.84 | 2.08 | 1.94 | 1.16 | 1.07 | 2.08 | 1.94 |
| 2017 | 0.25 | 1.26 | 1.16 | 1.15 | 1.05 | 1.26 | 1.16 |
| 2018 | -0.59 | 0.66 | 0.50 | 0.38 | 0.19 | 0.66 | 0.50 |
| 2019 | 0.27 | -1.72 | -1.85 | -0.77 | -0.93 | -1.72 | -1.85 |
| 2020 | -0.84 | -0.92 | -1.03 | -1.11 | -1.23 | -0.92 | -1.03 |
| 2021 | 0.42 | -0.19 | -0.33 | -0.24 | -0.42 | -0.19 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: 4226% of the gross P&L (48% of the absolute contributions); top 10 names: 2375%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.12% against 0.12%).
- Against the market: long side 1.64% a year (Sharpe 0.30), short side -1.30% (Sharpe -0.76; positive = its names lagged the market); long share 490%. Raw: long 9.29%, short -9.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 352% | 0.43% | 0.10 | 0.46 |
| mid | 443% | 0.55% | 0.15 | 0.34 |
| high | -695% | -0.86% | -0.85 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLOX@2012-04-20 |  | 0.552% | 448.4% | 905 |
| DGIT@2004-01-02 |  | 0.537% | 436.3% | 543 |
| LOCK@2012-10-03 |  | 0.508% | 412.9% | 859 |
| BETR@2015-08-05 |  | 0.494% | 401.2% | 356 |
| FMI@2013-09-25 |  | 0.476% | 386.8% | 862 |
| REZI@2018-10-29 | REZI | -0.459% | -372.5% | 103 |
| TQNT@2004-01-02 |  | 0.458% | 372.3% | 670 |
| TEN@2004-01-02 | TEN | -0.393% | -319.0% | 2181 |
| EVH@2015-06-05 | EVH | 0.381% | 309.3% | 1300 |
| GBX@2004-01-02 | GBX | 0.369% | 299.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.06278 | 71.6% | 4.4935% | 365.5% |  |
| 2012-07-16 | PRX@2004-01-02 | PRX | 0.06124 | 36.7% | 2.2466% | 182.7% |  |
| 2013-08-07 | DGIT@2004-01-02 | DGIT | 0.08376 | 26.3% | 2.2070% | 179.5% |  |
| 2016-09-19 | BLOX@2012-04-20 | BLOX | 0.13324 | 15.4% | 2.0544% | 167.1% |  |
| 2016-11-21 | LOCK@2012-10-03 | LOCK | 0.12639 | 14.7% | 1.8638% | 151.6% |  |
| 2013-08-13 | DGIT@2004-01-02 | DGIT | 0.08087 | 22.2% | 1.7962% | 146.1% |  |
| 2016-04-26 | ETH@2004-01-02 | ETH | 0.15306 | 11.0% | 1.6886% | 137.3% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | 0.07297 | 22.8% | 1.6629% | 135.3% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | 0.06257 | 26.5% | 1.6571% | 134.8% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.05221 | 30.9% | 1.6139% | 131.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: 3883% of the gross P&L (51% of the absolute contributions); top 10 names: 2807%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.00% against 0.13%).
- Against the market: long side 2.51% a year (Sharpe 0.34), short side -2.20% (Sharpe -1.07; positive = its names lagged the market); long share 809%. Raw: long 9.73%, short -9.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.05% | 0.01 | 0.41 |
| mid | 885% | 1.16% | 0.21 | 0.35 |
| high | -820% | -1.08% | -0.98 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLOX@2012-04-20 |  | 1.028% | 782.2% | 867 |
| BETR@2015-08-05 |  | 0.751% | 571.3% | 356 |
| LOCK@2012-10-03 |  | 0.624% | 475.0% | 821 |
| GMS@2016-05-26 | GMS | 0.451% | 343.1% | 1090 |
| VVI@2004-01-02 | VVI | 0.440% | 335.0% | 2479 |
| GBX@2004-01-02 | GBX | 0.411% | 313.1% | 2479 |
| GDOT@2010-07-22 | GDOT | 0.386% | 293.6% | 2479 |
| ACHC@2011-11-01 | ACHC | -0.385% | -293.4% | 2228 |
| REZI@2018-10-29 | REZI | -0.372% | -283.3% | 103 |
| SWIR@2004-01-02 | SWIR | 0.356% | 270.8% | 1849 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 620.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.10037 | 71.6% | 7.1838% | 547.4% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.14904 | 20.7% | 3.0860% | 235.2% |  |
| 2014-08-08 | MED@2004-01-02 | MED | 0.26671 | -9.8% | -2.6211% | -199.7% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | 0.09278 | 26.5% | 2.4572% | 187.3% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | 0.08398 | -28.2% | -2.3661% | -180.3% |  |
| 2013-07-25 | TQNT@2004-01-02 | TQNT | 0.13008 | 17.5% | 2.2798% | 173.7% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | 0.09228 | 22.8% | 2.1029% | 160.3% |  |
| 2012-12-20 | GBX@2004-01-02 | GBX | 0.16501 | -11.9% | -1.9615% | -149.5% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.06295 | 30.9% | 1.9458% | 148.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.33 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **65,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
