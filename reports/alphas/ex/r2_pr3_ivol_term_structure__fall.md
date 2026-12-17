# r2_pr3_ivol_term_structure__fall

Main score, only where the 21-session residual return is zero or negative.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.05 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.02 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 273% / 14% / 118% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.16% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.07 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.38 | -0.41 |
| residual Sharpe after momentum and reversal | -0.05 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | -0.01 |
| rank IC x 100 | -0.12 | -0.10 |
| IC t-stat | -1.37 | -1.03 |
| P&L t-stat, gross, unsmoothed | -1.14 | -1.32 |
| Sharpe, gross, best-net half-life | 0.15 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.15 | **-0.05** | 0.25 | 0.00 | 0.26 |
| unsmoothed (h0) | -0.38 | -0.41 | 0.12 | -0.06 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.13 | 0.38 | -0.11 | 0.00 | 0.34 | 0.50 | 0.01 | 0.26 | -0.13 | -0.26 | -0.36 | -0.41 | -0.23 | 0.31 | 0.55 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.86 | -0.38 | -5.67% | 4.67% | 37.1% |
| 2 | -1.58 | -0.29 | -2.97% | 2.17% | 17.2% |
| 5 | -1.21 | -0.26 | -2.23% | 1.49% | 11.9% |
| 10 | -0.84 | -0.13 | -1.57% | 1.08% | 8.6% |
| 20 | -0.34 | 0.10 | -0.68% | 0.63% | 5.0% |
| 40 | -0.15 | 0.15 | -0.34% | 0.43% | 3.4% |
| 60 | -0.13 | 0.15 | -0.30% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.14 | -0.18 | -0.17 | -0.05 | -0.06 | -0.05 | -0.05 | -0.06 | -0.05 | -0.11 | -0.04 | -0.04 | -0.05 | -0.10 | -0.11 | -0.10 | -0.13 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | -0.57 | -1.03 | 0.46 | -2.75 | -0.40 | -0.82 |
| 2013 | 0.15 | 0.89 | 0.39 | 1.49 | -1.89 | 0.88 | 0.44 |
| 2014 | -0.05 | 0.89 | 0.40 | -0.42 | -3.21 | 0.60 | 0.17 |
| 2015 | -0.26 | 0.11 | -0.16 | -1.37 | -3.93 | 0.03 | -0.22 |
| 2016 | -0.02 | -2.18 | -2.48 | -1.00 | -3.48 | -2.22 | -2.48 |
| 2017 | 0.46 | 0.38 | -0.04 | 1.58 | -1.44 | 0.77 | 0.39 |
| 2018 | -0.35 | 0.75 | 0.42 | -1.36 | -4.10 | 0.70 | 0.42 |
| 2019 | -0.21 | 0.26 | -0.15 | -1.04 | -4.17 | 0.15 | -0.19 |
| 2020 | -0.13 | 1.08 | 0.88 | 0.12 | -1.40 | 1.09 | 0.90 |
| 2021 | -0.81 | -0.06 | -0.31 | -1.83 | -4.14 | -0.04 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.15

- Top 1% of name-days: 273% of the gross P&L (14% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against 0.34%).
- Against the market: long side 0.54% a year (Sharpe 0.38), short side -0.15% (Sharpe -0.14; positive = its names lagged the market); long share 137%. Raw: long 8.34%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -135% | -0.46% | -0.49 | 0.32 |
| mid | 84% | 0.29% | 0.26 | 0.34 |
| high | 151% | 0.51% | 0.49 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.103% | 30.2% | 943 |
| TSLA@2010-06-29 | TSLA | 0.070% | 20.5% | 2442 |
| GME@2004-01-02 | GME | 0.067% | 19.8% | 2271 |
| STRP@2013-08-01 |  | 0.062% | 18.3% | 332 |
| ZS@2018-03-16 | ZS | 0.054% | 15.9% | 507 |
| PBYI@2012-10-19 | PBYI | -0.054% | -15.8% | 1772 |
| TTD@2016-09-21 | TTD | 0.051% | 15.1% | 866 |
| NFLX@2004-01-02 | NFLX | 0.049% | 14.5% | 2497 |
| TKMR@2010-11-15 | ABUS | -0.046% | -13.5% | 224 |
| AMC@2013-12-18 | AMC | 0.044% | 12.9% | 1272 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00258 | 145.0% | 0.3736% | 11.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00152 | 230.9% | 0.3519% | 10.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00221 | 151.2% | 0.3347% | 9.8% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00390 | -64.0% | -0.2494% | -7.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00242 | 85.3% | 0.2063% | 6.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00171 | 119.6% | -0.2046% | -6.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00198 | 95.2% | 0.1885% | 5.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00326 | -57.8% | -0.1885% | -5.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00201 | -92.8% | 0.1860% | 5.5% | yes |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.00271 | 68.1% | 0.1843% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: 5% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -0.77% against -0.75%).
- Against the market: long side 1.23% a year (Sharpe 0.66), short side -1.95% (Sharpe -0.93; positive = its names lagged the market); long share -169%. Raw: long 9.06%, short -9.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 138% | -1.03% | -0.87 | 0.33 |
| mid | -34% | 0.26% | 0.23 | 0.33 |
| high | -3% | 0.02% | 0.02 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCRX@2004-01-02 | BCRX | -0.053% | 7.1% | 499 |
| DXCM@2005-04-14 | DXCM | 0.048% | -6.5% | 1050 |
| OSTK@2004-01-02 | OSTK | -0.045% | 6.0% | 1190 |
| ITMN@2004-01-02 |  | -0.043% | 5.7% | 353 |
| RAVN@2004-01-02 |  | -0.043% | 5.7% | 1399 |
| ATRO@2004-01-02 | ATRO | -0.043% | 5.7% | 958 |
| VRTX@2004-01-02 | VRTX | 0.042% | -5.7% | 1268 |
| TTD@2016-09-21 | TTD | 0.042% | -5.7% | 364 |
| SIGY@2004-01-02 | SIG | -0.042% | 5.6% | 1180 |
| AKN@2004-11-24 | AKRX | -0.041% | 5.6% | 840 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00256 | 170.8% | -0.4375% | 5.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00265 | 145.0% | 0.3842% | -5.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00271 | 119.6% | -0.3246% | 4.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00347 | 84.2% | -0.2922% | 3.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00234 | 121.7% | -0.2844% | 3.8% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00384 | -64.0% | -0.2457% | 3.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00251 | -92.8% | 0.2328% | -3.1% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00149 | 146.0% | -0.2171% | 2.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00298 | -72.0% | 0.2143% | -2.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00457 | 46.8% | 0.2137% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | 0.06 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
