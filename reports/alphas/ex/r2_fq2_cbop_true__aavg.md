# r2_fq2_cbop_true__aavg

As the main score over average assets (this and a year earlier; variant d).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 2.19 |
| IC t-stat (Newey-West, 10 lags) | 6.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 6.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.16 |
| residual Sharpe after momentum and reversal | 0.71 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.30 |
| rank IC x 100 | 0.63 | 0.89 |
| IC t-stat | 6.41 | 5.25 |
| P&L t-stat, gross, unsmoothed | 1.99 | 0.46 |
| Sharpe, gross, best-net half-life | 0.70 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.32 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.71** | 0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.70 | 0.71 | 0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | -0.34 | 0.09 | 0.04 | -0.21 | 0.01 | 0.04 | -0.02 | 0.17 | 0.07 | -0.03 | 0.45 | 0.00 | -0.08 | 0.32 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.70 | 0.77% | 0.36% | 2.8% |
| 2 | 0.33 | 0.61 | 0.64% | 0.31% | 2.5% |
| 5 | 0.27 | 0.55 | 0.54% | 0.29% | 2.3% |
| 10 | 0.23 | 0.50 | 0.44% | 0.28% | 2.3% |
| 20 | 0.22 | 0.50 | 0.42% | 0.28% | 2.2% |
| 40 | 0.30 | 0.57 | 0.56% | 0.27% | 2.2% |
| 60 | 0.36 | 0.64 | 0.67% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.61 | 0.59 | 0.58 | 0.56 | 0.56 | 0.56 | 0.56 | 0.55 | 0.54 | 0.54 | 0.53 | 0.53 | 0.52 | 0.52 | 0.53 | 0.53 | 0.52 | 0.52 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -0.32 | -0.68 | -0.32 | -0.68 | -0.32 | -0.68 |
| 2013 | -0.02 | -0.80 | -1.20 | -0.80 | -1.20 | -0.80 | -1.20 |
| 2014 | 0.93 | 0.51 | 0.16 | 0.51 | 0.16 | 0.51 | 0.16 |
| 2015 | 0.64 | 1.67 | 1.31 | 1.67 | 1.31 | 1.67 | 1.31 |
| 2016 | 0.51 | 1.43 | 1.06 | 1.43 | 1.06 | 1.43 | 1.06 |
| 2017 | 0.79 | 0.00 | -0.37 | 0.00 | -0.37 | 0.00 | -0.37 |
| 2018 | 1.09 | 2.26 | 1.92 | 2.26 | 1.92 | 2.26 | 1.92 |
| 2019 | 0.00 | -0.83 | -1.20 | -0.83 | -1.20 | -0.83 | -1.20 |
| 2020 | 0.17 | -0.43 | -0.69 | -0.43 | -0.69 | -0.43 | -0.69 |
| 2021 | 1.78 | 2.67 | 2.45 | 2.67 | 2.45 | 2.67 | 2.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: -71% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.65% against 1.37%).
- Against the market: long side 0.96% a year (Sharpe 0.58), short side 0.39% (Sharpe 0.19; positive = its names lagged the market); long share 71%. Raw: long 8.83%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.68% | 0.63 | 0.33 |
| mid | 33% | 0.45% | 0.42 | 0.34 |
| high | 18% | 0.24% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.072% | -5.2% | 2285 |
| ALNY@2004-05-28 | ALNY | -0.067% | -4.9% | 2517 |
| MED@2004-01-02 | MED | 0.065% | 4.7% | 2465 |
| STMP@2004-01-02 |  | 0.058% | 4.2% | 2424 |
| SGMS@2004-01-02 | SGMS | 0.056% | 4.1% | 2358 |
| MANH@2004-01-02 | MANH | 0.050% | 3.7% | 2480 |
| UBNT@2011-10-14 | UI | 0.050% | 3.6% | 2300 |
| CVNA@2017-04-28 | CVNA | -0.048% | -3.5% | 903 |
| TASR@2004-01-02 | AXON | 0.048% | 3.5% | 2266 |
| AXSM@2015-11-19 | AXSM | 0.046% | 3.4% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00228 | 146.0% | 0.3330% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00178 | 168.1% | -0.2990% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00228 | 130.4% | 0.2977% | 2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00094 | 295.4% | -0.2775% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00138 | 199.7% | 0.2749% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00125 | 171.6% | -0.2149% | -1.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00206 | 99.8% | 0.2059% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00112 | 170.8% | -0.1913% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1892% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00156 | 114.4% | -0.1786% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.52 | 0.66 |

## Trials

Trials in this window, every evaluation counted: **53,062**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
