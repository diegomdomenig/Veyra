# r2_fc63_asset_growth_by_funding__cfo_g20

rc - ext over AX[4], rc = cfo_ttm - dividends - buyback (retained operating cash), ext = SD4(debt) + equity issued + option proceeds - buyback (TTM), firms with dA > 0.20 (gate plateau); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -155% / 12% / 67% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.74 |
| IC t-stat (Newey-West, 10 lags) | 5.36 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 5.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.02 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 4.7% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.12% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.27 |
| residual Sharpe after momentum and reversal | 0.40 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.40 |
| rank IC x 100 | 0.33 | 0.41 |
| IC t-stat | 5.36 | 5.83 |
| P&L t-stat, gross, unsmoothed | 1.02 | 0.80 |
| Sharpe, gross, best-net half-life | 0.34 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.09 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.40** | 0.06 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.34 | 0.40 | 0.06 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.16 | -0.18 | 0.05 | 0.00 | -0.19 | 0.02 | 0.09 | -0.04 | 0.15 | -0.04 | -0.06 | 0.24 | -0.02 | 0.04 | 0.14 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.34 | 0.34% | 0.59% | 4.7% |
| 2 | 0.01 | 0.23 | 0.04% | 0.50% | 3.9% |
| 5 | -0.02 | 0.19 | -0.08% | 0.47% | 3.7% |
| 10 | -0.04 | 0.17 | -0.13% | 0.44% | 3.5% |
| 20 | -0.02 | 0.18 | -0.08% | 0.41% | 3.2% |
| 40 | 0.02 | 0.22 | 0.06% | 0.37% | 3.0% |
| 60 | 0.06 | 0.26 | 0.18% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.30 | 0.30 | 0.29 | 0.30 | 0.30 | 0.30 | 0.31 | 0.30 | 0.30 | 0.30 | 0.29 | 0.29 | 0.29 | 0.29 | 0.30 | 0.30 | 0.29 | 0.29 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.20 | -0.52 | -0.20 | -0.52 | -0.20 | -0.52 |
| 2013 | 0.18 | -0.01 | -0.29 | -0.01 | -0.29 | -0.01 | -0.29 |
| 2014 | 0.35 | 0.47 | 0.28 | 0.47 | 0.28 | 0.47 | 0.28 |
| 2015 | 0.26 | 0.86 | 0.61 | 0.86 | 0.61 | 0.86 | 0.61 |
| 2016 | 0.49 | 1.01 | 0.74 | 1.01 | 0.74 | 1.01 | 0.74 |
| 2017 | 0.15 | -0.03 | -0.31 | -0.03 | -0.31 | -0.03 | -0.31 |
| 2018 | 0.73 | 1.98 | 1.72 | 1.98 | 1.72 | 1.98 | 1.72 |
| 2019 | -0.20 | -3.21 | -3.48 | -3.21 | -3.48 | -3.21 | -3.48 |
| 2020 | 0.23 | 0.30 | 0.09 | 0.30 | 0.09 | 0.30 | 0.09 |
| 2021 | 1.07 | 1.80 | 1.59 | 1.80 | 1.59 | 1.80 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: -155% of the gross P&L (12% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.59% against 1.17%).
- Against the market: long side 1.04% a year (Sharpe 0.24), short side 0.12% (Sharpe 0.02; positive = its names lagged the market); long share 90%. Raw: long 8.91%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 1.14% | 0.57 | 0.28 |
| mid | -52% | -0.62% | -0.25 | 0.39 |
| high | 55% | 0.65% | 0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.170% | -14.5% | 1224 |
| ICPT@2012-10-11 | ICPT | -0.165% | -14.0% | 909 |
| SNTS@2004-04-01 |  | 0.162% | 13.8% | 372 |
| SEDG@2015-03-26 | SEDG | 0.155% | 13.2% | 1382 |
| REGI@2012-01-19 | REGI | 0.151% | 12.9% | 789 |
| ALGN@2004-01-02 | ALGN | 0.144% | 12.3% | 1343 |
| RCAP@2013-06-05 | RCAP | 0.142% | 12.1% | 238 |
| SOLR@2008-07-24 |  | 0.128% | 10.9% | 123 |
| DXCM@2005-04-14 | DXCM | 0.120% | 10.2% | 1979 |
| TTD@2016-09-21 | TTD | 0.118% | 10.1% | 1039 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00522 | 281.1% | -1.4668% | -12.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00427 | 295.4% | -1.2622% | -10.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00380 | 171.6% | -0.6528% | -5.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00697 | -92.8% | 0.6470% | 5.5% | yes |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00946 | 66.2% | 0.6262% | 5.3% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00735 | 66.3% | 0.4874% | 4.2% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00727 | 60.6% | 0.4407% | 3.8% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00980 | -44.4% | -0.4356% | -3.7% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00892 | -48.6% | -0.4335% | -3.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00476 | 91.1% | 0.4333% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.31 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **88,867**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
