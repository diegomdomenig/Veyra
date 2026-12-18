# r2_ow67_13d_first_fast__neg

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; events with a negative day-K reaction to 15:30.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 54% / 149% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.38 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.72 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 11.8% |
| cost-model cost a year | 15.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.52% / 1.27% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.18 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.12 | 0.15 |
| residual Sharpe after momentum and reversal | 0.05 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.17 |
| rank IC x 100 | 0.71 | 0.15 |
| IC t-stat | 1.78 | 0.55 |
| P&L t-stat, gross, unsmoothed | 0.38 | 0.48 |
| Sharpe, gross, best-net half-life | 0.07 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.04 |
| best-net half-life | 5 | 2 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.05** | 0.02 | 0.15 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.05 | 0.02 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.02 | -0.04 | 0.06 | -0.00 | -0.04 | -0.07 | 0.01 | 0.01 | 0.01 | 0.03 | 0.01 | -0.01 | -0.04 | 0.02 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.12 | -1.43% | 2.15% | 17.1% |
| 2 | -0.21 | 0.04 | -1.69% | 1.86% | 14.8% |
| 5 | -0.13 | 0.07 | -1.10% | 1.48% | 11.8% |
| 10 | -0.32 | -0.15 | -2.51% | 1.08% | 8.6% |
| 20 | -0.71 | -0.55 | -4.34% | 0.73% | 5.8% |
| 40 | -0.58 | -0.42 | -3.07% | 0.57% | 4.5% |
| 60 | -0.56 | -0.41 | -2.88% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.75 | 0.55 | 0.70 | 0.29 | 0.24 | 0.16 | 0.56 | 0.89 | 1.15 | 0.82 | 0.44 | 0.14 | 0.27 | 0.05 | 0.05 | 0.33 | 0.74 | 0.62 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.86 | -0.96 | -1.39 | -0.96 | -1.39 | -1.29 | -1.61 |
| 2013 | 0.64 | 1.42 | 1.06 | 1.42 | 1.06 | 1.54 | 1.26 |
| 2014 | -0.29 | -1.12 | -1.73 | -1.12 | -1.73 | 0.83 | 0.58 |
| 2015 | 1.28 | 1.93 | 1.49 | 1.93 | 1.49 | 1.89 | 1.56 |
| 2016 | 2.09 | 0.27 | -0.04 | 0.27 | -0.04 | 1.45 | 1.28 |
| 2017 | -1.27 | 0.67 | 0.25 | 0.67 | 0.25 | 0.32 | 0.12 |
| 2018 | 0.30 | 0.94 | 0.55 | 0.94 | 0.55 | -0.21 | -0.48 |
| 2019 | 2.03 | -0.84 | -1.13 | -0.84 | -1.13 | -0.77 | -1.00 |
| 2020 | 1.24 | -0.38 | -0.55 | -0.38 | -0.55 | -0.99 | -1.11 |
| 2021 | 2.23 | -0.28 | -0.60 | -0.28 | -0.60 | -0.77 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: 122% of the gross P&L (54% of the absolute contributions); top 10 names: 149%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.67% against 0.81%).
- Against the market: long side 0.15% a year (Sharpe 0.02), short side 0.66% (Sharpe 0.21; positive = its names lagged the market); long share 18%. Raw: long 2.47%, short -1.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.00 | 0.13 |
| mid | -95% | -0.77% | -0.17 | 0.12 |
| high | 194% | 1.58% | 0.32 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.134% | -139.3% | 939 |
| NCLH@2013-01-18 | NCLH | 0.805% | 98.9% | 776 |
| LXU@2004-01-02 | LXU | 0.656% | 80.6% | 602 |
| CWEI@2004-01-02 |  | 0.600% | 73.6% | 473 |
| CUTR@2004-03-31 | CUTR | 0.595% | 73.1% | 394 |
| ABMD@2004-01-02 | ABMD | -0.520% | -63.8% | 938 |
| PLUG@2004-01-02 | PLUG | 0.515% | 63.3% | 174 |
| KNL@2004-12-14 |  | 0.506% | 62.2% | 898 |
| BNFT@2013-09-18 | BNFT | -0.420% | -51.6% | 543 |
| CDXS@2010-04-22 | CDXS | -0.386% | -47.5% | 278 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.30442 | 37.4% | 11.3975% | 140.1% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.30725 | -27.5% | -8.4468% | -103.8% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | -91.7% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | -70.0% |  |
| 2020-03-17 | WPXw@2011-12-12 | WPX | 0.32131 | -14.7% | -4.7113% | -57.9% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | 53.8% |  |
| 2020-06-16 | BNFT@2013-09-18 | BNFT | 0.28425 | 15.2% | 4.3172% | 53.1% |  |
| 2021-02-23 | CDXS@2010-04-22 | CDXS | 0.36702 | -11.6% | -4.2585% | -52.4% |  |
| 2015-12-18 | LXU@2004-01-02 | LXU | 0.25561 | 15.5% | 3.9515% | 48.6% |  |
| 2020-06-05 | NCLH@2013-01-18 | NCLH | 0.24567 | 14.5% | 3.5615% | 43.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.52 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **53,832**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
