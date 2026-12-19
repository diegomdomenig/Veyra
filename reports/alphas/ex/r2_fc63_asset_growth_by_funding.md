# r2_fc63_asset_growth_by_funding

ret - ext over AX[4] (AX = assets - op lease liability): ret = net income - dividends - buyback (TTM), ext = SD4(lt_debt + debt_current) + equity issued + option proceeds - buyback (TTM); public by the 10-Q; growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names (FC63 a).

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 882% / 12% / -187% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 4.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.09 | -0.14 |
| residual Sharpe after momentum and reversal | -0.01 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.03 |
| rank IC x 100 | 0.31 | 0.37 |
| IC t-stat | 3.96 | 3.56 |
| P&L t-stat, gross, unsmoothed | -0.25 | -0.40 |
| Sharpe, gross, best-net half-life | -0.16 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.33 |
| best-net half-life | 60 | 0 |
| style R² | 0.36 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.09 | **-0.01** | -0.02 | -0.05 | 0.01 |
| unsmoothed (h0) | -0.09 | -0.01 | -0.02 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | -0.37 | 0.07 | 0.04 | -0.25 | -0.15 | 0.14 | -0.16 | 0.17 | 0.13 | 0.09 | 0.49 | 0.06 | -0.20 | 0.36 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.09 | -0.92% | 0.47% | 3.7% |
| 2 | -0.45 | -0.17 | -1.03% | 0.40% | 3.1% |
| 5 | -0.48 | -0.20 | -1.08% | 0.37% | 2.9% |
| 10 | -0.50 | -0.23 | -1.12% | 0.35% | 2.8% |
| 20 | -0.50 | -0.25 | -1.12% | 0.32% | 2.6% |
| 40 | -0.46 | -0.21 | -1.01% | 0.30% | 2.4% |
| 60 | -0.40 | -0.16 | -0.89% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.29 | 0.28 | 0.28 | 0.28 | 0.27 | 0.27 | 0.27 | 0.26 | 0.25 | 0.26 | 0.26 | 0.25 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | -0.71 | -1.20 | -0.71 | -1.20 | -0.96 | -1.32 |
| 2013 | -0.01 | -0.86 | -1.27 | -0.86 | -1.27 | -0.72 | -1.03 |
| 2014 | 0.37 | -0.24 | -0.55 | -0.24 | -0.55 | -0.44 | -0.67 |
| 2015 | 0.47 | 1.25 | 0.92 | 1.25 | 0.92 | 1.01 | 0.75 |
| 2016 | 0.39 | 0.61 | 0.28 | 0.61 | 0.28 | 0.29 | 0.03 |
| 2017 | 0.44 | -0.58 | -0.96 | -0.58 | -0.96 | -1.27 | -1.58 |
| 2018 | 0.25 | 0.17 | -0.16 | 0.17 | -0.16 | -0.26 | -0.51 |
| 2019 | -0.34 | -2.80 | -3.18 | -2.80 | -3.18 | -2.37 | -2.65 |
| 2020 | 0.02 | -1.06 | -1.31 | -1.06 | -1.31 | -0.89 | -1.09 |
| 2021 | 1.19 | 2.00 | 1.77 | 2.00 | 1.77 | 2.43 | 2.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.09

- Top 1% of name-days: 882% of the gross P&L (12% of the absolute contributions); top 10 names: -187%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.11% against -0.20%).
- Against the market: long side 0.25% a year (Sharpe 0.12), short side -0.47% (Sharpe -0.18; positive = its names lagged the market); long share -110%. Raw: long 8.13%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -318% | 0.64% | 0.55 | 0.29 |
| mid | 244% | -0.49% | -0.35 | 0.36 |
| high | 173% | -0.35% | -0.34 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.102% | 50.3% | 2238 |
| TTD@2016-09-21 | TTD | 0.088% | -43.4% | 1039 |
| ADPT@2014-06-25 | ADPT | -0.087% | 42.9% | 420 |
| AMD@2004-01-02 | AMD | 0.075% | -37.4% | 1199 |
| ALGN@2004-01-02 | ALGN | 0.074% | -36.9% | 2373 |
| REGI@2012-01-19 | REGI | 0.070% | -34.8% | 1318 |
| EPAM@2012-02-08 | EPAM | 0.069% | -34.2% | 2098 |
| FLGT@2016-09-29 | FLGT | 0.064% | -31.9% | 442 |
| SEDG@2015-03-26 | SEDG | 0.063% | -31.3% | 1421 |
| VEEV@2013-10-16 | VEEV | 0.061% | -30.4% | 1775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00191 | 281.1% | -0.5357% | 26.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00131 | 295.4% | -0.3877% | 19.2% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00410 | 66.2% | 0.2712% | -13.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00151 | 171.6% | -0.2598% | 12.9% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00355 | -68.0% | -0.2414% | 12.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00250 | 91.1% | 0.2276% | -11.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00387 | -57.4% | -0.2224% | 11.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.00425 | 46.8% | 0.1989% | -9.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00198 | 97.6% | -0.1937% | 9.6% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00344 | -55.8% | -0.1918% | 9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.33 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **87,271**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
