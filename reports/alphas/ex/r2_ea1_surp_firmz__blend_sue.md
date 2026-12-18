# r2_ea1_surp_firmz__blend_sue

EA1 main score blended with the SEC seasonal surprise eps_sue (equal-weight mean of their cross-sectional ranks, both decayed over 42 sessions).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.06 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -295% / 15% / 18% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 5.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 4.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.08 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.20 | 0.06 |
| residual Sharpe after momentum and reversal | 0.06 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.09 |
| rank IC x 100 | 0.41 | 0.47 |
| IC t-stat | 5.39 | 5.18 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.18 |
| Sharpe, gross, best-net half-life | 0.20 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.06** | 0.22 | -0.03 | 0.26 |
| unsmoothed (h0) | 0.20 | 0.06 | 0.22 | -0.03 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.21 | -0.07 | 0.03 | 0.00 | -0.05 | 0.51 | 0.03 | 0.14 | 0.22 | -0.21 | -0.23 | 0.02 | -0.10 | 0.24 | 0.38 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.20 | -1.74% | 1.89% | 15.0% |
| 2 | -0.79 | 0.00 | -1.45% | 1.22% | 9.7% |
| 5 | -0.69 | -0.08 | -1.20% | 0.83% | 6.6% |
| 10 | -0.55 | -0.08 | -0.97% | 0.59% | 4.7% |
| 20 | -0.40 | -0.02 | -0.73% | 0.46% | 3.6% |
| 40 | -0.22 | 0.11 | -0.41% | 0.38% | 3.0% |
| 60 | -0.11 | 0.20 | -0.22% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.37 | 0.35 | 0.34 | 0.30 | 0.30 | 0.33 | 0.32 | 0.34 | 0.34 | 0.32 | 0.31 | 0.29 | 0.27 | 0.28 | 0.28 | 0.24 | 0.25 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.53 | -1.06 | -0.53 | -1.06 | -0.35 | -0.57 |
| 2013 | 0.37 | 1.10 | -0.66 | 1.10 | -0.66 | -0.09 | -0.64 |
| 2014 | 0.38 | 0.79 | -1.03 | 0.79 | -1.03 | 1.44 | 0.91 |
| 2015 | 1.13 | 2.46 | 1.28 | 2.46 | 1.28 | 1.38 | 1.05 |
| 2016 | 0.24 | -0.84 | -2.28 | -0.84 | -2.28 | -1.17 | -1.49 |
| 2017 | 0.73 | 1.55 | 0.19 | 1.55 | 0.19 | 0.61 | 0.28 |
| 2018 | 0.30 | -0.09 | -1.55 | -0.09 | -1.55 | 0.12 | -0.26 |
| 2019 | 0.09 | -0.89 | -2.20 | -0.89 | -2.20 | -1.64 | -2.01 |
| 2020 | -0.01 | -1.79 | -2.48 | -1.79 | -2.48 | -0.51 | -0.74 |
| 2021 | 0.83 | 2.20 | 1.13 | 2.20 | 1.13 | 2.57 | 2.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: -295% of the gross P&L (15% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.34% against 0.39%).
- Against the market: long side 0.83% a year (Sharpe 0.50), short side -0.45% (Sharpe -0.28; positive = its names lagged the market); long share 218%. Raw: long 8.49%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.01% | 0.01 | 0.31 |
| mid | -50% | -0.20% | -0.17 | 0.31 |
| high | 147% | 0.57% | 0.52 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.098% | 25.2% | 1353 |
| SIG@2004-11-16 | SIG | 0.085% | 21.8% | 1526 |
| BF.B@2004-01-02 | BF.B | -0.076% | -19.7% | 728 |
| ABM@2004-01-02 | ABM | 0.073% | 18.7% | 1433 |
| AVAV@2007-01-23 | AVAV | -0.054% | -13.9% | 1484 |
| RECN@2004-01-02 | RGP | -0.054% | -13.9% | 1384 |
| AZZ@2004-01-02 | AZZ | -0.051% | -13.1% | 1429 |
| MIK@2014-06-27 |  | 0.050% | 12.9% | 840 |
| PSMT@2004-01-02 | PSMT | -0.049% | -12.6% | 1509 |
| PTCT@2013-06-20 | PTCT | 0.048% | 12.4% | 1174 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00551 | 199.7% | 1.1009% | 28.4% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.06066 | -9.4% | -0.5687% | -14.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.07047 | 7.6% | -0.5368% | -13.8% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05973 | 7.3% | -0.4376% | -11.3% |  |
| 2012-06-25 | ABM@2004-01-02 | ABM | -0.08630 | -4.9% | 0.4216% | 10.9% |  |
| 2012-06-14 | BF.B@2004-01-02 | BF.B | -0.14087 | 2.9% | -0.4110% | -10.6% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.06593 | -5.5% | 0.3648% | 9.4% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.10167 | -3.5% | -0.3557% | -9.2% |  |
| 2012-06-29 | BKS@2004-01-02 | BKS | -0.04431 | 7.9% | -0.3515% | -9.1% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02233 | -15.2% | 0.3390% | 8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.35 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **13,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
