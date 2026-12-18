# r2_ea2_surp_in_surprise__edlate

EA2 DIAGNOSTIC (decision 2, not tradable): main score on records last edited more than two years after the release.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -105% / 22% / 39% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.54 |
| IC t-stat (Newey-West, 10 lags) | 4.73 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0073 / 3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 10.4% |
| cost-model cost a year | 5.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 1.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.62 |
| residual Sharpe after momentum and reversal | 0.38 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.54 |
| rank IC x 100 | 0.20 | 0.19 |
| IC t-stat | 4.73 | 4.20 |
| P&L t-stat, gross, unsmoothed | 1.35 | 2.01 |
| Sharpe, gross, best-net half-life | 0.40 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.09 |
| best-net half-life | 2 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.38** | 0.05 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.42 | 0.38 | 0.05 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.01 | -0.01 | -0.00 | -0.00 | 0.03 | -0.03 | 0.04 | 0.05 | -0.06 | -0.04 | -0.05 | -0.05 | 0.04 | 0.01 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.42 | -0.84% | 2.11% | 16.7% |
| 2 | -0.06 | 0.40 | -0.20% | 1.31% | 10.4% |
| 5 | -0.35 | 0.00 | -1.11% | 0.87% | 6.9% |
| 10 | -0.46 | -0.17 | -1.39% | 0.65% | 5.1% |
| 20 | -0.46 | -0.20 | -1.37% | 0.52% | 4.1% |
| 40 | -0.38 | -0.15 | -1.14% | 0.45% | 3.5% |
| 60 | -0.32 | -0.10 | -0.94% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.15 | 0.14 | 0.08 | 0.07 | 0.08 | 0.08 | 0.06 | 0.05 | 0.04 | 0.05 | 0.06 | 0.03 | 0.03 | 0.05 | 0.06 | 0.05 | 0.03 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | -0.20 | -0.63 | -0.20 | -0.63 | -0.84 | -1.15 |
| 2013 | 0.39 | 2.49 | 1.02 | 2.49 | 1.02 | 2.18 | 1.00 |
| 2014 | 0.22 | 1.65 | -0.02 | 1.65 | -0.02 | 1.62 | 0.33 |
| 2015 | 0.16 | 1.67 | 0.69 | 1.67 | 0.69 | 0.71 | -0.06 |
| 2016 | 0.10 | -0.81 | -1.64 | -0.81 | -1.64 | -1.91 | -2.57 |
| 2017 | 0.29 | 0.81 | 0.13 | 0.81 | 0.13 | 0.97 | 0.45 |
| 2018 | -0.05 | -0.79 | -1.42 | -0.79 | -1.42 | -1.09 | -1.53 |
| 2019 | 0.12 | -0.46 | -1.16 | -0.46 | -1.16 | 0.25 | -0.30 |
| 2020 | 0.37 | 1.51 | 1.00 | 1.51 | 1.00 | 1.54 | 1.19 |
| 2021 | 0.28 | 0.42 | -0.06 | 0.42 | -0.06 | 1.21 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: -105% of the gross P&L (22% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.14% against 1.51%).
- Against the market: long side 0.82% a year (Sharpe 0.24), short side 0.68% (Sharpe 0.21; positive = its names lagged the market); long share 54%. Raw: long 8.08%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.21% | -0.08 | 0.27 |
| mid | 61% | 0.92% | 0.38 | 0.28 |
| high | 53% | 0.80% | 0.34 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RHI@2004-01-02 | RHI | 0.278% | 18.5% | 1169 |
| PAMT@2012-03-22 | HEAR | 0.274% | 18.2% | 543 |
| BHI@2004-01-02 | BKR | 0.221% | 14.7% | 1460 |
| LCI@2004-01-02 | LCI | -0.217% | -14.4% | 1076 |
| SCHN@2004-01-02 | SCHN | 0.209% | 13.9% | 1424 |
| AVRO@2018-06-21 | AVRO | -0.183% | -12.1% | 106 |
| SGMS@2004-01-02 | SGMS | -0.178% | -11.8% | 1169 |
| WATT@2014-03-28 | WATT | 0.176% | 11.7% | 405 |
| HLF@2004-12-16 | HLF | 0.175% | 11.6% | 1585 |
| WSM@2004-01-02 | WSM | -0.172% | -11.4% | 1163 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.12028 | 17.6% | -2.1203% | -14.1% |  |
| 2021-07-15 | DPHC@2019-04-17 | RIDE | -0.15962 | 10.0% | -1.6001% | -10.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00770 | 199.7% | 1.5372% | 10.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00826 | 168.1% | 1.3886% | 9.2% |  |
| 2017-10-13 | LCI@2004-01-02 | LCI | -0.11216 | 11.2% | -1.2611% | -8.4% |  |
| 2020-10-08 | LCI@2004-01-02 | LCI | -0.12859 | 8.9% | -1.1470% | -7.6% |  |
| 2020-10-22 | UCBI@2004-01-02 | UCBI | 0.11972 | 8.6% | 1.0239% | 6.8% |  |
| 2021-02-05 | ANGI@2011-11-17 | ANGI | -0.05829 | 15.9% | -0.9272% | -6.2% |  |
| 2021-10-11 | SHLL@2019-04-22 | HYLN | 0.07779 | -11.8% | -0.9152% | -6.1% |  |
| 2020-04-15 | FIXX@2018-03-28 | FIXX | 0.03277 | -27.8% | -0.9098% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.28 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **21,772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
