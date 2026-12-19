# r2_fc63_asset_growth_by_funding__debt

-SD4(lt_debt + debt_current) / AX[4] (the debt part of ext); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names (FC63 c).

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.06 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -312% / 12% / -115% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 33% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.25% / -0.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | -0.07 |
| residual Sharpe after momentum and reversal | 0.02 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.12 |
| rank IC x 100 | 0.15 | 0.09 |
| IC t-stat | 1.80 | 0.94 |
| P&L t-stat, gross, unsmoothed | 0.28 | -0.20 |
| Sharpe, gross, best-net half-life | 0.10 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.02** | 0.19 | -0.06 | 0.23 |
| unsmoothed (h0) | 0.10 | 0.02 | 0.19 | -0.06 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.19 | 0.19 | -0.02 | 0.01 | -0.05 | 0.39 | 0.14 | 0.28 | -0.00 | -0.24 | -0.38 | -0.24 | -0.52 | 0.14 | 0.40 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.10 | -0.53% | 0.47% | 3.7% |
| 2 | -0.31 | 0.03 | -0.59% | 0.40% | 3.2% |
| 5 | -0.31 | 0.02 | -0.59% | 0.38% | 3.0% |
| 10 | -0.30 | 0.02 | -0.56% | 0.36% | 2.8% |
| 20 | -0.28 | 0.03 | -0.52% | 0.33% | 2.6% |
| 40 | -0.25 | 0.05 | -0.45% | 0.30% | 2.4% |
| 60 | -0.20 | 0.10 | -0.36% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.13 | 0.13 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.14 | 0.12 | 0.11 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -1.42 | -1.97 | -1.42 | -1.97 | -0.52 | -0.91 |
| 2013 | -0.36 | -1.60 | -2.15 | -1.60 | -2.15 | -1.45 | -1.85 |
| 2014 | 0.35 | 2.61 | 2.15 | 2.61 | 2.15 | 1.60 | 1.28 |
| 2015 | 0.61 | 1.66 | 1.36 | 1.66 | 1.36 | 1.45 | 1.20 |
| 2016 | -0.14 | -1.36 | -1.66 | -1.36 | -1.66 | -2.00 | -2.24 |
| 2017 | 0.36 | 0.26 | -0.27 | 0.26 | -0.27 | -0.16 | -0.56 |
| 2018 | 0.51 | 0.85 | 0.40 | 0.85 | 0.40 | 1.37 | 1.01 |
| 2019 | -0.14 | -2.05 | -2.42 | -2.05 | -2.42 | -1.93 | -2.24 |
| 2020 | 0.59 | 1.25 | 0.97 | 1.25 | 0.97 | 1.40 | 1.16 |
| 2021 | -0.14 | -0.05 | -0.52 | -0.05 | -0.52 | 0.53 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -312% of the gross P&L (12% of the absolute contributions); top 10 names: -115%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.12% against 0.19%).
- Against the market: long side 0.35% a year (Sharpe 0.18), short side -0.14% (Sharpe -0.09; positive = its names lagged the market); long share 166%. Raw: long 8.21%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.07% | 0.07 | 0.29 |
| mid | 112% | 0.22% | 0.19 | 0.36 |
| high | -47% | -0.09% | -0.09 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.092% | 48.0% | 1199 |
| TSLA@2010-06-29 | TSLA | -0.068% | -35.6% | 2238 |
| HTI@2004-11-01 | HALO | -0.066% | -34.3% | 1538 |
| AXSM@2015-11-19 | AXSM | -0.063% | -32.7% | 455 |
| ETSY@2015-04-16 | ETSY | -0.062% | -32.5% | 1128 |
| RCAP@2013-06-05 | RCAP | 0.056% | 29.3% | 238 |
| AAOI@2013-09-26 | AAOI | -0.055% | -28.4% | 919 |
| PODD@2007-05-15 | PODD | -0.054% | -28.1% | 1732 |
| CVNA@2017-04-28 | CVNA | -0.050% | -26.1% | 855 |
| SOLR@2008-07-24 |  | 0.049% | 25.6% | 164 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00256 | 171.6% | -0.4385% | -22.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00267 | -92.8% | 0.2477% | 12.9% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00189 | 130.0% | 0.2462% | 12.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00322 | 70.5% | -0.2271% | -11.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00330 | 66.2% | 0.2183% | 11.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00201 | 97.6% | -0.1960% | -10.2% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00283 | -68.0% | -0.1921% | -10.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00157 | 120.1% | -0.1885% | -9.8% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00322 | -55.8% | -0.1796% | -9.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00206 | 85.8% | -0.1764% | -9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.30 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **87,453**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
