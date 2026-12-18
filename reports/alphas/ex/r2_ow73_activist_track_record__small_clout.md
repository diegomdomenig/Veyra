# r2_ow73_activist_track_record__small_clout

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, clout record (ar[k] + ar[k + 1]).

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.06 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.03 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -792% / 56% / -865% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.42 |
| IC t-stat (Newey-West, 10 lags) | -1.26 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.1045 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 5.9% |
| cost-model cost a year | 5.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.00% / -2.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | 0.06 |
| residual Sharpe after momentum and reversal | -0.06 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.13 |
| rank IC x 100 | -0.27 | -0.48 |
| IC t-stat | -1.26 | -2.95 |
| P&L t-stat, gross, unsmoothed | -0.15 | 0.21 |
| Sharpe, gross, best-net half-life | -0.05 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **-0.06** | -0.07 | 0.08 | 0.00 |
| unsmoothed (h0) | -0.05 | -0.06 | -0.07 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.07 | 0.02 | -0.01 | 0.03 | -0.04 | -0.05 | -0.03 | 0.03 | 0.04 | 0.03 | 0.04 | 0.02 | -0.05 | 0.01 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | -0.05 | -1.36% | 0.75% | 5.9% |
| 2 | -0.20 | -0.09 | -1.57% | 0.63% | 5.0% |
| 5 | -0.21 | -0.11 | -1.65% | 0.56% | 4.5% |
| 10 | -0.22 | -0.12 | -1.69% | 0.52% | 4.1% |
| 20 | -0.32 | -0.22 | -2.23% | 0.48% | 3.8% |
| 40 | -0.36 | -0.25 | -2.29% | 0.44% | 3.5% |
| 60 | -0.34 | -0.23 | -2.01% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.24 | -0.23 | -0.26 | -0.21 | -0.14 | -0.18 | -0.13 | -0.13 | -0.14 | -0.12 | -0.14 | -0.17 | -0.17 | -0.20 | -0.20 | -0.25 | -0.20 | -0.21 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.94 | -1.52 | -1.64 | -1.52 | -1.64 | -1.52 | -1.64 |
| 2013 | 0.22 | -0.37 | -0.48 | -0.37 | -0.48 | -0.37 | -0.48 |
| 2014 | 0.71 | -1.63 | -1.77 | -1.63 | -1.77 | -1.63 | -1.77 |
| 2015 | -0.61 | 1.58 | 1.45 | 1.58 | 1.45 | 1.58 | 1.45 |
| 2016 | -0.76 | 1.17 | 1.07 | 1.17 | 1.07 | 1.17 | 1.07 |
| 2017 | -0.53 | -0.05 | -0.15 | -0.05 | -0.15 | -0.05 | -0.15 |
| 2018 | -0.49 | -0.44 | -0.60 | -0.44 | -0.60 | -0.44 | -0.60 |
| 2019 | -0.11 | 0.50 | 0.34 | 0.50 | 0.34 | 0.50 | 0.34 |
| 2020 | -1.93 | -1.00 | -1.12 | -1.00 | -1.12 | -1.00 | -1.12 |
| 2021 | 1.68 | 1.29 | 1.13 | 1.29 | 1.13 | 1.29 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: -792% of the gross P&L (56% of the absolute contributions); top 10 names: -865%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.22% against -0.37%).
- Against the market: long side 2.00% a year (Sharpe 0.30), short side -2.36% (Sharpe -0.46; positive = its names lagged the market); long share -556%. Raw: long 9.29%, short -9.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 419% | -1.55% | -0.23 | 0.42 |
| mid | -601% | 2.22% | 0.37 | 0.36 |
| high | 282% | -1.04% | -0.88 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLOX@2012-04-20 |  | 1.023% | -277.2% | 867 |
| BETR@2015-08-05 |  | -0.737% | 199.6% | 356 |
| LOCK@2012-10-03 |  | 0.618% | -167.4% | 821 |
| GMS@2016-05-26 | GMS | 0.533% | -144.4% | 1090 |
| VVI@2004-01-02 | VVI | 0.470% | -127.4% | 2479 |
| CSU@2004-01-02 | CSU | 0.446% | -120.8% | 758 |
| GBX@2004-01-02 | GBX | 0.432% | -117.2% | 2479 |
| FMI@2013-09-25 |  | -0.432% | 117.1% | 824 |
| GDOT@2010-07-22 | GDOT | 0.428% | -115.9% | 2479 |
| RCII@2004-01-02 | RCII | 0.412% | -111.5% | 2479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | -220.9% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.10079 | 71.6% | -7.2136% | 195.7% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.14158 | 26.5% | -3.7498% | 101.7% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.14904 | 20.7% | 3.0860% | -83.7% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.13094 | 22.8% | -2.9839% | 80.9% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | 0.09386 | -28.2% | -2.6444% | 71.7% |  |
| 2014-08-08 | MED@2004-01-02 | MED | 0.26671 | -9.8% | -2.6211% | 71.1% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.13266 | -19.1% | 2.5349% | -68.8% |  |
| 2013-07-25 | TQNT@2004-01-02 | TQNT | 0.14263 | 17.5% | 2.4998% | -67.8% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.07310 | 30.9% | 2.2596% | -61.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.34 | -0.40 |

## Trials

Trials in this window, every evaluation counted: **66,313**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
