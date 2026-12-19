# r2_fc63_asset_growth_by_funding__g10

The main among firms with dA > 0.10 (gate plateau); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1353% / 12% / -268% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 4.04 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 4.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / -0.43% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | -0.12 |
| residual Sharpe after momentum and reversal | 0.01 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.00 |
| rank IC x 100 | 0.30 | 0.33 |
| IC t-stat | 4.04 | 3.55 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.36 |
| Sharpe, gross, best-net half-life | -0.05 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.31 |
| best-net half-life | 0 | 0 |
| style R² | 0.28 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **0.01** | -0.02 | -0.05 | 0.01 |
| unsmoothed (h0) | -0.05 | 0.01 | -0.02 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.19 | -0.33 | 0.06 | 0.05 | -0.24 | -0.07 | 0.05 | -0.11 | 0.19 | 0.07 | 0.06 | 0.43 | 0.05 | -0.10 | 0.28 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | -0.05 | -0.90% | 0.51% | 4.1% |
| 2 | -0.38 | -0.13 | -1.02% | 0.43% | 3.4% |
| 5 | -0.39 | -0.14 | -1.03% | 0.40% | 3.2% |
| 10 | -0.39 | -0.15 | -1.03% | 0.38% | 3.0% |
| 20 | -0.40 | -0.17 | -1.04% | 0.35% | 2.8% |
| 40 | -0.37 | -0.15 | -0.94% | 0.33% | 2.6% |
| 60 | -0.34 | -0.12 | -0.85% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.29 | 0.28 | 0.27 | 0.28 | 0.26 | 0.26 | 0.28 | 0.27 | 0.27 | 0.27 | 0.28 | 0.28 | 0.29 | 0.29 | 0.28 | 0.27 | 0.25 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -0.03 | -0.46 | -0.03 | -0.46 | -0.03 | -0.46 |
| 2013 | 0.01 | -0.73 | -1.08 | -0.73 | -1.08 | -0.73 | -1.08 |
| 2014 | 0.41 | -0.36 | -0.61 | -0.36 | -0.61 | -0.36 | -0.61 |
| 2015 | 0.38 | 1.12 | 0.82 | 1.12 | 0.82 | 1.12 | 0.82 |
| 2016 | 0.35 | 0.41 | 0.12 | 0.41 | 0.12 | 0.41 | 0.12 |
| 2017 | 0.30 | -0.32 | -0.65 | -0.32 | -0.65 | -0.32 | -0.65 |
| 2018 | 0.32 | 0.45 | 0.16 | 0.45 | 0.16 | 0.45 | 0.16 |
| 2019 | -0.23 | -2.65 | -2.98 | -2.65 | -2.98 | -2.65 | -2.98 |
| 2020 | -0.03 | -1.14 | -1.37 | -1.14 | -1.37 | -1.14 | -1.37 |
| 2021 | 1.13 | 2.03 | 1.80 | 2.03 | 1.80 | 2.03 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: 1353% of the gross P&L (12% of the absolute contributions); top 10 names: -268%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.24% against -0.14%).
- Against the market: long side 0.26% a year (Sharpe 0.09), short side -0.43% (Sharpe -0.12; positive = its names lagged the market); long share -152%. Raw: long 8.14%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -379% | 0.54% | 0.37 | 0.29 |
| mid | 468% | -0.66% | -0.39 | 0.37 |
| high | 10% | -0.01% | -0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADPT@2014-06-25 | ADPT | -0.130% | 91.6% | 420 |
| TTD@2016-09-21 | TTD | 0.123% | -86.5% | 1039 |
| ALGN@2004-01-02 | ALGN | 0.111% | -78.3% | 2310 |
| TSLA@2010-06-29 | TSLA | -0.105% | 73.9% | 1974 |
| AMD@2004-01-02 | AMD | 0.097% | -68.4% | 1100 |
| REGI@2012-01-19 | REGI | 0.097% | -68.3% | 1026 |
| EPAM@2012-02-08 | EPAM | 0.094% | -66.1% | 2098 |
| FLGT@2016-09-29 | FLGT | 0.093% | -65.3% | 442 |
| VEEV@2013-10-16 | VEEV | 0.086% | -60.4% | 1775 |
| ICPT@2012-10-11 | ICPT | -0.085% | 59.8% | 1158 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00285 | 281.1% | -0.8004% | 56.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00193 | 295.4% | -0.5714% | 40.3% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00551 | 66.2% | 0.3645% | -25.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00207 | 171.6% | -0.3545% | 25.0% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00519 | -68.0% | -0.3528% | 24.9% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00595 | -57.4% | -0.3413% | 24.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00211 | 146.0% | 0.3074% | -21.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00327 | 91.1% | 0.2974% | -21.0% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | 0.00615 | 46.8% | 0.2878% | -20.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00247 | 114.4% | -0.2821% | 19.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.33 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **87,915**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
