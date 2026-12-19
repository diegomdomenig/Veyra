# r2_in76_owner_skill__ctrl_unw

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; doubt-test control, the same owner-days unweighted: x = sign x size for every owner-day; score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 199% / 12% / -53% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.70 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 55% |
| event IC (scored names only), mean / t-stat | -0.0012 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.03 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.11% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.41 |
| residual Sharpe after momentum and reversal | 0.80 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.38 |
| rank IC x 100 | -0.11 | -0.26 |
| IC t-stat | -1.70 | -2.87 |
| P&L t-stat, gross, unsmoothed | 1.03 | 1.28 |
| Sharpe, gross, best-net half-life | 0.34 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.55 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.80** | -0.24 | 0.03 | 0.52 |
| unsmoothed (h0) | 0.34 | 0.80 | -0.24 | 0.03 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.16 | -0.11 | -0.07 | 0.04 | 0.07 | -0.66 | -0.08 | -0.39 | -0.16 | 0.35 | 0.37 | 0.26 | 0.32 | -0.25 | 0.55 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.34 | -0.41% | 0.68% | 5.4% |
| 2 | -0.30 | 0.20 | -0.46% | 0.53% | 4.2% |
| 5 | -0.30 | 0.15 | -0.48% | 0.47% | 3.7% |
| 10 | -0.30 | 0.10 | -0.50% | 0.42% | 3.3% |
| 20 | -0.34 | 0.02 | -0.59% | 0.37% | 3.0% |
| 40 | -0.38 | -0.06 | -0.69% | 0.33% | 2.6% |
| 60 | -0.41 | -0.11 | -0.76% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.15 | -0.16 | -0.16 | -0.15 | -0.16 | -0.17 | -0.17 | -0.17 | -0.17 | -0.16 | -0.16 | -0.14 | -0.15 | -0.14 | -0.15 | -0.15 | -0.15 | -0.17 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 2.54 | 1.68 | 2.54 | 1.68 | 2.54 | 1.68 |
| 2013 | -0.04 | 0.39 | -0.62 | 0.39 | -0.62 | 0.39 | -0.62 |
| 2014 | -0.09 | -0.77 | -1.65 | -0.77 | -1.65 | -0.77 | -1.65 |
| 2015 | -0.37 | -0.53 | -1.10 | -0.53 | -1.10 | -0.53 | -1.10 |
| 2016 | 0.06 | 2.13 | 1.49 | 2.13 | 1.49 | 2.13 | 1.49 |
| 2017 | -0.29 | 0.60 | -0.17 | 0.60 | -0.17 | 0.60 | -0.17 |
| 2018 | -0.25 | 0.38 | -0.32 | 0.38 | -0.32 | 0.38 | -0.32 |
| 2019 | 0.33 | 1.63 | 1.07 | 1.63 | 1.07 | 1.63 | 1.07 |
| 2020 | -0.26 | -0.66 | -1.06 | -0.66 | -1.06 | -0.66 | -1.06 |
| 2021 | -0.42 | -0.93 | -1.51 | -0.93 | -1.51 | -0.93 | -1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: 199% of the gross P&L (12% of the absolute contributions); top 10 names: -53%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.53% against 0.52%).
- Against the market: long side 0.41% a year (Sharpe 0.53), short side 0.11% (Sharpe 0.11; positive = its names lagged the market); long share 79%. Raw: long 8.28%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 0.65% | 0.90 | 0.32 |
| mid | -11% | -0.05% | -0.07 | 0.33 |
| high | -15% | -0.08% | -0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -9.5% | 2285 |
| MPWR@2004-11-19 | MPWR | -0.043% | -8.4% | 2517 |
| ABG@2004-01-02 | ABG | -0.032% | -6.1% | 2517 |
| YELP@2012-03-02 | YELP | -0.031% | -6.0% | 2226 |
| CDLX@2018-02-09 | CDLX | -0.030% | -5.9% | 588 |
| NVDA@2004-01-02 | NVDA | -0.030% | -5.8% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.029% | 5.6% | 2223 |
| FIVN@2014-04-04 | FIVN | -0.029% | -5.5% | 1300 |
| SAM@2004-01-02 | SAM | -0.028% | -5.5% | 2517 |
| ARWR@2004-09-03 | ARWR | -0.028% | -5.4% | 1429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00105 | 281.1% | -0.2952% | -5.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00136 | 134.8% | -0.1833% | -3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00078 | 199.7% | 0.1564% | 3.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00137 | 92.7% | -0.1266% | -2.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00137 | 86.9% | -0.1193% | -2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00109 | 103.9% | -0.1132% | -2.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00113 | -87.3% | 0.0990% | 1.9% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00097 | 95.1% | 0.0923% | 1.8% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00132 | 68.7% | -0.0906% | -1.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00100 | 87.7% | 0.0880% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.13 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **87,159**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
