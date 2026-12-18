# r2_ea2_surp_in_surprise__ewm

EA2 with the usual surprise as the exponentially weighted mean of the previous 12 surprises (half-life 4 releases, at least 4); linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20447% / 15% / -3608% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.48 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.29 |
| Sharpe, net, traded one session later | -1.04 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.00 | 0.06 |
| residual Sharpe after momentum and reversal | 0.01 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.04 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 2.48 | 2.43 |
| P&L t-stat, gross, unsmoothed | -0.01 | 0.18 |
| Sharpe, gross, best-net half-life | -0.61 | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 | -0.74 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.00 | **0.01** | 0.03 | -0.02 | 0.01 |
| unsmoothed (h0) | -0.00 | 0.01 | 0.03 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | -0.07 | -0.06 | 0.01 | -0.05 | 0.13 | 0.08 | -0.19 | 0.10 | 0.00 | -0.00 | 0.05 | 0.07 | -0.04 | 0.11 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.00 | -1.97% | 1.73% | 13.7% |
| 2 | -1.48 | -0.45 | -2.02% | 1.17% | 9.3% |
| 5 | -1.55 | -0.70 | -1.93% | 0.82% | 6.5% |
| 10 | -1.50 | -0.81 | -1.82% | 0.60% | 4.8% |
| 20 | -1.33 | -0.77 | -1.69% | 0.48% | 3.8% |
| 40 | -1.15 | -0.66 | -1.55% | 0.41% | 3.3% |
| 60 | -1.06 | -0.61 | -1.48% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.07 | 0.07 | 0.05 | 0.04 | 0.06 | 0.08 | 0.07 | 0.07 | 0.05 | 0.06 | 0.04 | 0.03 | -0.01 | -0.00 | -0.02 | -0.05 | -0.05 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.06 | -1.57 | -1.06 | -1.57 | -1.51 | -1.77 |
| 2013 | 0.31 | 2.69 | 1.01 | 2.69 | 1.01 | 0.30 | -0.29 |
| 2014 | 0.12 | -0.35 | -2.30 | -0.35 | -2.30 | -0.74 | -1.36 |
| 2015 | 0.39 | 1.95 | 0.35 | 1.95 | 0.35 | 0.28 | -0.28 |
| 2016 | 0.38 | 0.36 | -1.14 | 0.36 | -1.14 | -2.10 | -2.67 |
| 2017 | 0.27 | 1.28 | -0.41 | 1.28 | -0.41 | -0.11 | -0.69 |
| 2018 | 0.02 | -1.07 | -2.59 | -1.07 | -2.59 | -2.01 | -2.52 |
| 2019 | -0.47 | -2.64 | -4.23 | -2.64 | -4.23 | -1.86 | -2.39 |
| 2020 | -0.05 | -1.86 | -2.96 | -1.86 | -2.96 | -0.26 | -0.66 |
| 2021 | 0.43 | 2.39 | 1.06 | 2.39 | 1.06 | 1.32 | 0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.00

- Top 1% of name-days: 20447% of the gross P&L (15% of the absolute contributions); top 10 names: -3608%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.16% against -0.00%).
- Against the market: long side 0.92% a year (Sharpe 0.63), short side -0.93% (Sharpe -0.59; positive = its names lagged the market); long share -8312%. Raw: long 8.60%, short -8.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7438% | -0.28% | -0.29 | 0.31 |
| mid | 4224% | -0.16% | -0.17 | 0.32 |
| high | -11562% | 0.44% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.180% | -4756.9% | 1420 |
| NAV@2004-01-02 |  | -0.156% | 4138.5% | 1550 |
| AVII@2004-01-02 | SRPT | 0.082% | -2181.9% | 1513 |
| ADM@2004-01-02 | ADM | -0.070% | 1856.9% | 1529 |
| APOL@2004-01-02 |  | -0.056% | 1470.4% | 748 |
| MODI@2004-01-02 | MOD | 0.055% | -1463.6% | 1169 |
| WOR@2004-01-02 | WOR | 0.054% | -1441.3% | 1470 |
| PEGA@2004-01-02 | PEGA | -0.054% | 1421.3% | 1490 |
| WDAY@2012-10-12 | WDAY | 0.051% | -1343.4% | 1391 |
| MIK@2014-06-27 |  | 0.049% | -1307.6% | 882 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09818 | 17.6% | -1.7308% | 4590.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00459 | 199.7% | 0.9161% | -2429.8% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03703 | -15.2% | 0.5621% | -1490.8% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13877 | -4.0% | -0.5591% | 1482.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00342 | 134.8% | 0.4608% | -1222.0% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04049 | 11.0% | -0.4451% | 1180.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05412 | 7.6% | -0.4122% | 1093.4% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08156 | -5.0% | 0.4112% | -1090.6% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05591 | 7.3% | -0.4097% | 1086.7% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08827 | 4.6% | -0.4039% | 1071.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.16 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **21,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
