# r2_sh1_svr_level_structural__small

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; traded in the less liquid half only (catalogue: stronger in half S).

Family SH, catalogue idea SH1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.76** |
| Sharpe, gross, unsmoothed | 1.50 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.79 / 1.50 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.79 / 1.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.06 |
| IC t-stat (Newey-West, 10 lags) | 2.70 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.20 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.48 |
| Sharpe, net, traded one session later | 1.48 |
| Sharpe, net of the cost model ($100M) | 1.06 |
| annual return, net of 5 bps | 3.26% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / 2.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.76 | 1.48 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 1.50 | 1.12 |
| residual Sharpe after momentum and reversal | 1.79 | 1.37 |
| Sharpe, gross, returns clipped at ±30% | 1.79 | 1.38 |
| rank IC x 100 | 0.40 | 0.20 |
| IC t-stat | 2.70 | 1.46 |
| P&L t-stat, gross, unsmoothed | 2.20 | 1.65 |
| Sharpe, gross, best-net half-life | 1.76 | 1.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.48 | 1.21 |
| best-net half-life | 20 | 40 |
| style R² | 0.25 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.76 | **1.79** | 0.16 | 0.04 | 0.14 |
| unsmoothed (h0) | 1.50 | 1.50 | 0.14 | 0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.14 | 0.05 | 0.18 | -0.11 | -0.17 | 0.31 | -0.10 | -0.06 | 0.20 | -0.24 | -0.02 | 0.10 | 0.03 | 0.08 | 0.25 | 1.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.09 | 1.50 | 2.42% | 0.66% | 5.3% |
| 2 | 1.23 | 1.56 | 2.73% | 0.48% | 3.8% |
| 5 | 1.33 | 1.63 | 2.93% | 0.43% | 3.4% |
| 10 | 1.42 | 1.71 | 3.13% | 0.39% | 3.1% |
| 20 | 1.48 | 1.76 | 3.26% | 0.37% | 2.9% |
| 40 | 1.46 | 1.73 | 3.24% | 0.34% | 2.7% |
| 60 | 1.37 | 1.63 | 3.05% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.40 | 0.40 | 0.38 | 0.39 | 0.40 | 0.37 | 0.34 | 0.32 | 0.35 | 0.34 | 0.34 | 0.31 | 0.32 | 0.34 | 0.32 | 0.35 | 0.37 | 0.37 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.14 | 1.30 | 1.00 | 1.21 | 0.79 | 1.30 | 1.00 |
| 2023 | 0.66 | 2.21 | 1.95 | 1.78 | 1.38 | 2.21 | 1.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.76

- Top 1% of name-days: 10% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.79 (return a year 3.75% against 3.88%).
- Against the market: long side 1.76% a year (Sharpe 1.08), short side 2.13% (Sharpe 1.06; positive = its names lagged the market); long share 45%. Raw: long 2.67%, short 1.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.50% | 1.55 | 0.65 |
| mid | 35% | 1.36% | 1.07 | 0.35 |
| high | 1% | 0.02% | 0.25 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.196% | -5.1% | 501 |
| CUTR@2004-03-31 | CUTR | 0.147% | 3.8% | 461 |
| FGEN@2014-11-14 | FGEN | -0.137% | -3.5% | 376 |
| PSAC@2020-09-02 | FFIE | 0.135% | 3.5% | 19 |
| PTAC@2020-01-13 | PRCH | 0.135% | 3.5% | 83 |
| ARQT@2020-01-31 | ARQT | 0.132% | 3.4% | 250 |
| KOD@2018-10-04 | KOD | 0.126% | 3.3% | 40 |
| SMTC@2004-01-02 | SMTC | -0.121% | -3.1% | 501 |
| NSTG@2013-06-26 | NSTG | -0.120% | -3.1% | 376 |
| RXDX@2021-03-12 |  | 0.119% | 3.1% | 186 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00137 | 268.1% | -0.3676% | -4.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00168 | 165.7% | 0.2788% | 3.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00076 | 259.7% | -0.1972% | -2.6% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00272 | 67.7% | 0.1840% | 2.4% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00194 | 92.9% | -0.1799% | -2.3% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00182 | 97.0% | 0.1769% | 2.3% |  |
| 2022-10-17 | NGM@2019-04-04 | NGM | 0.00219 | -70.5% | -0.1545% | -2.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00183 | -83.1% | -0.1520% | -2.0% | yes |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00178 | -80.4% | 0.1434% | 1.9% | yes |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00151 | 87.5% | -0.1319% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.50

- Top 1% of name-days: -5% of the gross P&L (10% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.75 (return a year 3.67% against 3.33%).
- Against the market: long side 1.91% a year (Sharpe 1.18), short side 1.40% (Sharpe 0.68; positive = its names lagged the market); long share 58%. Raw: long 2.85%, short 0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 2.53% | 1.54 | 0.66 |
| mid | 24% | 0.80% | 0.60 | 0.34 |
| high | -0% | -0.00% | -0.18 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.256% | -7.7% | 249 |
| PRVB@2018-07-24 | PRVB | -0.154% | -4.6% | 70 |
| PSAC@2020-09-02 | FFIE | 0.154% | 4.6% | 19 |
| ARQT@2020-01-31 | ARQT | 0.151% | 4.5% | 250 |
| CUTR@2004-03-31 | CUTR | 0.141% | 4.2% | 461 |
| FGEN@2014-11-14 | FGEN | -0.139% | -4.2% | 376 |
| EBIX@2004-01-02 | EBIX | 0.125% | 3.8% | 482 |
| PTAC@2020-01-13 | PRCH | 0.121% | 3.6% | 83 |
| MBI@2004-01-02 | MBI | -0.118% | -3.5% | 501 |
| OM@2020-09-15 | OM | 0.113% | 3.4% | 146 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00173 | 268.1% | -0.4642% | -7.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00130 | 259.7% | -0.3381% | -5.1% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00127 | 198.9% | -0.2535% | -3.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00131 | 165.7% | 0.2169% | 3.3% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00244 | 67.7% | 0.1652% | 2.5% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00181 | -83.1% | -0.1500% | -2.3% | yes |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00151 | 97.0% | 0.1464% | 2.2% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00174 | 81.8% | -0.1424% | -2.2% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00146 | 92.9% | -0.1357% | -2.0% |  |
| 2022-09-06 | OPHT@2013-09-25 | ISEE | 0.00203 | 66.3% | 0.1344% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.36 | -0.63 |

## Trials

Trials in this window, every evaluation counted: **3,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
