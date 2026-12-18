# r2_fs77_cfo_reclass_up__w126

As the main score, events of the last 126 sessions.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 214% / 42% / 159% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.97% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.58 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.20 | 0.37 |
| residual Sharpe after momentum and reversal | 0.43 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.57 |
| rank IC x 100 | -0.02 | 0.17 |
| IC t-stat | -0.13 | 1.07 |
| P&L t-stat, gross, unsmoothed | 0.68 | 1.27 |
| Sharpe, gross, best-net half-life | 0.44 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.42 |
| best-net half-life | 60 | 40 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.43** | -0.04 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.20 | 0.17 | -0.02 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.01 | -0.07 | 0.10 | 0.02 | -0.05 | -0.04 | -0.02 | 0.04 | 0.09 | 0.06 | 0.10 | -0.01 | -0.07 | 0.03 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.20 | -0.10% | 0.52% | 4.1% |
| 2 | 0.08 | 0.29 | 0.26% | 0.42% | 3.4% |
| 5 | 0.18 | 0.38 | 0.58% | 0.39% | 3.1% |
| 10 | 0.21 | 0.40 | 0.65% | 0.37% | 2.9% |
| 20 | 0.20 | 0.39 | 0.60% | 0.34% | 2.7% |
| 40 | 0.22 | 0.42 | 0.63% | 0.32% | 2.6% |
| 60 | 0.24 | 0.44 | 0.66% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.04 | -0.05 | -0.04 | -0.05 | -0.04 | -0.03 | -0.01 | 0.00 | 0.01 | 0.01 | -0.02 | -0.01 | -0.02 | -0.01 | -0.01 | -0.06 | -0.06 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.53 | -1.78 | -0.48 | -0.81 | -1.53 | -1.78 |
| 2013 | -0.22 | 3.44 | 3.17 | 0.86 | 0.54 | 3.44 | 3.17 |
| 2014 | -0.05 | 1.61 | 1.33 | 1.55 | 1.19 | 1.61 | 1.33 |
| 2015 | 0.36 | -0.80 | -1.03 | -0.33 | -0.58 | -0.80 | -1.03 |
| 2016 | 0.28 | 1.40 | 1.18 | 1.27 | 1.01 | 1.40 | 1.18 |
| 2017 | 1.00 | 1.15 | 0.85 | -0.85 | -1.15 | 1.15 | 0.85 |
| 2018 | 1.27 | -1.45 | -1.74 | -0.05 | -0.22 | -1.45 | -1.74 |
| 2019 | -1.16 | 0.33 | 0.18 | -0.30 | -0.49 | 0.33 | 0.18 |
| 2020 | -0.53 | -0.37 | -0.53 | -0.44 | -0.62 | -0.37 | -0.53 |
| 2021 | -0.51 | 1.32 | 1.15 | 1.02 | 0.83 | 1.32 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 214% of the gross P&L (42% of the absolute contributions); top 10 names: 159%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.15% against 1.21%).
- Against the market: long side 0.26% a year (Sharpe 0.12), short side 0.97% (Sharpe 0.44; positive = its names lagged the market); long share 21%. Raw: long 7.93%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 1.34% | 0.69 | 0.30 |
| mid | 18% | 0.22% | 0.12 | 0.30 |
| high | -28% | -0.34% | -0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.420% | 34.6% | 1791 |
| PETD@2004-01-02 | PDCE | 0.316% | 26.0% | 2337 |
| AMD@2004-01-02 | AMD | 0.309% | 25.5% | 1394 |
| RUN@2015-08-05 | RUN | -0.262% | -21.6% | 1162 |
| DVN@2004-01-02 | DVN | 0.215% | 17.8% | 2379 |
| CATS@2017-04-26 | OTRK | 0.199% | 16.5% | 315 |
| BCEI@2011-12-15 |  | 0.197% | 16.3% | 1349 |
| NPO@2004-01-02 | NPO | 0.183% | 15.1% | 2340 |
| EBIX@2004-01-02 | EBIX | 0.178% | 14.7% | 2327 |
| VLY@2004-01-02 | VLY | 0.172% | 14.2% | 2379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02751 | -39.7% | 1.0914% | 9.0% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02367 | -39.9% | -0.9444% | -7.8% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02338 | 35.8% | 0.8366% | 6.9% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01685 | 46.3% | -0.7808% | -6.4% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03158 | -24.7% | 0.7804% | 6.4% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02249 | -33.7% | 0.7580% | 6.3% |  |
| 2020-03-18 | SERV@2014-06-26 | SERV | 0.03020 | -23.6% | -0.7119% | -5.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01829 | 38.8% | -0.7089% | -5.9% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.02996 | -23.2% | 0.6960% | 5.7% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01422 | -47.8% | 0.6790% | 5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.20

- Top 1% of name-days: 225% of the gross P&L (48% of the absolute contributions); top 10 names: 239%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.58% against 0.64%).
- Against the market: long side -0.28% a year (Sharpe -0.11), short side 0.96% (Sharpe 0.37; positive = its names lagged the market); long share -42%. Raw: long 7.28%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 178% | 1.13% | 0.52 | 0.29 |
| mid | 39% | 0.25% | 0.12 | 0.28 |
| high | -117% | -0.75% | -0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.355% | 55.6% | 1671 |
| PETD@2004-01-02 | PDCE | 0.346% | 54.2% | 2217 |
| UHS@2004-01-02 | UHS | -0.222% | -34.8% | 2259 |
| TSLA@2010-06-29 | TSLA | 0.218% | 34.2% | 2220 |
| EBIX@2004-01-02 | EBIX | 0.208% | 32.6% | 2207 |
| VLY@2004-01-02 | VLY | 0.207% | 32.4% | 2259 |
| AMD@2004-01-02 | AMD | 0.204% | 32.0% | 1274 |
| CATS@2017-04-26 | OTRK | 0.202% | 31.6% | 315 |
| EXAS@2004-01-02 | EXAS | 0.196% | 30.7% | 2211 |
| TTD@2016-09-21 | TTD | -0.190% | -29.8% | 812 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.02783 | -42.5% | -1.1827% | -18.6% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02715 | -39.7% | 1.0770% | 16.9% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.02782 | -37.4% | -1.0402% | -16.3% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02781 | 35.8% | 0.9951% | 15.6% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.02697 | -35.2% | -0.9503% | -14.9% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02366 | -39.9% | -0.9439% | -14.8% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02008 | -44.5% | 0.8939% | 14.0% |  |
| 2017-09-07 | RH@2012-11-02 | RH | 0.01765 | 44.8% | 0.7901% | 12.4% |  |
| 2021-11-08 | BLNK@2018-02-14 | BLNK | 0.03208 | 24.3% | 0.7786% | 12.2% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01636 | 46.3% | -0.7582% | -11.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.04 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **32,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
