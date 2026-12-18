# r2_fc10_cash_vs_accrual_growth__ttm_h5

__ttm held 5 sessions from the 10-Q.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.11** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.08 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.23 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 24% / 20% |
| rank IC (1 session ahead), mean | 0.0153 |
| IC information ratio, annualised | 2.60 |
| IC t-stat (Newey-West, 10 lags) | 5.96 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0122 / 3.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 7% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.81 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.43 | 0.20 |
| residual Sharpe after momentum and reversal | 1.08 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 0.89 |
| rank IC x 100 | 1.53 | 1.79 |
| IC t-stat | 5.96 | 6.75 |
| P&L t-stat, gross, unsmoothed | 1.46 | 0.61 |
| Sharpe, gross, best-net half-life | 0.48 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.11 | **1.08** | 0.12 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.43 | 0.39 | 0.16 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.01 | 0.05 | -0.06 | -0.03 | 0.25 | 0.01 | 0.18 | 0.04 | -0.19 | -0.13 | 0.06 | -0.08 | 0.17 | 0.13 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | 0.43 | -7.02% | 9.71% | 77.1% |
| 2 | -0.68 | 0.62 | -3.72% | 6.87% | 54.5% |
| 5 | -0.42 | 0.83 | -1.64% | 4.62% | 36.6% |
| 10 | -0.19 | 1.11 | -0.52% | 3.35% | 26.6% |
| 20 | -0.74 | 0.43 | -1.32% | 1.84% | 14.6% |
| 40 | 0.05 | 0.38 | 0.09% | 0.38% | 3.0% |
| 60 | 0.17 | 0.48 | 0.33% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.53 | 1.09 | 0.98 | 0.60 | 0.95 | 0.50 | 0.69 | 0.67 | 0.68 | 0.79 | 0.87 | 0.93 | 0.81 | 0.75 | 0.79 | 0.51 | 0.47 | 0.27 | 0.31 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.04 | 1.51 | 0.25 | 2.07 | 0.41 | 0.10 | -0.40 |
| 2013 | 1.84 | 2.10 | 0.53 | -0.24 | -2.13 | -0.00 | -0.41 |
| 2014 | 1.98 | 0.48 | -1.11 | -0.56 | -2.27 | -1.05 | -1.38 |
| 2015 | 1.44 | 0.01 | -1.57 | -0.48 | -2.08 | 0.55 | 0.20 |
| 2016 | 2.60 | 0.45 | -1.05 | 1.84 | -0.09 | -0.49 | -0.81 |
| 2017 | 2.17 | 1.61 | -0.05 | 1.65 | -0.25 | 1.08 | 0.79 |
| 2018 | 1.37 | 1.47 | 0.26 | 1.85 | 0.24 | 1.74 | 1.48 |
| 2019 | 0.57 | -0.18 | -1.57 | -1.12 | -2.83 | -1.26 | -1.56 |
| 2020 | -0.52 | 0.80 | -0.17 | 0.07 | -0.81 | 1.59 | 1.30 |
| 2021 | 1.75 | 2.59 | 1.56 | 0.14 | -1.01 | 1.52 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.11

