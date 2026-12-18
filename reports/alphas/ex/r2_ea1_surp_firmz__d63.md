# r2_ea1_surp_firmz__d63

EA1: consensus EPS surprise over the close before the release, scaled by the std of the firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; linear decay over 63 sessions.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.33 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -197% / 14% / -74% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 3.79 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.05 |
| residual Sharpe after momentum and reversal | 0.33 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.44 |
| rank IC x 100 | 0.27 | 0.38 |
| IC t-stat | 3.79 | 4.09 |
| P&L t-stat, gross, unsmoothed | -0.39 | -0.15 |
| Sharpe, gross, best-net half-life | 0.38 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.33** | 0.14 | -0.04 | 0.17 |
| unsmoothed (h0) | -0.14 | -0.19 | 0.08 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | -0.16 | 0.04 | -0.00 | -0.09 | 0.33 | 0.08 | 0.09 | 0.17 | -0.18 | -0.15 | 0.03 | -0.06 | 0.09 | 0.21 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | -0.14 | -1.36% | 0.92% | 7.3% |
| 2 | -0.86 | -0.18 | -1.15% | 0.67% | 5.3% |
| 5 | -0.71 | -0.13 | -0.97% | 0.55% | 4.4% |
| 10 | -0.55 | -0.04 | -0.77% | 0.47% | 3.8% |
| 20 | -0.32 | 0.12 | -0.47% | 0.41% | 3.3% |
| 40 | -0.10 | 0.30 | -0.15% | 0.36% | 2.9% |
| 60 | 0.01 | 0.38 | 0.02% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.28 | 0.28 | 0.29 | 0.30 | 0.30 | 0.30 | 0.29 | 0.30 | 0.32 | 0.33 | 0.31 | 0.30 | 0.31 | 0.30 | 0.32 | 0.32 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -1.56 | -1.80 | -1.02 | -1.44 | -1.56 | -1.80 |
| 2013 | 0.41 | 0.87 | 0.31 | 1.87 | 0.67 | 0.87 | 0.31 |
| 2014 | 0.17 | 1.05 | 0.55 | -0.04 | -1.22 | 1.05 | 0.55 |
| 2015 | 0.75 | 1.72 | 1.34 | 2.55 | 1.60 | 1.72 | 1.34 |
| 2016 | 0.08 | -1.46 | -1.83 | -1.81 | -2.84 | -1.46 | -1.83 |
| 2017 | 0.51 | 1.18 | 0.78 | 1.06 | -0.01 | 1.18 | 0.78 |
| 2018 | 0.32 | 1.03 | 0.60 | 0.15 | -0.97 | 1.03 | 0.60 |
| 2019 | -0.46 | -1.51 | -1.95 | -2.92 | -3.92 | -1.51 | -1.95 |
| 2020 | -0.22 | -0.06 | -0.42 | -3.14 | -3.89 | -0.06 | -0.42 |
| 2021 | 1.11 | 3.00 | 2.71 | 3.35 | 2.52 | 3.00 | 2.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: -197% of the gross P&L (14% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.57% against 0.59%).
- Against the market: long side 0.53% a year (Sharpe 0.57), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 92%. Raw: long 8.20%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.40% | 0.41 | 0.32 |
| mid | 63% | 0.38% | 0.39 | 0.32 |
| high | -31% | -0.18% | -0.19 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.134% | -22.5% | 2409 |
| PEGA@2004-01-02 | PEGA | -0.113% | -19.1% | 2409 |
| NAV@2004-01-02 |  | -0.073% | -12.4% | 2302 |
| STMP@2004-01-02 |  | 0.061% | 10.2% | 2332 |
| MODI@2004-01-02 | MOD | 0.058% | 9.7% | 1966 |
| SGMS@2004-01-02 | SGMS | -0.053% | -9.0% | 2366 |
| APOL@2004-01-02 |  | -0.052% | -8.8% | 1176 |
| TSLA@2010-06-29 | TSLA | -0.050% | -8.3% | 2374 |
| BF.B@2004-01-02 | BF.B | -0.043% | -7.2% | 2409 |
| OCZ@2010-04-23 | OCZ | -0.039% | -6.6% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.06521 | 17.6% | -1.1494% | -19.4% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04458 | -15.2% | 0.6767% | 11.4% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13424 | -4.0% | -0.5409% | -9.1% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04902 | 11.0% | -0.5389% | -9.1% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.07959 | 6.3% | 0.5002% | 8.4% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.09030 | -5.0% | 0.4553% | 7.7% |  |
| 2012-06-21 | PEGA@2004-01-02 | PEGA | 0.07481 | -5.9% | -0.4443% | -7.5% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.09230 | 4.6% | -0.4223% | -7.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00210 | 199.7% | 0.4189% | 7.1% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05255 | 7.6% | -0.4003% | -6.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 658% of the gross P&L (12% of the absolute contributions); top 10 names: 155%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.19% against -0.20%).
- Against the market: long side 0.38% a year (Sharpe 0.41), short side -0.59% (Sharpe -0.53; positive = its names lagged the market); long share -176%. Raw: long 8.05%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | -0.25% | -0.30 | 0.32 |
| mid | -5% | 0.01% | 0.01 | 0.32 |
| high | -21% | 0.04% | 0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.139% | 71.0% | 2199 |
| ADM@2004-01-02 | ADM | -0.095% | 48.6% | 2250 |
| PEGA@2004-01-02 | PEGA | -0.065% | 33.4% | 2114 |
| WOR@2004-01-02 | WOR | 0.059% | -30.1% | 2157 |
| MODI@2004-01-02 | MOD | 0.054% | -27.8% | 1593 |
| APOL@2004-01-02 |  | -0.049% | 25.1% | 1023 |
| SGMS@2004-01-02 | SGMS | -0.036% | 18.5% | 1969 |
| SCHN@2004-01-02 | SCHN | 0.035% | -18.0% | 2194 |
| BF.B@2004-01-02 | BF.B | -0.034% | 17.6% | 1054 |
| BCEI@2011-12-15 |  | -0.032% | 16.6% | 1325 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09548 | 17.6% | -1.6830% | 86.3% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13424 | -4.0% | -0.5409% | 27.7% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03422 | -15.2% | 0.5194% | -26.6% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03779 | 11.0% | -0.4155% | 21.3% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05561 | 7.3% | -0.4075% | 20.9% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05333 | 7.6% | -0.4062% | 20.8% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08056 | -5.0% | 0.4062% | -20.8% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.06388 | 6.3% | 0.4014% | -20.6% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08683 | 4.6% | -0.3972% | 20.4% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.09548 | 3.8% | 0.3666% | -18.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.27 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **13,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
