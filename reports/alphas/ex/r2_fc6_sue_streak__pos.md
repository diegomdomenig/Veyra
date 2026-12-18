# r2_fc6_sue_streak__pos

The main score for positive surprises only; negative surprises at 0 (the short side lost in every first-batch expression).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.26 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -108% / 10% / 15% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.63 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | 0.0030 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.34 |
| residual Sharpe after momentum and reversal | 0.26 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.38 |
| rank IC x 100 | 0.53 | 0.64 |
| IC t-stat | 6.63 | 6.14 |
| P&L t-stat, gross, unsmoothed | 1.50 | 1.04 |
| Sharpe, gross, best-net half-life | 0.20 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.26** | 0.24 | 0.01 | 0.47 |
| unsmoothed (h0) | 0.46 | 0.26 | 0.24 | 0.01 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.18 | -0.03 | 0.05 | -0.03 | -0.04 | 0.56 | -0.02 | 0.24 | 0.20 | -0.22 | -0.24 | 0.05 | -0.12 | 0.33 | 0.48 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.46 | -0.39% | 0.88% | 7.0% |
| 2 | -0.31 | 0.21 | -0.49% | 0.58% | 4.6% |
| 5 | -0.30 | 0.14 | -0.49% | 0.46% | 3.6% |
| 10 | -0.24 | 0.15 | -0.39% | 0.38% | 3.0% |
| 20 | -0.21 | 0.15 | -0.34% | 0.34% | 2.7% |
| 40 | -0.17 | 0.17 | -0.29% | 0.32% | 2.5% |
| 60 | -0.13 | 0.20 | -0.22% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.45 | 0.42 | 0.41 | 0.37 | 0.39 | 0.39 | 0.39 | 0.37 | 0.36 | 0.36 | 0.35 | 0.36 | 0.33 | 0.33 | 0.32 | 0.33 | 0.32 | 0.32 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 1.16 | 0.24 | 1.16 | 0.24 | 0.31 | -0.09 |
| 2013 | 0.49 | -0.06 | -1.23 | -0.06 | -1.23 | -0.95 | -1.45 |
| 2014 | 0.44 | 0.42 | -0.77 | 0.42 | -0.77 | 1.39 | 0.90 |
| 2015 | 0.97 | 2.20 | 1.38 | 2.20 | 1.38 | 1.56 | 1.20 |
| 2016 | 0.56 | 0.17 | -0.69 | 0.17 | -0.69 | -0.88 | -1.21 |
| 2017 | 1.36 | 2.97 | 2.07 | 2.97 | 2.07 | 0.71 | 0.34 |
| 2018 | 0.19 | -0.17 | -1.18 | -0.17 | -1.18 | -0.20 | -0.58 |
| 2019 | -0.30 | -1.49 | -2.32 | -1.49 | -2.32 | -1.30 | -1.67 |
| 2020 | -0.17 | -1.01 | -1.39 | -1.01 | -1.39 | -0.54 | -0.78 |
| 2021 | 0.97 | 2.22 | 1.62 | 2.22 | 1.62 | 2.07 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: -108% of the gross P&L (10% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.75% against 0.74%).
- Against the market: long side 0.97% a year (Sharpe 0.77), short side -0.24% (Sharpe -0.27; positive = its names lagged the market); long share 133%. Raw: long 8.84%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.28% | 0.37 | 0.31 |
| mid | 25% | 0.19% | 0.23 | 0.33 |
| high | 37% | 0.27% | 0.32 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.042% | -5.7% | 882 |
| AA@2016-11-01 | AA | 0.036% | 4.9% | 890 |
| PTCT@2013-06-20 | PTCT | 0.031% | 4.2% | 1631 |
| PAYC@2014-04-15 | PAYC | 0.030% | 4.1% | 1585 |
| IDXX@2004-01-02 | IDXX | 0.030% | 4.0% | 2384 |
| OSTK@2004-01-02 | OSTK | 0.029% | 3.9% | 1839 |
| PBYI@2012-10-19 | PBYI | -0.027% | -3.7% | 1782 |
| W@2014-10-02 | W | -0.027% | -3.7% | 1413 |
| WTW@2004-01-02 | WW | 0.027% | 3.7% | 2189 |
| UBNT@2011-10-14 | UI | 0.027% | 3.6% | 2173 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00084 | 295.4% | -0.2469% | -3.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00100 | 199.7% | 0.1994% | 2.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00062 | 281.1% | 0.1750% | 2.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00157 | -81.2% | -0.1272% | -1.7% | yes |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00137 | 92.5% | 0.1270% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00066 | 193.5% | 0.1269% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00097 | 130.0% | 0.1262% | 1.7% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00510 | 23.8% | 0.1216% | 1.6% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00193 | 58.7% | 0.1132% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00104 | 98.0% | 0.1023% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.45 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **47,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
