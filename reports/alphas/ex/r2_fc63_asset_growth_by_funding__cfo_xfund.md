# r2_fc63_asset_growth_by_funding__cfo_xfund

__cfo neutralised also to the fundamental styles (book-to-price, earnings yield, leverage, revenue growth).

Family FU-C, catalogue idea FC63; neutralisation: industry+style:beta,vol,size,btop,eyield,leverage,growth; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 13% / -18% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.89 |
| IC t-stat (Newey-West, 10 lags) | 5.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 5.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style:beta,vol,size,btop,eyield,leverage,growth** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style:beta,vol,size,btop,eyield,leverage,growth** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.27 |
| residual Sharpe after momentum and reversal | 0.47 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.37 |
| rank IC x 100 | 0.35 | 0.51 |
| IC t-stat | 5.85 | 5.65 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.77 |
| Sharpe, gross, best-net half-life | 0.44 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style:beta,vol,size,btop,eyield,leverage,growth): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.47** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.47 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.18 | -0.25 | 0.05 | 0.01 | -0.21 | -0.06 | 0.01 | -0.10 | 0.16 | -0.04 | 0.05 | 0.17 | 0.13 | -0.02 | 0.13 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.44 | 0.08% | 0.58% | 4.6% |
| 2 | -0.09 | 0.25 | -0.18% | 0.44% | 3.5% |
| 5 | -0.18 | 0.14 | -0.37% | 0.41% | 3.2% |
| 10 | -0.25 | 0.06 | -0.51% | 0.38% | 3.0% |
| 20 | -0.30 | 0.00 | -0.60% | 0.35% | 2.8% |
| 40 | -0.29 | -0.00 | -0.58% | 0.33% | 2.6% |
| 60 | -0.26 | 0.03 | -0.51% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.30 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.28 | 0.28 | 0.29 | 0.29 | 0.28 | 0.29 | 0.28 | 0.27 | 0.27 | 0.26 | 0.26 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.56 | -0.02 | 0.56 | -0.02 | 0.56 | -0.02 |
| 2013 | 0.07 | -0.59 | -1.11 | -0.59 | -1.11 | -0.59 | -1.11 |
| 2014 | 0.20 | 0.02 | -0.35 | 0.02 | -0.35 | 0.02 | -0.35 |
| 2015 | 0.39 | 0.47 | 0.05 | 0.47 | 0.05 | 0.47 | 0.05 |
| 2016 | 0.24 | 0.96 | 0.50 | 0.96 | 0.50 | 0.96 | 0.50 |
| 2017 | 0.59 | 0.45 | -0.04 | 0.45 | -0.04 | 0.45 | -0.04 |
| 2018 | 0.75 | 1.65 | 1.23 | 1.65 | 1.23 | 1.65 | 1.23 |
| 2019 | -0.14 | -2.30 | -2.69 | -2.30 | -2.69 | -2.30 | -2.69 |
| 2020 | 0.18 | 0.30 | -0.03 | 0.30 | -0.03 | 0.30 | -0.03 |
| 2021 | 1.01 | 2.31 | 2.00 | 2.31 | 2.00 | 2.31 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -88% of the gross P&L (13% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.18% against 0.91%).
- Against the market: long side 1.01% a year (Sharpe 0.45), short side -0.10% (Sharpe -0.04; positive = its names lagged the market); long share 111%. Raw: long 8.88%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.76% | 0.68 | 0.29 |
| mid | -25% | -0.23% | -0.16 | 0.36 |
| high | 42% | 0.38% | 0.34 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.092% | -10.1% | 1287 |
| EXAS@2004-01-02 | EXAS | -0.081% | -8.9% | 2116 |
| ALGN@2004-01-02 | ALGN | 0.074% | 8.1% | 2170 |
| Z@2011-07-20 | Z | -0.068% | -7.4% | 1736 |
| AEGR@2010-10-22 | AEGR | -0.066% | -7.2% | 678 |
| EXXI@2007-08-01 | EXXI | 0.063% | 6.9% | 579 |
| WLL@2004-01-02 | WLL | -0.062% | -6.8% | 1083 |
| SEDG@2015-03-26 | SEDG | 0.061% | 6.7% | 1421 |
| AMD@2004-01-02 | AMD | 0.060% | 6.6% | 1199 |
| CVNA@2017-04-28 | CVNA | -0.059% | -6.4% | 855 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00268 | 295.4% | -0.7925% | -8.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00216 | 281.1% | -0.6080% | -6.7% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.01138 | 32.4% | 0.3684% | 4.0% |  |
| 2019-10-25 | PCG@2004-01-02 | PCG | 0.01119 | -30.6% | -0.3420% | -3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00226 | 145.0% | -0.3274% | -3.6% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.00615 | 50.6% | -0.3108% | -3.4% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | 0.00622 | 47.2% | 0.2935% | 3.2% |  |
| 2019-10-10 | PCG@2004-01-02 | PCG | 0.00992 | -29.1% | -0.2883% | -3.2% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | 0.00525 | 52.4% | 0.2750% | 3.0% |  |
| 2019-10-28 | PCG@2004-01-02 | PCG | 0.01116 | -24.0% | -0.2679% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.25 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **89,133**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
