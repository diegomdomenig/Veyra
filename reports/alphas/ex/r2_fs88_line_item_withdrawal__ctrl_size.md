# r2_fs88_line_item_withdrawal__ctrl_size

Control: minus log market cap at 15:30 (small long).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 12% / 190% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.43 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0031 / -2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / -0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.06 |
| residual Sharpe after momentum and reversal | 0.21 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | -0.02 |
| rank IC x 100 | -0.31 | -0.93 |
| IC t-stat | -2.43 | -3.49 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.20 |
| Sharpe, gross, best-net half-life | 0.17 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.05 |
| best-net half-life | 5 | 0 |
| style R² | 0.83 | 0.95 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.21** | -0.10 | 0.06 | 0.07 |
| unsmoothed (h0) | 0.21 | 0.21 | -0.10 | 0.06 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.02 | 0.01 | -0.50 | 0.82 | -0.34 | -0.24 | -0.10 | -0.18 | -0.11 | 0.12 | 0.14 | 0.11 | -0.02 | -0.15 | 0.83 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.21 | -0.80% | 0.95% | 7.5% |
| 2 | -0.12 | 0.20 | -0.22% | 0.34% | 2.7% |
| 5 | -0.11 | 0.17 | -0.20% | 0.27% | 2.2% |
| 10 | -0.13 | 0.14 | -0.25% | 0.25% | 2.0% |
| 20 | -0.15 | 0.12 | -0.28% | 0.24% | 1.9% |
| 40 | -0.18 | 0.08 | -0.33% | 0.24% | 1.9% |
| 60 | -0.18 | 0.08 | -0.34% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.36 | -0.35 | -0.34 | -0.35 | -0.36 | -0.35 | -0.36 | -0.36 | -0.36 | -0.37 | -0.36 | -0.36 | -0.36 | -0.39 | -0.37 | -0.38 | -0.38 | -0.38 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.38 | -0.21 | -0.77 | -0.21 | -0.77 | -0.31 | -0.56 |
| 2013 | -0.29 | -0.27 | -0.90 | -0.27 | -0.90 | -0.20 | -0.48 |
| 2014 | -0.68 | -0.90 | -1.51 | -0.90 | -1.51 | -0.81 | -1.07 |
| 2015 | -0.50 | -0.70 | -1.42 | -0.70 | -1.42 | -0.75 | -1.07 |
| 2016 | 0.55 | 2.14 | 1.48 | 2.14 | 1.48 | 1.97 | 1.68 |
| 2017 | -0.89 | -1.04 | -1.83 | -1.04 | -1.83 | -1.16 | -1.51 |
| 2018 | 0.27 | 2.45 | 1.64 | 2.45 | 1.64 | 2.15 | 1.79 |
| 2019 | -0.43 | -0.81 | -1.52 | -0.81 | -1.52 | -0.73 | -1.04 |
| 2020 | -0.48 | -0.21 | -0.70 | -0.21 | -0.70 | -0.15 | -0.39 |
| 2021 | -0.30 | 1.88 | 1.20 | 1.88 | 1.20 | 1.78 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: 126% of the gross P&L (12% of the absolute contributions); top 10 names: 190%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.46% against 0.40%).
- Against the market: long side 0.62% a year (Sharpe 0.60), short side -0.21% (Sharpe -0.17; positive = its names lagged the market); long share 153%. Raw: long 8.50%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 913% | 3.67% | 0.81 | 0.29 |
| mid | -600% | -2.41% | -1.01 | 0.27 |
| high | -212% | -0.85% | -0.35 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAPL@2004-01-02 | AAPL | 0.101% | 25.0% | 2517 |
| MSFT@2004-01-02 | MSFT | 0.100% | 24.9% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.095% | 23.5% | 2517 |
| FB@2012-05-18 | FB | 0.084% | 21.0% | 2162 |
| V@2008-03-19 | V | 0.072% | 17.8% | 2517 |
| JPM@2004-01-02 | JPM | 0.067% | 16.6% | 2517 |
| UNH@2004-01-02 | UNH | 0.064% | 16.0% | 2517 |
| BAC@2004-01-02 | BAC | 0.064% | 15.8% | 2517 |
| HD@2004-01-02 | HD | 0.060% | 14.9% | 2517 |
| MA@2006-05-25 | MA | 0.057% | 14.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00275 | 146.0% | -0.4010% | -10.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00742 | 46.8% | 0.3470% | 8.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00366 | 61.6% | -0.2257% | -5.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00132 | 168.1% | -0.2219% | -5.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00133 | 134.8% | -0.1799% | -4.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00278 | 52.5% | -0.1462% | -3.6% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00249 | 57.0% | 0.1419% | 3.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00151 | 92.5% | -0.1395% | -3.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00111 | 124.5% | 0.1379% | 3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00066 | 199.7% | 0.1321% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.69 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **51,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
