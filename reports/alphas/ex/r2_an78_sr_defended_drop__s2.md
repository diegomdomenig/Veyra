# r2_an78_sr_defended_drop__s2

As main started one session earlier, DECAY(def, d+2, 21): items known by 15:30 of d+2 are usable at the close of d+2.

Family AN, catalogue idea AN78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.01 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 24% / 89% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | -0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.34 | -0.20 |
| residual Sharpe after momentum and reversal | -0.14 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.08 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.15 | 0.23 |
| P&L t-stat, gross, unsmoothed | -1.07 | -0.61 |
| Sharpe, gross, best-net half-life | 0.04 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.04 | **-0.14** | 0.27 | -0.02 | 0.23 |
| unsmoothed (h0) | -0.34 | -0.35 | 0.21 | -0.11 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.21 | -0.03 | 0.03 | 0.04 | 0.46 | 0.01 | 0.22 | 0.03 | -0.23 | -0.23 | -0.26 | -0.25 | 0.17 | 0.26 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.34 | -6.91% | 4.00% | 31.8% |
| 2 | -0.63 | -0.24 | -4.25% | 2.35% | 18.7% |
| 5 | -0.58 | -0.26 | -3.31% | 1.61% | 12.8% |
| 10 | -0.62 | -0.30 | -2.64% | 1.11% | 8.8% |
| 20 | -0.53 | -0.23 | -1.77% | 0.74% | 5.9% |
| 40 | -0.34 | -0.06 | -0.93% | 0.52% | 4.2% |
| 60 | -0.23 | 0.04 | -0.59% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.00 | -0.01 | 0.01 | 0.01 | 0.04 | -0.01 | 0.02 | 0.01 | 0.02 | 0.03 | -0.01 | 0.02 | -0.03 | -0.01 | -0.03 | -0.07 | -0.08 | -0.05 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -1.27 | -1.58 | 0.37 | -0.34 | -1.27 | -1.58 |
| 2013 | 0.05 | 0.13 | -0.27 | 0.12 | -0.81 | 0.13 | -0.27 |
| 2014 | 0.15 | 1.76 | 1.48 | 0.90 | 0.46 | 1.76 | 1.48 |
| 2015 | 0.02 | -0.72 | -0.98 | -0.50 | -0.85 | -0.72 | -0.98 |
| 2016 | -0.39 | -0.45 | -0.75 | -1.43 | -2.16 | -0.45 | -0.75 |
| 2017 | -0.27 | 0.68 | 0.40 | -1.98 | -2.58 | 0.68 | 0.40 |
| 2018 | -0.08 | 0.66 | 0.37 | -0.92 | -1.65 | 0.66 | 0.37 |
| 2019 | 0.15 | -0.17 | -0.43 | 0.37 | -0.38 | -0.17 | -0.43 |
| 2020 | 0.02 | -0.40 | -0.63 | -0.88 | -1.38 | -0.40 | -0.63 |
| 2021 | 0.22 | 0.30 | 0.06 | 0.09 | -0.39 | 0.30 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.04

- Top 1% of name-days: -15% of the gross P&L (24% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against 0.10%).
- Against the market: long side 0.29% a year (Sharpe 0.14), short side -0.20% (Sharpe -0.10; positive = its names lagged the market); long share 316%. Raw: long 8.16%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 102% | 0.10% | 0.09 | 0.22 |
| mid | 132% | 0.13% | 0.09 | 0.33 |
| high | -133% | -0.14% | -0.08 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.205% | 200.3% | 271 |
| PBYI@2012-10-19 | PBYI | -0.129% | -125.6% | 1846 |
| TSLA@2010-06-29 | TSLA | 0.123% | 120.4% | 2506 |
| ENDP@2004-01-02 | ENDP | -0.112% | -109.7% | 1865 |
| ETSY@2015-04-16 | ETSY | 0.082% | 80.3% | 1297 |
| PTCT@2013-06-20 | PTCT | -0.079% | -76.9% | 1474 |
| MFRM@2011-11-18 |  | -0.078% | -76.6% | 961 |
| SAGE@2014-07-18 | SAGE | 0.078% | 76.2% | 1082 |
| CSTM@2013-05-23 | CSTM | 0.075% | 73.0% | 450 |
| DKS@2004-01-02 | DKS | -0.074% | -72.3% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01231 | -92.8% | 1.1423% | 111.8% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00271 | 295.4% | -0.8016% | -78.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00368 | 193.5% | 0.7128% | 69.8% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | 0.01330 | 49.0% | 0.6511% | 63.7% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01227 | 51.2% | -0.6286% | -61.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01178 | 52.5% | 0.6186% | 60.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.01125 | -55.0% | 0.6186% | 60.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.01138 | -51.9% | 0.5899% | 57.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00515 | 114.4% | -0.5887% | -57.6% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00752 | 67.6% | 0.5087% | 49.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 59% of the gross P&L (16% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -3.21% against -2.66%).
- Against the market: long side -2.64% a year (Sharpe -0.46), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 4.56%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | 0.16% | 0.03 | 0.20 |
| mid | 93% | -2.49% | -0.56 | 0.33 |
| high | 13% | -0.34% | -0.07 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 | GTAT | 0.861% | -32.4% | 45 |
| EB@2018-09-20 | EB | 0.482% | -18.1% | 40 |
| FXCM@2010-12-02 | FXCM | 0.438% | -16.5% | 25 |
| VRX@2004-01-02 | BHC | -0.414% | 15.6% | 182 |
| CCXI@2012-02-08 | CCXI | -0.379% | 14.3% | 24 |
| ZFGN@2014-06-19 | ZFGN | -0.325% | 12.2% | 49 |
| LBIO@2015-02-26 | IOVA | -0.297% | 11.2% | 63 |
| PCTY@2014-03-19 | PCTY | -0.287% | 10.8% | 63 |
| NVRO@2014-11-06 | NVRO | 0.270% | -10.2% | 117 |
| TK@2004-01-02 | TK | 0.269% | -10.1% | 63 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.11440 | -87.3% | 9.9910% | -37.6% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.07673 | -92.8% | 7.1171% | -26.8% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.10636 | 45.6% | -4.8526% | 18.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.06862 | -61.9% | -4.2511% | 16.0% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.06028 | -50.7% | -3.0569% | 11.5% |  |
| 2021-04-21 | THLD@2005-02-04 | MTEM | 0.27470 | 9.5% | 2.6228% | -9.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.02634 | 87.0% | 2.2912% | -8.6% |  |
| 2015-09-28 | HZNP@2011-07-28 | HZNP | 0.10903 | -21.0% | -2.2854% | 8.6% |  |
| 2015-01-22 | FXCM@2010-12-02 | FXCM | -0.06698 | 33.0% | -2.2136% | 8.3% |  |
| 2021-04-16 | THLD@2005-02-04 | MTEM | 0.30313 | -6.8% | -2.0533% | 7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.10 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **93,991**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
