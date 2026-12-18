# r2_ea2_surp_in_surprise__ed30

EA2 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): main score on records last edited within 30 days of the release.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.23** |
| Sharpe, gross, unsmoothed | -0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.24 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.20 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 247% / 15% / -22% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.41 |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / -0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.23 | -0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.23 | -0.15 |
| residual Sharpe after momentum and reversal | -0.24 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | -0.12 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 1.59 | 1.89 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.45 |
| Sharpe, gross, best-net half-life | -0.31 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.23 | **-0.24** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | -0.23 | -0.24 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | -0.10 | -0.02 | 0.02 | -0.07 | 0.15 | 0.10 | -0.12 | 0.12 | -0.04 | -0.04 | 0.05 | 0.04 | -0.01 | 0.10 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | -0.23 | -2.42% | 1.79% | 14.2% |
| 2 | -1.45 | -0.52 | -2.21% | 1.18% | 9.4% |
| 5 | -1.38 | -0.62 | -1.93% | 0.82% | 6.5% |
| 10 | -1.20 | -0.59 | -1.63% | 0.60% | 4.7% |
| 20 | -0.97 | -0.46 | -1.36% | 0.48% | 3.8% |
| 40 | -0.78 | -0.34 | -1.15% | 0.41% | 3.2% |
| 60 | -0.72 | -0.31 | -1.09% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.05 | 0.05 | 0.05 | 0.04 | 0.09 | 0.09 | 0.09 | 0.06 | 0.06 | 0.07 | 0.07 | 0.08 | 0.07 | 0.05 | 0.03 | 0.01 | 0.01 | 0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -2.04 | -2.82 | -2.04 | -2.82 | -0.79 | -1.10 |
| 2013 | 0.04 | 1.93 | 0.90 | 1.93 | 0.90 | -0.12 | -0.48 |
| 2014 | -0.01 | -1.11 | -2.14 | -1.11 | -2.14 | -0.25 | -0.67 |
| 2015 | 0.35 | 1.30 | 0.02 | 1.30 | 0.02 | 0.30 | -0.18 |
| 2016 | 0.32 | -0.21 | -1.58 | -0.21 | -1.58 | -1.61 | -2.10 |
| 2017 | 0.25 | 1.15 | -0.38 | 1.15 | -0.38 | 0.24 | -0.23 |
| 2018 | -0.01 | -1.11 | -2.47 | -1.11 | -2.47 | -1.42 | -1.93 |
| 2019 | -0.48 | -2.78 | -4.20 | -2.78 | -4.20 | -1.71 | -2.19 |
| 2020 | -0.02 | -1.88 | -2.95 | -1.88 | -2.95 | 0.10 | -0.28 |
| 2021 | 0.51 | 1.89 | 0.65 | 1.89 | 0.65 | 1.17 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.23

- Top 1% of name-days: 247% of the gross P&L (15% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.34% against -0.40%).
- Against the market: long side 0.96% a year (Sharpe 0.58), short side -1.37% (Sharpe -0.80; positive = its names lagged the market); long share -237%. Raw: long 8.44%, short -8.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | -0.29% | -0.25 | 0.34 |
| mid | 91% | -0.36% | -0.29 | 0.33 |
| high | -62% | 0.25% | 0.27 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | 0.126% | -31.7% | 252 |
| SIG@2004-11-16 | SIG | 0.081% | -20.4% | 1341 |
| FUL@2004-01-02 | FUL | 0.075% | -19.0% | 1133 |
| NITE@2004-01-02 | KCG | -0.074% | 18.6% | 32 |
| TIBX@2004-01-02 | TIBX | -0.070% | 17.5% | 281 |
| IGTE@2004-01-02 |  | 0.070% | -17.5% | 374 |
| AZZ@2004-01-02 | AZZ | -0.069% | 17.3% | 1308 |
| SHFL@2004-01-02 | SHFL | 0.069% | -17.3% | 179 |
| ACAD@2004-05-27 | ACAD | -0.063% | 15.9% | 1377 |
| NAV@2004-01-02 |  | -0.059% | 14.8% | 1451 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-16 | SHFL@2004-01-02 | SHFL | 0.02263 | 22.0% | 0.4974% | -12.5% |  |
| 2012-10-22 | CAE@2004-01-02 | CASC | -0.02622 | 18.0% | -0.4709% | 11.9% |  |
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | 0.02278 | 20.6% | 0.4694% | -11.8% |  |
| 2012-07-20 | CY@2004-01-02 | CY | -0.05814 | -6.7% | 0.3913% | -9.9% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00618 | -62.8% | -0.3885% | 9.8% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00925 | 40.2% | 0.3719% | -9.4% |  |
| 2013-01-22 | RIMM@2004-01-02 | RIMM | 0.02806 | 13.0% | 0.3649% | -9.2% |  |
| 2012-07-20 | CLB@2004-01-02 | CLB | -0.08809 | -4.0% | 0.3532% | -8.9% |  |
| 2013-01-14 | RIMM@2004-01-02 | RIMM | 0.03394 | 10.3% | 0.3479% | -8.8% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00527 | 64.4% | -0.3395% | 8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.11 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **21,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
