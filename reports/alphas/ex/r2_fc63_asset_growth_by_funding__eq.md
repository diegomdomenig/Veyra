# r2_fc63_asset_growth_by_funding__eq

-(equity issued + option proceeds - buyback) / AX[4] (the equity part of ext); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names (FC63 c).

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.03 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -226% / 12% / 110% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.92% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.93% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | 0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.07 | 0.00 |
| residual Sharpe after momentum and reversal | 0.13 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.10 |
| rank IC x 100 | 0.04 | 0.22 |
| IC t-stat | 0.42 | 1.87 |
| P&L t-stat, gross, unsmoothed | -0.22 | 0.00 |
| Sharpe, gross, best-net half-life | -0.07 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.57 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.07 | **0.13** | -0.29 | 0.01 | 0.27 |
| unsmoothed (h0) | -0.07 | 0.13 | -0.29 | 0.01 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.07 | -0.37 | 0.04 | 0.03 | -0.15 | -0.49 | -0.00 | -0.45 | 0.06 | 0.37 | 0.38 | 0.53 | 0.39 | -0.36 | 0.57 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | -0.07 | -0.92% | 0.48% | 3.8% |
| 2 | -0.38 | -0.12 | -0.96% | 0.40% | 3.1% |
| 5 | -0.40 | -0.16 | -1.01% | 0.37% | 2.9% |
| 10 | -0.43 | -0.19 | -1.08% | 0.34% | 2.7% |
| 20 | -0.47 | -0.24 | -1.17% | 0.32% | 2.5% |
| 40 | -0.50 | -0.28 | -1.22% | 0.29% | 2.3% |
| 60 | -0.51 | -0.29 | -1.22% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.03 | 0.03 | 0.04 | 0.04 | 0.04 | 0.03 | 0.04 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.21 | 0.63 | 1.21 | 0.63 | 1.21 | 0.63 |
| 2013 | 0.36 | -0.31 | -0.80 | -0.31 | -0.80 | -0.31 | -0.80 |
| 2014 | -0.05 | -0.58 | -0.92 | -0.58 | -0.92 | -0.58 | -0.92 |
| 2015 | -0.25 | -0.81 | -1.10 | -0.81 | -1.10 | -0.81 | -1.10 |
| 2016 | 0.17 | 1.50 | 1.19 | 1.50 | 1.19 | 1.50 | 1.19 |
| 2017 | 0.11 | -0.38 | -0.78 | -0.38 | -0.78 | -0.38 | -0.78 |
| 2018 | -0.20 | -0.74 | -1.06 | -0.74 | -1.06 | -0.74 | -1.06 |
| 2019 | -0.18 | 0.22 | -0.04 | 0.22 | -0.04 | 0.22 | -0.04 |
| 2020 | -0.58 | -1.39 | -1.59 | -1.39 | -1.59 | -1.39 | -1.59 |
| 2021 | 0.63 | 1.33 | 1.09 | 1.33 | 1.09 | 1.33 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.07

- Top 1% of name-days: -226% of the gross P&L (12% of the absolute contributions); top 10 names: 110%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.06% against -0.19%).
- Against the market: long side 0.71% a year (Sharpe 0.48), short side -0.93% (Sharpe -0.33; positive = its names lagged the market); long share -319%. Raw: long 8.59%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -114% | 0.21% | 0.21 | 0.28 |
| mid | 324% | -0.61% | -0.43 | 0.36 |
| high | -110% | 0.21% | 0.18 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.153% | 81.2% | 2238 |
| CRM@2004-06-23 | CRM | -0.074% | 39.1% | 2517 |
| ETSY@2015-04-16 | ETSY | 0.073% | -38.7% | 1128 |
| ALGN@2004-01-02 | ALGN | 0.067% | -35.4% | 2373 |
| EPAM@2012-02-08 | EPAM | -0.063% | 33.4% | 2098 |
| NFLX@2004-01-02 | NFLX | -0.058% | 30.9% | 2512 |
| IDXX@2004-01-02 | IDXX | 0.058% | -30.8% | 2018 |
| RNG@2013-09-27 | RNG | -0.056% | 29.9% | 1446 |
| DXCM@2005-04-14 | DXCM | -0.056% | 29.7% | 2099 |
| ADBE@2004-01-02 | ADBE | 0.055% | -29.1% | 2221 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00176 | 281.1% | -0.4956% | 26.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00090 | 295.4% | -0.2670% | 14.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00270 | 78.6% | 0.2122% | -11.3% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00378 | -55.8% | -0.2106% | 11.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00118 | 171.6% | -0.2033% | 10.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00125 | 145.0% | 0.1819% | -9.7% |  |
| 2012-06-06 | TPX@2004-01-02 | TPX | 0.00353 | -48.7% | -0.1720% | 9.1% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00361 | 46.3% | 0.1671% | -8.9% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00318 | 50.6% | 0.1608% | -8.5% |  |
| 2019-11-05 | MYGN@2004-01-02 | MYGN | 0.00395 | -40.4% | -0.1597% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.06 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **87,495**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