- Top 1% of name-days: 47% of the gross P&L (24% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 3.35% against 3.09%).
- Against the market: long side 1.50% a year (Sharpe 0.52), short side 1.60% (Sharpe 0.58; positive = its names lagged the market); long share 48%. Raw: long 9.37%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.28% | 0.72 | 0.31 |
| mid | 40% | 1.24% | 0.70 | 0.33 |
| high | 18% | 0.57% | 0.31 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BKE@2004-01-02 | BKE | 0.207% | 6.7% | 1000 |
| JCP@2004-01-02 | JCP | 0.194% | 6.3% | 536 |
| NAV@2004-01-02 |  | 0.188% | 6.1% | 969 |
| GME@2004-01-02 | GME | -0.182% | -5.9% | 774 |
| SPLK@2012-04-19 | SPLK | -0.162% | -5.3% | 868 |
| NDSN@2004-01-02 | NDSN | 0.138% | 4.5% | 1000 |
| CRUS@2004-01-02 | CRUS | 0.121% | 3.9% | 975 |
| DOMO@2018-06-29 | DOMO | 0.117% | 3.8% | 235 |
| NTNX@2016-09-30 | NTNX | 0.113% | 3.7% | 408 |
| CMC@2004-01-02 | CMC | -0.112% | -3.6% | 905 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-23 | SNAP@2017-03-02 | SNAP | 0.09341 | 10.8% | 1.0067% | 3.3% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | 0.07324 | 11.7% | 0.8580% | 2.8% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | 0.05080 | -16.7% | -0.8494% | -2.8% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | -0.02981 | 27.0% | -0.8056% | -2.6% |  |
| 2020-01-31 | CRUS@2004-01-02 | CRUS | -0.08425 | -8.2% | 0.6935% | 2.3% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00833 | 81.1% | -0.6757% | -2.2% |  |
| 2018-01-25 | CAMP@2004-01-02 | CAMP | 0.06734 | 10.0% | 0.6716% | 2.2% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01139 | 57.4% | -0.6536% | -2.1% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.01417 | 42.9% | 0.6083% | 2.0% |  |
| 2020-10-19 | GIS@2004-01-02 | GIS | 0.33060 | -1.7% | -0.5725% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -30% of the gross P&L (31% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 3.30% against 2.92%).
- Against the market: long side 2.98% a year (Sharpe 0.56), short side -0.18% (Sharpe -0.03; positive = its names lagged the market); long share 106%. Raw: long 10.05%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.13% | 0.03 | 0.26 |
| mid | 73% | 2.12% | 0.51 | 0.27 |
| high | 23% | 0.67% | 0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AZZ@2004-01-02 | AZZ | -0.548% | -18.8% | 157 |
| BLNK@2018-02-14 | BLNK | 0.422% | 14.5% | 25 |
| NEOG@2004-01-02 | NEOG | -0.400% | -13.7% | 132 |
| VVI@2004-01-02 | VVI | 0.380% | 13.0% | 195 |
| FNSR@2004-01-02 | FNSR | -0.362% | -12.4% | 116 |
| CAMP@2004-01-02 | CAMP | 0.343% | 11.7% | 107 |
| LE@2014-04-07 | LE | -0.336% | -11.5% | 117 |
| GME@2004-01-02 | GME | -0.331% | -11.3% | 146 |
| DOMO@2018-06-29 | DOMO | 0.326% | 11.2% | 47 |
| LEN@2004-01-02 | LEN | -0.307% | -10.5% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-24 | VVI@2004-01-02 | VVI | -0.26402 | -14.1% | 3.7353% | 12.8% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.05786 | 58.4% | -3.3785% | -11.6% |  |
| 2020-10-02 | NEOG@2004-01-02 | NEOG | 0.25000 | -11.5% | -2.8712% | -9.9% |  |
| 2020-04-14 | WDFC@2004-01-02 | WDFC | 0.20402 | 11.5% | 2.3449% | 8.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.04315 | 52.7% | -2.2739% | -7.8% |  |
| 2021-10-04 | GWRE@2012-01-25 | GWRE | -0.50000 | -4.5% | 2.2580% | 7.7% |  |
| 2020-04-23 | POL@2004-01-02 | POL | -0.26640 | 8.1% | -2.1575% | -7.4% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.04046 | 48.3% | 1.9544% | 6.7% |  |
| 2017-03-28 | KMRT@2004-01-02 | SHLD | 0.09756 | 19.8% | 1.9347% | 6.6% |  |
| 2020-04-07 | TPNL@2018-08-10 | PAYS | -0.08340 | 22.2% | -1.8533% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.92 | 2.07 | 1.47 |

## Trials

Trials in this window, every evaluation counted: **49,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
