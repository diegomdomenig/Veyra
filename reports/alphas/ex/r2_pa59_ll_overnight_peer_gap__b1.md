# r2_pa59_ll_overnight_peer_gap__b1

PA59 (ON-t) with b = 1: (the peers' overnight residual - the stock's own) / sd.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 5.03 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 5.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.21 |
| Sharpe, net, traded one session later | -1.20 |
| Sharpe, net of the cost model ($100M) | -2.68 |
| annual return, net of 5 bps | -2.50% |
| daily turnover | 13.5% |
| cost-model cost a year | 5.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / 0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.44 |
| residual Sharpe after momentum and reversal | 0.62 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.50 |
| rank IC x 100 | 0.39 | 0.41 |
| IC t-stat | 5.03 | 4.46 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.40 |
| Sharpe, gross, best-net half-life | -0.25 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.14 | -0.83 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.62** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.64 | 0.62 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.12 | -0.17 | -0.02 | 0.03 | -0.08 | -0.63 | -0.13 | -0.33 | -0.19 | 0.29 | 0.32 | 0.27 | 0.28 | -0.26 | 0.51 | -1.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.21 | 0.64 | -15.81% | 16.55% | 131.3% |
| 2 | -5.70 | 0.23 | -9.35% | 9.49% | 75.3% |
| 5 | -3.97 | -0.11 | -6.64% | 6.20% | 49.2% |
| 10 | -2.85 | -0.22 | -4.96% | 4.33% | 34.4% |
| 20 | -1.97 | -0.26 | -3.72% | 2.98% | 23.7% |
| 40 | -1.38 | -0.27 | -2.89% | 2.07% | 16.4% |
| 60 | -1.14 | -0.25 | -2.50% | 1.71% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.07 | -0.06 | 0.02 | -0.13 | -0.08 | -0.15 | -0.07 | -0.06 | -0.02 | -0.09 | -0.04 | 0.01 | 0.03 | -0.22 | -0.10 | -0.11 | 0.01 | -0.02 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -1.42 | -17.42 | -1.42 | -17.42 | 1.29 | -0.08 |
| 2013 | 0.32 | -0.10 | -17.68 | -0.10 | -17.68 | -0.32 | -1.69 |
| 2014 | 0.59 | 0.43 | -13.81 | 0.43 | -13.81 | 0.13 | -0.96 |
| 2015 | 0.75 | 0.77 | -11.50 | 0.77 | -11.50 | -0.70 | -1.48 |
| 2016 | 0.60 | 2.05 | -9.64 | 2.05 | -9.64 | 1.18 | 0.11 |
| 2017 | 0.65 | 2.31 | -11.78 | 2.31 | -11.78 | 0.16 | -0.99 |
| 2018 | 0.12 | 0.40 | -13.40 | 0.40 | -13.40 | 1.76 | 0.47 |
| 2019 | 0.25 | 0.65 | -12.45 | 0.65 | -12.45 | 1.02 | -0.30 |
| 2020 | 0.76 | 0.95 | -4.91 | 0.95 | -4.91 | -1.84 | -2.35 |
| 2021 | -0.01 | 0.07 | -8.70 | 0.07 | -8.70 | -1.67 | -2.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.09% against 0.99%).
- Against the market: long side 0.47% a year (Sharpe 0.57), short side 0.52% (Sharpe 0.59; positive = its names lagged the market); long share 47%. Raw: long 8.35%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.32% | 0.35 | 0.35 |
| mid | 37% | 0.37% | 0.41 | 0.33 |
| high | 31% | 0.30% | 0.39 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.036% | -3.6% | 1950 |
| ACAD@2004-05-27 | ACAD | -0.031% | -3.1% | 2238 |
| PCG@2004-01-02 | PCG | -0.030% | -3.0% | 2517 |
| STNG@2010-03-31 | STNG | -0.029% | -2.9% | 1507 |
| ATRA@2014-10-16 | ATRA | 0.028% | 2.8% | 1572 |
| OMER@2009-10-08 | OMER | -0.027% | -2.8% | 1740 |
| WATT@2014-03-28 | WATT | 0.027% | 2.7% | 668 |
| STMP@2004-01-02 | STMP | 0.025% | 2.6% | 2408 |
| IMMU@2004-01-02 | IMMU | 0.025% | 2.5% | 900 |
| ONCE@2015-01-30 |  | 0.025% | 2.5% | 908 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00134 | 172.2% | 0.2301% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1930% | -2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00061 | 295.4% | -0.1813% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00105 | 170.8% | -0.1792% | -1.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00135 | 124.5% | 0.1684% | 1.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00122 | 108.0% | 0.1320% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00092 | 134.8% | -0.1241% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00119 | 103.9% | -0.1239% | -1.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00120 | 99.8% | 0.1199% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00064 | 168.1% | 0.1073% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.34 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **88,741**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
