# r2_ea2_surp_in_surprise__sz_ez

EA2 reversed: EA1's scaled surprise plus the firm's usual surprise (sz + ez, clipped at +-6): the habit adds to the news instead of being priced; linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.67 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -114% / 14% / -22% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.78 |
| IC t-stat (Newey-West, 10 lags) | 5.00 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0041 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.15 |
| residual Sharpe after momentum and reversal | 0.57 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.59 |
| rank IC x 100 | 0.33 | 0.41 |
| IC t-stat | 5.00 | 4.83 |
| P&L t-stat, gross, unsmoothed | 0.52 | 0.44 |
| Sharpe, gross, best-net half-life | 0.63 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.57** | 0.14 | -0.02 | 0.17 |
| unsmoothed (h0) | 0.18 | 0.10 | 0.12 | -0.02 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.16 | -0.13 | 0.07 | -0.01 | -0.07 | 0.35 | 0.05 | 0.21 | 0.14 | -0.23 | -0.19 | 0.00 | -0.11 | 0.15 | 0.22 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.18 | -1.92% | 1.99% | 15.8% |
| 2 | -0.92 | 0.06 | -1.43% | 1.28% | 10.2% |
| 5 | -0.58 | 0.18 | -0.85% | 0.87% | 6.9% |
| 10 | -0.27 | 0.31 | -0.39% | 0.60% | 4.8% |
| 20 | -0.04 | 0.42 | -0.06% | 0.45% | 3.5% |
| 40 | 0.17 | 0.56 | 0.26% | 0.36% | 2.9% |
| 60 | 0.26 | 0.63 | 0.41% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.32 | 0.34 | 0.31 | 0.30 | 0.30 | 0.31 | 0.30 | 0.33 | 0.34 | 0.34 | 0.32 | 0.31 | 0.28 | 0.31 | 0.32 | 0.29 | 0.28 | 0.29 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -1.13 | -1.38 | -0.61 | -1.15 | -1.13 | -1.38 |
| 2013 | 0.29 | 0.83 | 0.25 | 2.33 | 0.34 | 0.83 | 0.25 |
| 2014 | 0.27 | 1.30 | 0.81 | 0.86 | -0.91 | 1.30 | 0.81 |
| 2015 | 0.86 | 2.48 | 2.11 | 2.46 | 1.14 | 2.48 | 2.11 |
| 2016 | 0.09 | -1.15 | -1.50 | -1.16 | -2.71 | -1.15 | -1.50 |
| 2017 | 0.50 | 1.42 | 1.04 | 1.05 | -0.60 | 1.42 | 1.04 |
| 2018 | 0.35 | 1.91 | 1.51 | 0.08 | -1.62 | 1.91 | 1.51 |
| 2019 | -0.03 | -1.09 | -1.51 | -1.87 | -3.33 | -1.09 | -1.51 |
| 2020 | 0.16 | -0.24 | -0.59 | -1.52 | -2.64 | -0.24 | -0.59 |
| 2021 | 0.80 | 3.04 | 2.72 | 1.70 | 0.38 | 3.04 | 2.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: -114% of the gross P&L (14% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.01% against 0.99%).
- Against the market: long side 0.76% a year (Sharpe 0.79), short side 0.22% (Sharpe 0.20; positive = its names lagged the market); long share 78%. Raw: long 8.42%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.68% | 0.69 | 0.33 |
| mid | 43% | 0.43% | 0.42 | 0.32 |
| high | -12% | -0.11% | -0.12 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.109% | -11.0% | 2409 |
| PEGA@2004-01-02 | PEGA | -0.081% | -8.3% | 2409 |
| STMP@2004-01-02 |  | 0.071% | 7.2% | 2332 |
| NAV@2004-01-02 |  | -0.068% | -6.9% | 2302 |
| APOL@2004-01-02 |  | -0.060% | -6.1% | 1176 |
| SGMS@2004-01-02 | SGMS | -0.055% | -5.5% | 2366 |
| TSLA@2010-06-29 | TSLA | -0.052% | -5.2% | 2374 |
| AVII@2004-01-02 | SRPT | 0.049% | 5.0% | 2328 |
| MODI@2004-01-02 | MOD | 0.043% | 4.3% | 1966 |
| NVDA@2004-01-02 | NVDA | 0.040% | 4.1% | 2363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.06431 | 17.6% | -1.1336% | -11.5% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04628 | -15.2% | 0.7025% | 7.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00304 | 199.7% | 0.6081% | 6.2% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04918 | 11.0% | -0.5407% | -5.5% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.12821 | -4.0% | -0.5166% | -5.2% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08341 | -5.0% | 0.4205% | 4.3% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08550 | 4.6% | -0.3912% | -4.0% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05073 | 7.6% | -0.3865% | -3.9% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05194 | 7.3% | -0.3806% | -3.9% |  |
| 2012-06-29 | MODI@2004-01-02 | MOD | 0.06312 | 6.0% | 0.3764% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -165% of the gross P&L (15% of the absolute contributions); top 10 names: -119%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.38% against 0.30%).
- Against the market: long side 1.11% a year (Sharpe 0.75), short side -0.82% (Sharpe -0.51; positive = its names lagged the market); long share 383%. Raw: long 8.79%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.07% | -0.07 | 0.32 |
| mid | 21% | 0.06% | 0.06 | 0.32 |
| high | 103% | 0.31% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.143% | -46.8% | 1550 |
| GME@2004-01-02 | GME | -0.121% | -39.6% | 1420 |
| AVII@2004-01-02 | SRPT | 0.109% | 35.7% | 1513 |
| PEGA@2004-01-02 | PEGA | -0.079% | -25.9% | 1490 |
| ADM@2004-01-02 | ADM | -0.068% | -22.5% | 1529 |
| AZZ@2004-01-02 | AZZ | -0.062% | -20.5% | 1434 |
| SIG@2004-11-16 | SIG | 0.060% | 19.7% | 1526 |
| APOL@2004-01-02 |  | -0.057% | -18.7% | 748 |
| CSIQ@2006-11-09 | CSIQ | 0.055% | 18.0% | 1349 |
| HRB@2004-01-02 | HRB | -0.055% | -17.9% | 1561 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09334 | 17.6% | -1.6453% | -54.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00552 | 199.7% | 1.1021% | 36.2% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03776 | -15.2% | 0.5731% | 18.8% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.12821 | -4.0% | -0.5166% | -17.0% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03717 | 11.0% | -0.4087% | -13.4% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05482 | 7.3% | -0.4017% | -13.2% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05167 | 7.6% | -0.3936% | -12.9% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08134 | 4.6% | -0.3721% | -12.2% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.07232 | -5.0% | 0.3646% | 12.0% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.09334 | 3.8% | 0.3584% | 11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.29 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **22,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
