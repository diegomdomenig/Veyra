# dx_nef_xbrl

Net external financing: minus (TTM equity issued - repurchases + debt issued - debt repaid) / assets, averaged over w sessions (missing flows = 0 where CFO is reported) [w=126, rank].

Family D, catalogue idea CA6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.65 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -31% / 12% / 29% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 92% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.65** | -0.14 | -0.05 | 0.16 |
| unsmoothed (h0) | 0.25 | 0.51 | -0.16 | -0.03 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | -0.38 | 0.06 | 0.03 | -0.19 | -0.37 | 0.13 | -0.39 | 0.08 | 0.28 | 0.28 | 0.50 | 0.26 | -0.40 | 0.48 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.25 | -0.11% | 0.30% | 2.4% |
| 2 | -0.06 | 0.25 | -0.10% | 0.27% | 2.2% |
| 5 | -0.05 | 0.26 | -0.08% | 0.27% | 2.1% |
| 10 | -0.03 | 0.27 | -0.06% | 0.26% | 2.1% |
| 20 | -0.01 | 0.29 | -0.01% | 0.26% | 2.1% |
| 40 | 0.03 | 0.33 | 0.05% | 0.26% | 2.0% |
| 60 | 0.06 | 0.36 | 0.11% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -0.44 | -0.92 | -0.51 | -1.02 | -0.44 | -0.92 |
| 2013 | 0.03 | -1.10 | -1.54 | -0.89 | -1.39 | -1.10 | -1.54 |
| 2014 | 0.07 | 0.44 | 0.09 | 0.19 | -0.21 | 0.44 | 0.09 |
| 2015 | 0.22 | 1.14 | 0.81 | 0.98 | 0.65 | 1.14 | 0.81 |
| 2016 | 0.56 | 1.64 | 1.34 | 1.76 | 1.42 | 1.64 | 1.34 |
| 2017 | 0.18 | -0.27 | -0.62 | -0.83 | -1.20 | -0.27 | -0.62 |
| 2018 | 0.29 | 1.39 | 1.03 | 1.44 | 1.05 | 1.39 | 1.03 |
| 2019 | 0.06 | -0.72 | -1.01 | -0.43 | -0.74 | -0.72 | -1.01 |
| 2020 | -0.30 | -0.94 | -1.17 | -1.19 | -1.43 | -0.94 | -1.17 |
| 2021 | 0.66 | 2.11 | 1.88 | 1.86 | 1.61 | 2.11 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -31% of the gross P&L (12% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.74% against 0.61%).
- Against the market: long side 0.55% a year (Sharpe 0.61), short side 0.06% (Sharpe 0.05; positive = its names lagged the market); long share 90%. Raw: long 8.42%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.24% | 0.29 | 0.31 |
| mid | 2% | 0.01% | 0.01 | 0.34 |
| high | 59% | 0.36% | 0.50 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.056% | 9.2% | 2285 |
| STMP@2004-01-02 |  | 0.054% | 8.8% | 2394 |
| TSLA@2010-06-29 | TSLA | -0.049% | -7.9% | 2448 |
| VSTO@2015-02-10 | VSTO | 0.041% | 6.6% | 1491 |
| MANH@2004-01-02 | MANH | 0.039% | 6.4% | 2450 |
| TWP@2004-01-02 | TREX | 0.038% | 6.2% | 2441 |
| EXAS@2004-01-02 | EXAS | -0.038% | -6.1% | 2439 |
| URI@2004-01-02 | URI | -0.037% | -6.1% | 2461 |
| IDXX@2004-01-02 | IDXX | 0.036% | 5.9% | 2517 |
| IMMU@2004-01-02 |  | 0.036% | 5.8% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00107 | 281.1% | -0.2997% | -4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1805% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1774% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00100 | 168.1% | -0.1684% | -2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1594% | -2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00138 | 98.0% | 0.1353% | 2.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00131 | 92.4% | 0.1208% | 2.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00118 | 99.8% | 0.1182% | 1.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00105 | 110.5% | -0.1164% | -1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00117 | 97.6% | -0.1138% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -30% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.55% against 0.43%).
- Against the market: long side 0.56% a year (Sharpe 0.61), short side -0.13% (Sharpe -0.12; positive = its names lagged the market); long share 131%. Raw: long 8.43%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.27% | 0.33 | 0.31 |
| mid | -13% | -0.06% | -0.06 | 0.34 |
| high | 51% | 0.22% | 0.31 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.051% | 11.8% | 2285 |
| STMP@2004-01-02 |  | 0.049% | 11.2% | 2394 |
| TSLA@2010-06-29 | TSLA | -0.045% | -10.5% | 2448 |
| MANH@2004-01-02 | MANH | 0.037% | 8.4% | 2450 |
| IMMU@2004-01-02 |  | 0.036% | 8.4% | 926 |
| UCO@2004-01-02 | AROC | 0.034% | 7.9% | 2011 |
| URI@2004-01-02 | URI | -0.033% | -7.7% | 2461 |
| TWP@2004-01-02 | TREX | 0.033% | 7.5% | 2441 |
| OSTK@2004-01-02 | OSTK | -0.032% | -7.5% | 2181 |
| EXAS@2004-01-02 | EXAS | -0.032% | -7.4% | 2439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2782% | -6.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00107 | 168.1% | -0.1805% | -4.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1603% | -3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1546% | -3.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00138 | 99.8% | 0.1376% | 3.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00045 | 295.4% | -0.1326% | -3.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00132 | 92.4% | 0.1223% | 2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00107 | 114.4% | -0.1221% | -2.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00124 | 98.0% | 0.1214% | 2.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00120 | 97.6% | -0.1170% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.04 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **88,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
