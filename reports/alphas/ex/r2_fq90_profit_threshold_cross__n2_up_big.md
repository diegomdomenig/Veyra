# r2_fq90_profit_threshold_cross__n2_up_big

Net-income up-events, streak 2, in the 1,000 largest names only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.56 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.61 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 328% / 35% / 112% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -1.05 |
| IC t-stat (Newey-West, 10 lags) | -2.74 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.46 | 0.52 |
| residual Sharpe after momentum and reversal | 0.56 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.63 |
| rank IC x 100 | -0.43 | -0.60 |
| IC t-stat | -2.74 | -2.45 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.78 |
| Sharpe, gross, best-net half-life | 0.59 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.43 |
| best-net half-life | 5 | 5 |
| style R² | 0.06 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.59 | **0.56** | 0.11 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.46 | 0.41 | 0.12 | -0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.02 | -0.01 | -0.03 | 0.03 | 0.18 | 0.03 | -0.04 | 0.03 | -0.06 | -0.05 | -0.06 | 0.03 | 0.09 | 0.06 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.46 | 0.06% | 0.83% | 6.5% |
| 2 | 0.26 | 0.54 | 0.62% | 0.49% | 3.9% |
| 5 | 0.35 | 0.59 | 0.85% | 0.42% | 3.4% |
| 10 | 0.25 | 0.48 | 0.63% | 0.39% | 3.1% |
| 20 | 0.31 | 0.54 | 0.76% | 0.35% | 2.8% |
| 40 | -0.10 | 0.13 | -0.23% | 0.31% | 2.5% |
| 60 | -0.08 | 0.15 | -0.20% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.43 | -0.39 | -0.38 | -0.41 | -0.38 | -0.35 | -0.43 | -0.39 | -0.34 | -0.35 | -0.40 | -0.45 | -0.50 | -0.47 | -0.44 | -0.44 | -0.46 | -0.50 | -0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.61 | 0.44 | 0.20 | -0.28 | 0.61 | 0.44 |
| 2013 | -0.56 | 0.17 | -0.17 | 0.78 | 0.23 | 0.17 | -0.17 |
| 2014 | -0.65 | 1.18 | 0.91 | 1.08 | 0.62 | 1.18 | 0.91 |
| 2015 | -0.11 | 1.63 | 1.37 | 1.24 | 0.77 | 1.63 | 1.37 |
| 2016 | 0.58 | -1.45 | -1.68 | -1.56 | -2.30 | -1.45 | -1.68 |
| 2017 | -0.70 | 1.19 | 0.88 | 0.95 | 0.47 | 1.19 | 0.88 |
| 2018 | -0.54 | 0.10 | -0.21 | -0.31 | -0.72 | 0.10 | -0.21 |
| 2019 | -0.63 | -0.08 | -0.31 | -0.58 | -1.05 | -0.08 | -0.31 |
| 2020 | -0.41 | 1.54 | 1.38 | 1.22 | 0.94 | 1.54 | 1.38 |
| 2021 | -0.12 | 1.03 | 0.73 | 1.20 | 0.74 | 1.03 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.59

