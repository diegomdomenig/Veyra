# r2_fc63_asset_growth_by_funding__g20

The main among firms with dA > 0.20 (gate plateau); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.05 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.12 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1413% / 22% / -571% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 4.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / 0.03% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.07 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.08 |
| residual Sharpe after momentum and reversal | 0.05 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.08 |
| rank IC x 100 | 0.24 | 0.32 |
| IC t-stat | 3.83 | 4.14 |
| P&L t-stat, gross, unsmoothed | -0.34 | -0.23 |
| Sharpe, gross, best-net half-life | -0.05 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.05 | **0.05** | -0.04 | -0.08 | 0.01 |
| unsmoothed (h0) | -0.12 | -0.05 | 0.01 | -0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.15 | -0.25 | 0.07 | 0.04 | -0.17 | -0.09 | 0.09 | -0.09 | 0.14 | 0.05 | 0.04 | 0.36 | 0.03 | -0.07 | 0.19 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | -0.12 | -1.26% | 0.59% | 4.7% |
| 2 | -0.38 | -0.17 | -1.35% | 0.50% | 3.9% |
| 5 | -0.38 | -0.17 | -1.32% | 0.46% | 3.7% |
| 10 | -0.37 | -0.17 | -1.25% | 0.44% | 3.5% |
| 20 | -0.34 | -0.14 | -1.13% | 0.40% | 3.2% |
| 40 | -0.29 | -0.09 | -0.92% | 0.37% | 2.9% |
| 60 | -0.24 | -0.05 | -0.76% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.23 | 0.22 | 0.22 | 0.22 | 0.23 | 0.23 | 0.23 | 0.21 | 0.22 | 0.22 | 0.21 | 0.21 | 0.21 | 0.22 | 0.23 | 0.23 | 0.22 | 0.22 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | -0.85 | -1.08 | -0.33 | -0.65 | -0.85 | -1.08 |
| 2013 | 0.01 | 0.37 | 0.16 | -0.35 | -0.62 | 0.37 | 0.16 |
| 2014 | 0.43 | -0.22 | -0.37 | 0.10 | -0.08 | -0.22 | -0.37 |
| 2015 | 0.23 | 1.32 | 1.12 | 1.23 | 0.98 | 1.32 | 1.12 |
| 2016 | 0.36 | 0.02 | -0.18 | 0.56 | 0.32 | 0.02 | -0.18 |
| 2017 | 0.06 | -0.88 | -1.10 | -0.34 | -0.60 | -0.88 | -1.10 |
| 2018 | 0.28 | 0.65 | 0.44 | 0.52 | 0.27 | 0.65 | 0.44 |
| 2019 | -0.13 | -2.73 | -2.96 | -3.20 | -3.48 | -2.73 | -2.96 |
| 2020 | 0.02 | -0.47 | -0.64 | -1.08 | -1.28 | -0.47 | -0.64 |
| 2021 | 0.96 | 1.68 | 1.51 | 1.37 | 1.16 | 1.68 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.05

- Top 1% of name-days: 1413% of the gross P&L (22% of the absolute contributions); top 10 names: -571%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.37% against -0.16%).
- Against the market: long side -0.21% a year (Sharpe -0.06), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 118%. Raw: long 7.67%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -267% | 0.42% | 0.24 | 0.29 |
| mid | 622% | -0.99% | -0.43 | 0.38 |
| high | -255% | 0.40% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADPT@2014-06-25 | ADPT | -0.208% | 131.3% | 420 |
| TTD@2016-09-21 | TTD | 0.203% | -128.2% | 1039 |
| SEDG@2015-03-26 | SEDG | 0.162% | -102.3% | 1421 |
| ALGN@2004-01-02 | ALGN | 0.158% | -99.8% | 2517 |
| RCAP@2013-06-05 | RCAP | 0.155% | -97.9% | 252 |
| EPAM@2012-02-08 | EPAM | 0.152% | -96.1% | 2098 |
| ICPT@2012-10-11 | ICPT | -0.147% | 92.9% | 2014 |
| CORT@2004-04-14 | CORT | 0.145% | -91.2% | 1177 |
| ANET@2014-06-06 | ANET | 0.143% | -90.1% | 1611 |
| VEEV@2013-10-16 | VEEV | 0.142% | -89.4% | 1775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00521 | 281.1% | -1.4651% | 92.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00256 | 295.4% | -0.7563% | 47.8% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00803 | -68.0% | -0.5460% | 34.5% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00890 | -57.4% | -0.5108% | 32.3% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00754 | 58.5% | 0.4407% | -27.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00247 | 171.6% | -0.4230% | 26.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00462 | 85.8% | -0.3965% | 25.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00416 | 91.1% | 0.3788% | -23.9% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00769 | 47.2% | -0.3625% | 22.9% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00470 | 76.3% | -0.3588% | 22.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 631% of the gross P&L (12% of the absolute contributions); top 10 names: -137%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.18% against -0.42%).
- Against the market: long side -0.26% a year (Sharpe -0.06), short side -0.18% (Sharpe -0.04; positive = its names lagged the market); long share 59%. Raw: long 7.62%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -85% | 0.35% | 0.18 | 0.28 |
| mid | 238% | -0.99% | -0.40 | 0.39 |
| high | -53% | 0.22% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADPT@2014-06-25 | ADPT | -0.233% | 56.0% | 420 |
| TTD@2016-09-21 | TTD | 0.205% | -49.5% | 1039 |
| REGI@2012-01-19 | REGI | 0.176% | -42.3% | 789 |
| ICPT@2012-10-11 | ICPT | -0.175% | 42.2% | 909 |
| FLGT@2016-09-29 | FLGT | 0.174% | -41.9% | 442 |
| ACAD@2004-05-27 | ACAD | -0.158% | 38.2% | 1224 |
| ALGN@2004-01-02 | ALGN | 0.152% | -36.7% | 1546 |
| EPAM@2012-02-08 | EPAM | 0.144% | -34.8% | 1987 |
| ANET@2014-06-06 | ANET | 0.144% | -34.7% | 1433 |
| SEDG@2015-03-26 | SEDG | 0.139% | -33.5% | 1382 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00537 | 281.1% | -1.5097% | 36.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00358 | 295.4% | -1.0583% | 25.5% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00958 | -68.0% | -0.6513% | 15.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00374 | 171.6% | -0.6418% | 15.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00942 | 66.2% | 0.6233% | -15.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00658 | -92.8% | 0.6100% | -14.7% | yes |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.01186 | 46.8% | 0.5553% | -13.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00478 | 114.4% | -0.5462% | 13.2% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00887 | -57.4% | -0.5090% | 12.3% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.01046 | -48.6% | -0.5083% | 12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.29 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **87,971**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
