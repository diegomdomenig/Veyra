# r2_ea2_surp_in_surprise__xear

EA2 main score less its cross-sectional fit on the 15:30 announcement reaction (both decayed over 42 sessions): the part of the surprise-in-surprise the first reaction did not price.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.09 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.15 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 648% / 15% / -112% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.43 |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / -0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | -0.07 |
| residual Sharpe after momentum and reversal | -0.09 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | -0.11 |
| rank IC x 100 | 0.07 | 0.08 |
| IC t-stat | 1.45 | 1.42 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.21 |
| Sharpe, gross, best-net half-life | -0.38 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 | -0.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.10 | **-0.09** | -0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.10 | -0.09 | -0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.08 | -0.14 | -0.04 | 0.03 | -0.02 | -0.11 | 0.10 | -0.23 | 0.04 | 0.08 | 0.07 | 0.11 | 0.11 | -0.09 | 0.09 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | -0.10 | -2.19% | 1.79% | 14.2% |
| 2 | -1.36 | -0.35 | -1.91% | 1.18% | 9.4% |
| 5 | -1.31 | -0.50 | -1.71% | 0.82% | 6.5% |
| 10 | -1.22 | -0.58 | -1.57% | 0.60% | 4.7% |
| 20 | -1.06 | -0.53 | -1.40% | 0.47% | 3.7% |
| 40 | -0.89 | -0.43 | -1.23% | 0.40% | 3.1% |
| 60 | -0.81 | -0.38 | -1.15% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.02 | 0.01 | 0.00 | 0.00 | 0.02 | 0.03 | 0.02 | -0.00 | -0.00 | -0.01 | -0.01 | -0.02 | -0.05 | -0.04 | -0.02 | -0.03 | -0.05 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -1.64 | -2.16 | -1.64 | -2.16 | -0.97 | -1.19 |
| 2013 | 0.15 | 2.09 | 0.29 | 2.09 | 0.29 | 0.31 | -0.30 |
| 2014 | 0.08 | -0.74 | -2.70 | -0.74 | -2.70 | -0.41 | -1.05 |
| 2015 | 0.17 | 1.02 | -0.67 | 1.02 | -0.67 | -0.40 | -1.02 |
| 2016 | 0.29 | -0.25 | -1.84 | -0.25 | -1.84 | -2.10 | -2.68 |
| 2017 | 0.19 | 0.93 | -0.81 | 0.93 | -0.81 | -0.37 | -0.98 |
| 2018 | -0.02 | -0.08 | -1.65 | -0.08 | -1.65 | -1.67 | -2.15 |
| 2019 | -0.38 | -1.85 | -3.54 | -1.85 | -3.54 | -0.74 | -1.21 |
| 2020 | 0.05 | -1.08 | -2.19 | -1.08 | -2.19 | 0.49 | 0.07 |
| 2021 | 0.34 | 2.03 | 0.73 | 2.03 | 0.73 | 1.12 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.10

- Top 1% of name-days: 648% of the gross P&L (15% of the absolute contributions); top 10 names: -112%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.22% against -0.16%).
- Against the market: long side 0.70% a year (Sharpe 0.48), short side -0.87% (Sharpe -0.56; positive = its names lagged the market); long share -415%. Raw: long 8.40%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 118% | -0.19% | -0.21 | 0.30 |
| mid | 75% | -0.12% | -0.12 | 0.32 |
| high | -93% | 0.15% | 0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.177% | -110.5% | 1387 |
| NAV@2004-01-02 |  | -0.110% | 68.6% | 1550 |
| MW@2004-01-02 | TLRD | -0.068% | 42.4% | 1194 |
| ZUMZ@2005-05-06 | ZUMZ | 0.064% | -39.8% | 1489 |
| SIG@2004-11-16 | SIG | 0.062% | -39.0% | 1526 |
| RIMM@2004-01-02 | BB | 0.059% | -37.0% | 1182 |
| APOL@2004-01-02 |  | -0.059% | 36.5% | 748 |
| WOR@2004-01-02 | WOR | 0.054% | -33.5% | 1469 |
| AMBA@2012-10-10 | AMBA | -0.052% | 32.2% | 1365 |
| CASY@2004-01-02 | CASY | 0.051% | -31.9% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.06944 | 17.6% | -1.2240% | 76.5% |  |
| 2012-06-12 | DBRN@2004-01-02 | ASNA | -0.08203 | 6.6% | -0.5436% | 34.0% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02981 | -15.2% | 0.4525% | -28.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00333 | 134.8% | 0.4488% | -28.0% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05417 | 7.3% | -0.3970% | 24.8% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05202 | 7.6% | -0.3963% | 24.8% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03531 | 11.0% | -0.3881% | 24.3% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.05779 | -6.4% | -0.3690% | 23.1% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00864 | 40.2% | 0.3472% | -21.7% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.06998 | 4.8% | 0.3392% | -21.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.15 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **22,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