- Top 1% of name-days: 328% of the gross P&L (35% of the absolute contributions); top 10 names: 112%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.46% against 1.45%).
- Against the market: long side 1.38% a year (Sharpe 0.41), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 8.15%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.12% | -0.27 | 0.02 |
| mid | 71% | 1.02% | 0.70 | 0.24 |
| high | 38% | 0.55% | 0.28 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.197% | 13.6% | 1759 |
| CCw@2015-06-19 | CC | 0.183% | 12.7% | 1107 |
| VRTX@2004-01-02 | VRTX | 0.182% | 12.6% | 1759 |
| AMD@2004-01-02 | AMD | 0.170% | 11.8% | 1253 |
| SQ@2015-11-19 | SQ | 0.165% | 11.4% | 1116 |
| FSL@2011-05-26 | FSL | 0.164% | 11.3% | 474 |
| NVCR@2015-10-02 | NVCR | 0.144% | 9.9% | 710 |
| VRX@2004-01-02 | BHC | 0.140% | 9.7% | 1759 |
| FSLR@2006-11-17 | FSLR | 0.138% | 9.5% | 1759 |
| PMTC@2004-01-02 | PTC | 0.136% | 9.4% | 1759 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02404 | 55.4% | 1.3308% | 9.2% |  |
| 2016-05-11 | ODP@2004-01-02 | ODP | 0.02184 | -40.4% | -0.8822% | -6.1% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | 0.02293 | 35.3% | 0.8090% | 5.6% |  |
| 2016-11-10 | CAG@2004-01-02 | CAG | 0.02418 | -28.3% | -0.6844% | -4.7% |  |
| 2020-08-19 | BMRN@2004-01-02 | BMRN | 0.01902 | -35.3% | -0.6711% | -4.6% |  |
| 2018-05-11 | SYMC@2004-01-02 | SYMC | 0.01873 | -33.1% | -0.6202% | -4.3% |  |
| 2016-04-12 | HZNP@2011-07-28 | HZNP | 0.02315 | -26.3% | -0.6097% | -4.2% |  |
| 2012-01-27 | CPHD@2004-01-02 | CPHD | 0.02269 | 25.6% | 0.5807% | 4.0% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | 0.01759 | 27.5% | 0.4841% | 3.3% |  |
| 2012-01-03 | WMB@2004-01-02 | WMB | 0.02342 | -18.8% | -0.4397% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: 403% of the gross P&L (33% of the absolute contributions); top 10 names: 124%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.09% against 1.04%).
- Against the market: long side 1.05% a year (Sharpe 0.33), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 7.41%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -15% | -0.15% | -0.38 | 0.02 |
| mid | 67% | 0.69% | 0.50 | 0.22 |
| high | 48% | 0.50% | 0.28 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.215% | 20.6% | 1580 |
| CCw@2015-06-19 | CC | 0.204% | 19.5% | 991 |
| TSLA@2010-06-29 | TSLA | 0.197% | 18.9% | 1582 |
| LCC@2005-09-27 | AAL | 0.168% | 16.2% | 1558 |
| SQ@2015-11-19 | SQ | 0.163% | 15.6% | 1084 |
| ENPH@2012-03-30 | ENPH | -0.150% | -14.4% | 473 |
| VRX@2004-01-02 | BHC | 0.141% | 13.5% | 1582 |
| NVCR@2015-10-02 | NVCR | 0.124% | 11.9% | 673 |
| CBST@2004-01-02 |  | 0.121% | 11.6% | 374 |
| EXPI@2018-05-21 | EXPI | 0.114% | 10.9% | 265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-08 | CBST@2004-01-02 | CBST | 0.02282 | 35.3% | 0.8052% | 7.7% |  |
| 2018-05-11 | SYMC@2004-01-02 | SYMC | 0.02180 | -33.1% | -0.7218% | -6.9% |  |
| 2020-08-19 | BMRN@2004-01-02 | BMRN | 0.02024 | -35.3% | -0.7142% | -6.9% |  |
| 2016-11-10 | CAG@2004-01-02 | CAG | 0.02179 | -28.3% | -0.6166% | -5.9% |  |
| 2016-04-12 | HZNP@2011-07-28 | HZNP | 0.02322 | -26.3% | -0.6118% | -5.9% |  |
| 2019-10-30 | ENPH@2012-03-30 | ENPH | 0.02238 | -25.5% | -0.5712% | -5.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00466 | 108.3% | 0.5049% | 4.9% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | 0.01686 | 27.5% | 0.4640% | 4.5% |  |
| 2020-09-08 | TSLA@2010-06-29 | TSLA | 0.02192 | -21.1% | -0.4617% | -4.4% |  |
| 2012-01-03 | WMB@2004-01-02 | WMB | 0.02368 | -18.8% | -0.4445% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.53 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **91,639**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
