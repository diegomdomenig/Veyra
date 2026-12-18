# r2_nw1_nonews_reversal__d5

Minus the sum of z over t-5 .. t-1 where all five sessions were NONEWS and no non-LIST article is known by 15:30 of t.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 15% / 3% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.95 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 12.1% |
| cost-model cost a year | 4.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 1.06% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.79 |
| residual Sharpe after momentum and reversal | 0.47 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.82 |
| rank IC x 100 | 0.07 | 0.14 |
| IC t-stat | 0.65 | 1.04 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.11 |
| Sharpe, gross, best-net half-life | 0.82 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.47** | 0.06 | 0.83 | 0.82 |
| unsmoothed (h0) | 0.94 | 0.47 | 0.06 | 0.83 | 0.82 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.31 | 0.03 | -0.09 | 0.04 | 0.23 | -0.34 | -0.48 | -0.12 | -0.26 | 0.19 | 0.28 | 0.20 | 0.21 | -0.06 | 0.46 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | 0.94 | -6.67% | 9.63% | 76.5% |
| 2 | -0.72 | 0.90 | -2.22% | 4.75% | 37.7% |
| 5 | -0.23 | 0.91 | -0.67% | 3.05% | 24.2% |
| 10 | 0.07 | 0.94 | 0.20% | 2.14% | 17.0% |
| 20 | 0.19 | 0.82 | 0.52% | 1.53% | 12.1% |
| 40 | 0.14 | 0.61 | 0.41% | 1.14% | 9.0% |
| 60 | 0.07 | 0.47 | 0.22% | 0.99% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.04 | 0.04 | -0.09 | -0.06 | -0.03 | -0.02 | 0.04 | 0.06 | 0.11 | 0.07 | 0.07 | 0.07 | -0.01 | -0.01 | 0.01 | -0.06 | -0.09 | -0.04 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 3.07 | -1.97 | 3.07 | -1.97 | 2.19 | 1.30 |
| 2013 | 0.37 | 3.24 | -2.70 | 3.24 | -2.70 | 0.47 | -0.55 |
| 2014 | -0.07 | -0.05 | -3.67 | -0.05 | -3.67 | 0.00 | -0.62 |
| 2015 | -0.07 | 0.55 | -2.94 | 0.55 | -2.94 | -0.63 | -1.19 |
| 2016 | -0.29 | -0.89 | -4.44 | -0.89 | -4.44 | 1.17 | 0.42 |
| 2017 | 0.24 | 0.57 | -3.63 | 0.57 | -3.63 | 1.75 | 0.93 |
| 2018 | 0.06 | 0.27 | -4.11 | 0.27 | -4.11 | 0.06 | -0.72 |
| 2019 | -0.45 | -0.76 | -4.60 | -0.76 | -4.60 | 1.84 | 1.05 |
| 2020 | 0.25 | 2.35 | 0.90 | 2.35 | 0.90 | 0.76 | 0.38 |
| 2021 | 0.23 | 1.16 | -1.25 | 1.16 | -1.25 | 1.67 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 59% of the gross P&L (15% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.29% against 3.21%).
- Against the market: long side 1.86% a year (Sharpe 0.96), short side 1.35% (Sharpe 0.58; positive = its names lagged the market); long share 58%. Raw: long 9.75%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.35% | 0.21 | 0.43 |
| mid | 52% | 1.66% | 0.91 | 0.36 |
| high | 38% | 1.21% | 1.17 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ECPG@2004-01-02 | ECPG | 0.056% | 1.7% | 1980 |
| IPHI@2010-11-11 |  | 0.052% | 1.6% | 928 |
| PRFT@2004-01-02 | PRFT | 0.052% | 1.6% | 377 |
| ARVN@2018-09-27 | ARVN | -0.047% | -1.5% | 288 |
| CWEI@2004-01-02 |  | -0.046% | -1.4% | 994 |
| COT@2004-01-02 | PRMW | 0.045% | 1.4% | 1730 |
| ESPR@2013-06-26 | ESPR | -0.038% | -1.2% | 872 |
| AVA@2004-01-02 | AVA | 0.038% | 1.2% | 1626 |
| CNST@2018-07-19 |  | 0.037% | 1.2% | 250 |
| ICPT@2012-10-11 | ICPT | -0.037% | -1.1% | 761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.01374 | -40.8% | -0.5604% | -1.7% |  |
| 2020-03-19 | ATKR@2016-06-10 | ATKR | 0.01525 | 27.5% | 0.4196% | 1.3% |  |
| 2020-03-18 | MTRX@2004-01-02 | MTRX | -0.01016 | -38.7% | 0.3933% | 1.2% |  |
| 2020-03-19 | PRFT@2004-01-02 | PRFT | 0.01031 | 37.9% | 0.3911% | 1.2% |  |
| 2020-03-19 | COT@2004-01-02 | PRMW | 0.01514 | 24.9% | 0.3769% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00395 | 95.1% | -0.3759% | -1.2% |  |
| 2020-03-20 | CCRN@2004-01-02 | CCRN | -0.01663 | -18.7% | 0.3107% | 1.0% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | -0.00780 | -38.7% | 0.3022% | 0.9% |  |
| 2020-03-24 | NVRO@2014-11-06 | NVRO | 0.01283 | 21.0% | 0.2692% | 0.8% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00509 | 52.8% | -0.2685% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.09 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **16,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
