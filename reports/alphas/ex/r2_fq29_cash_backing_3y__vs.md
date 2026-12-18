# r2_fq29_cash_backing_3y__vs

The main score sized by inverse volatility.

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 18% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.55 |
| residual Sharpe after momentum and reversal | 0.67 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.47 |
| rank IC x 100 | 0.03 | -0.08 |
| IC t-stat | 0.39 | -0.79 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.73 |
| Sharpe, gross, best-net half-life | 0.69 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.26 |
| best-net half-life | 0 | 0 |
| style R² | 0.36 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.69 | **0.67** | 0.12 | -0.03 | 0.13 |
| unsmoothed (h0) | 0.69 | 0.67 | 0.12 | -0.03 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.07 | 0.32 | -0.04 | -0.02 | 0.17 | 0.29 | 0.07 | 0.13 | -0.06 | -0.28 | -0.33 | -0.46 | -0.27 | 0.24 | 0.36 | 0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.69 | 0.43% | 0.38% | 3.0% |
| 2 | 0.26 | 0.65 | 0.40% | 0.35% | 2.8% |
| 5 | 0.26 | 0.64 | 0.39% | 0.34% | 2.7% |
| 10 | 0.25 | 0.63 | 0.39% | 0.33% | 2.6% |
| 20 | 0.25 | 0.63 | 0.38% | 0.32% | 2.6% |
| 40 | 0.22 | 0.60 | 0.34% | 0.32% | 2.5% |
| 60 | 0.20 | 0.58 | 0.30% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.01 | 0.00 | 0.00 | 0.00 | 0.00 | -0.01 | -0.00 | -0.00 | -0.01 | -0.01 | -0.00 | -0.00 | -0.00 | 0.00 | 0.00 | 0.00 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.14 | 0.52 | 1.14 | 0.52 | 1.14 | 0.52 |
| 2013 | -0.07 | 0.75 | 0.12 | 0.75 | 0.12 | 0.75 | 0.12 |
| 2014 | 0.42 | 2.25 | 1.75 | 2.25 | 1.75 | 2.25 | 1.75 |
| 2015 | 0.18 | 1.56 | 1.12 | 1.56 | 1.12 | 1.56 | 1.12 |
| 2016 | -0.21 | -0.57 | -0.94 | -0.57 | -0.94 | -0.57 | -0.94 |
| 2017 | 0.07 | 0.68 | 0.20 | 0.68 | 0.20 | 0.68 | 0.20 |
| 2018 | 0.36 | 1.83 | 1.44 | 1.83 | 1.44 | 1.83 | 1.44 |
| 2019 | -0.27 | -0.81 | -1.21 | -0.81 | -1.21 | -0.81 | -1.21 |
| 2020 | -0.25 | 0.46 | 0.17 | 0.46 | 0.17 | 0.46 | 0.17 |
| 2021 | -0.04 | 0.71 | 0.26 | 0.71 | 0.26 | 0.71 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.69

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.97% against 1.06%).
- Against the market: long side 0.56% a year (Sharpe 0.37), short side 0.52% (Sharpe 0.42; positive = its names lagged the market); long share 52%. Raw: long 8.41%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.08% | 0.09 | 0.31 |
| mid | 43% | 0.45% | 0.58 | 0.32 |
| high | 50% | 0.53% | 0.81 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.049% | 4.6% | 2429 |
| CD@2004-01-02 | CAR | 0.048% | 4.5% | 2517 |
| PANW@2012-07-20 | PANW | 0.045% | 4.3% | 2120 |
| FPL@2004-01-02 | NEE | 0.044% | 4.2% | 2517 |
| MRTN@2004-01-02 | MRTN | 0.041% | 3.9% | 2429 |
| MED@2004-01-02 | MED | 0.037% | 3.5% | 2426 |
| LOPE@2008-11-20 | LOPE | -0.036% | -3.4% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.036% | 3.4% | 2517 |
| MASI@2007-08-08 | MASI | -0.035% | -3.3% | 2517 |
| TTD@2016-09-21 | TTD | -0.034% | -3.2% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00069 | 281.1% | 0.1938% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1364% | -1.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00069 | 172.2% | -0.1181% | -1.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00117 | 98.0% | 0.1144% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00075 | 146.0% | -0.1101% | -1.0% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00122 | 78.7% | 0.0957% | 0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00057 | 168.1% | 0.0954% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0923% | 0.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00084 | 108.3% | 0.0913% | 0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00031 | 295.4% | 0.0907% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.12 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **37,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
