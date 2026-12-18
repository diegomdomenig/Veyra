# r2_pr20_semibeta_spread__mc

(βN − βM⁻) ⟂ β, exact window centring, monthly formation (252 sessions).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.10 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.12 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.16 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.16 | 0.13 |
| residual Sharpe after momentum and reversal | -0.10 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.09 |
| rank IC x 100 | 0.15 | 0.12 |
| IC t-stat | 1.29 | 0.85 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.43 |
| Sharpe, gross, best-net half-life | 0.18 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.03 |
| best-net half-life | 40 | 20 |
| style R² | 0.40 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.18 | **-0.10** | 0.19 | 0.10 | 0.18 |
| unsmoothed (h0) | 0.16 | -0.24 | 0.23 | 0.18 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.05 | 0.26 | 0.10 | -0.11 | 0.22 | 0.38 | -0.15 | 0.46 | -0.09 | -0.25 | -0.24 | -0.24 | -0.21 | 0.37 | 0.40 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.16 | -0.35% | 0.49% | 3.9% |
| 2 | -0.13 | 0.15 | -0.32% | 0.43% | 3.4% |
| 5 | -0.11 | 0.16 | -0.26% | 0.39% | 3.1% |
| 10 | -0.09 | 0.17 | -0.21% | 0.36% | 2.9% |
| 20 | -0.08 | 0.18 | -0.17% | 0.33% | 2.6% |
| 40 | -0.07 | 0.18 | -0.17% | 0.31% | 2.5% |
| 60 | -0.10 | 0.15 | -0.22% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.14 | 0.12 | 0.11 | 0.12 | 0.10 | 0.11 | 0.12 | 0.10 | 0.11 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.09 | 0.10 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.08 | -0.27 | 0.05 | -0.40 | -0.04 | -0.39 |
| 2013 | 0.44 | 1.26 | 0.86 | 1.14 | 0.62 | 1.38 | 1.00 |
| 2014 | -0.26 | 0.34 | -0.02 | 0.14 | -0.31 | 0.14 | -0.21 |
| 2015 | 0.02 | 0.16 | -0.16 | 0.22 | -0.15 | 0.12 | -0.21 |
| 2016 | 0.03 | -1.10 | -1.31 | -0.94 | -1.20 | -1.21 | -1.42 |
| 2017 | 0.89 | 1.70 | 1.40 | 1.37 | 0.95 | 1.67 | 1.40 |
| 2018 | -0.48 | -1.71 | -2.12 | -1.79 | -2.30 | -1.34 | -1.73 |
| 2019 | 0.17 | 0.33 | -0.02 | 0.33 | -0.11 | 0.48 | 0.14 |
| 2020 | 0.69 | 1.49 | 1.26 | 1.31 | 1.10 | 1.35 | 1.11 |
| 2021 | 0.08 | -0.34 | -0.49 | -0.36 | -0.56 | -0.26 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.18

- Top 1% of name-days: -2% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.26% against 0.41%).
- Against the market: long side 0.20% a year (Sharpe 0.13), short side 0.22% (Sharpe 0.17; positive = its names lagged the market); long share 47%. Raw: long 8.05%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -93% | -0.38% | -0.33 | 0.36 |
| mid | 89% | 0.37% | 0.32 | 0.34 |
| high | 103% | 0.42% | 0.42 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.050% | -12.2% | 2285 |
| AMC@2013-12-18 | AMC | -0.043% | -10.4% | 1491 |
| CDIS@2004-01-02 | HLX | 0.036% | 8.8% | 1968 |
| SHOP@2015-05-21 | SHOP | 0.035% | 8.7% | 1407 |
| SDRL@2010-04-15 | SDRL | 0.034% | 8.2% | 1151 |
| ARRY@2004-01-02 |  | -0.033% | -8.0% | 1023 |
| MGNX@2013-10-10 | MGNX | 0.032% | 7.8% | 1742 |
| BOOT@2014-10-30 | BOOT | 0.032% | 7.7% | 1471 |
| SSYS@2004-01-02 | SSYS | -0.031% | -7.6% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.031% | -7.6% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00102 | 295.4% | 0.3017% | 7.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 230.9% | 0.2683% | 6.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00182 | 95.2% | -0.1732% | -4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00099 | 168.1% | -0.1660% | -4.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1468% | 3.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00150 | 98.0% | -0.1467% | -3.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1453% | -3.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00141 | 101.1% | 0.1427% | 3.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1417% | -3.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1319% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -22% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.26% against 0.39%).
- Against the market: long side 0.28% a year (Sharpe 0.17), short side 0.12% (Sharpe 0.09; positive = its names lagged the market); long share 69%. Raw: long 8.14%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -105% | -0.41% | -0.36 | 0.36 |
| mid | 92% | 0.36% | 0.31 | 0.34 |
| high | 112% | 0.44% | 0.39 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -12.5% | 2285 |
| AMC@2013-12-18 | AMC | -0.039% | -10.0% | 1491 |
| TDSC@2004-01-02 | DDD | -0.038% | -9.7% | 2434 |
| MED@2004-01-02 | MED | -0.038% | -9.7% | 2517 |
| CDIS@2004-01-02 | HLX | 0.038% | 9.6% | 1968 |
| SHOP@2015-05-21 | SHOP | 0.035% | 9.0% | 1407 |
| NVAX@2004-01-02 | NVAX | -0.035% | -9.0% | 985 |
| SPWRA@2008-09-30 | SPWR | 0.035% | 8.8% | 2331 |
| GIII@2004-01-02 | GIII | 0.033% | 8.4% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.033% | 8.3% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2325% | 5.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1580% | -4.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00117 | 134.8% | -0.1577% | -4.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00157 | 98.0% | -0.1542% | -3.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00158 | 95.2% | -0.1503% | -3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1500% | 3.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1489% | 3.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00084 | 172.2% | -0.1443% | -3.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00136 | 101.1% | 0.1372% | 3.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00090 | 151.2% | 0.1355% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.17 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **9,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
