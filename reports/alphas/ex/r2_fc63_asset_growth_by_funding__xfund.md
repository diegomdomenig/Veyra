# r2_fc63_asset_growth_by_funding__xfund

The main neutralised also to the fundamental styles (book-to-price, earnings yield, leverage, revenue growth): funding net of value and profitability.

Family FU-C, catalogue idea FC63; neutralisation: industry+style:beta,vol,size,btop,eyield,leverage,growth; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.19 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.08 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 277% / 13% / -10% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.45 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.76 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | -1.35% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,btop,eyield,leverage,growth** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style:beta,vol,size,btop,eyield,leverage,growth** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.26 | -0.14 |
| residual Sharpe after momentum and reversal | -0.19 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.03 |
| rank IC x 100 | 0.16 | 0.37 |
| IC t-stat | 2.45 | 3.56 |
| P&L t-stat, gross, unsmoothed | -0.76 | -0.40 |
| Sharpe, gross, best-net half-life | -0.26 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.33 |
| best-net half-life | 0 | 0 |
| style R² | 0.25 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,btop,eyield,leverage,growth): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.26 | **-0.19** | -0.03 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.26 | -0.19 | -0.03 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.18 | -0.37 | 0.07 | 0.02 | -0.23 | -0.13 | 0.04 | -0.15 | 0.19 | 0.07 | 0.16 | 0.33 | 0.25 | -0.11 | 0.25 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.26 | -1.35% | 0.56% | 4.4% |
| 2 | -0.68 | -0.36 | -1.42% | 0.43% | 3.4% |
| 5 | -0.71 | -0.40 | -1.48% | 0.40% | 3.2% |
| 10 | -0.73 | -0.43 | -1.51% | 0.37% | 2.9% |
| 20 | -0.74 | -0.45 | -1.51% | 0.34% | 2.7% |
| 40 | -0.70 | -0.41 | -1.41% | 0.32% | 2.5% |
| 60 | -0.65 | -0.37 | -1.31% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.58 | -0.03 | 0.58 | -0.03 | 0.58 | -0.03 |
| 2013 | -0.02 | -1.48 | -1.95 | -1.48 | -1.95 | -1.48 | -1.95 |
| 2014 | 0.13 | -0.72 | -1.08 | -0.72 | -1.08 | -0.72 | -1.08 |
| 2015 | 0.13 | 0.63 | 0.24 | 0.63 | 0.24 | 0.63 | 0.24 |
| 2016 | 0.14 | 0.42 | 0.01 | 0.42 | 0.01 | 0.42 | 0.01 |
| 2017 | 0.33 | -0.04 | -0.49 | -0.04 | -0.49 | -0.04 | -0.49 |
| 2018 | -0.05 | -0.61 | -1.01 | -0.61 | -1.01 | -0.61 | -1.01 |
| 2019 | -0.25 | -2.30 | -2.68 | -2.30 | -2.68 | -2.30 | -2.68 |
| 2020 | -0.06 | -1.17 | -1.50 | -1.17 | -1.50 | -1.17 | -1.50 |
| 2021 | 0.89 | 1.69 | 1.40 | 1.69 | 1.40 | 1.69 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.26

- Top 1% of name-days: 277% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.17% against -0.54%).
- Against the market: long side 0.24% a year (Sharpe 0.12), short side -0.81% (Sharpe -0.31; positive = its names lagged the market); long share -42%. Raw: long 8.12%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | 0.18% | 0.17 | 0.29 |
| mid | 113% | -0.61% | -0.44 | 0.36 |
| high | 21% | -0.11% | -0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.104% | -19.3% | 1199 |
| TTD@2016-09-21 | TTD | 0.101% | -18.6% | 1039 |
| ACAD@2004-05-27 | ACAD | -0.084% | 15.5% | 1287 |
| ADPT@2014-06-25 | ADPT | -0.078% | 14.4% | 420 |
| PAYC@2014-04-15 | PAYC | 0.074% | -13.7% | 1520 |
| Z@2011-07-20 | Z | -0.068% | 12.6% | 1736 |
| ALGN@2004-01-02 | ALGN | 0.062% | -11.4% | 2373 |
| SEDG@2015-03-26 | SEDG | 0.061% | -11.2% | 1421 |
| EXAS@2004-01-02 | EXAS | -0.061% | 11.2% | 2116 |
| TSLA@2010-06-29 | TSLA | -0.059% | 10.8% | 2238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00221 | 295.4% | -0.6516% | 12.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00200 | 281.1% | -0.5633% | 10.4% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.00955 | 32.4% | 0.3092% | -5.7% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.00943 | -30.6% | -0.2880% | 5.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00198 | 145.0% | -0.2873% | 5.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00385 | 66.2% | 0.2546% | -4.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00194 | 130.0% | 0.2524% | -4.7% |  |
| 2019-10-10 | PCG@2004-01-02 | PCG | 0.00850 | -29.1% | -0.2468% | 4.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00242 | 101.1% | -0.2447% | 4.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00208 | 114.4% | -0.2384% | 4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.16 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **88,293**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
