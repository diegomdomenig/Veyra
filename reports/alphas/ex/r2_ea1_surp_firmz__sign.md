# r2_ea1_surp_firmz__sign

EA1 sign only: beat +1, miss -1, within half a cent 0; linear decay over 42 sessions.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.00 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.21 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -397% / 14% / -29% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | 0.11 |
| residual Sharpe after momentum and reversal | -0.00 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.34 |
| rank IC x 100 | 0.16 | 0.20 |
| IC t-stat | 2.35 | 2.78 |
| P&L t-stat, gross, unsmoothed | -0.16 | 0.31 |
| Sharpe, gross, best-net half-life | 0.20 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **-0.00** | 0.22 | -0.01 | 0.34 |
| unsmoothed (h0) | -0.06 | -0.18 | 0.15 | -0.03 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | -0.01 | 0.06 | -0.03 | -0.02 | 0.51 | 0.01 | 0.26 | 0.15 | -0.28 | -0.25 | -0.10 | -0.15 | 0.22 | 0.34 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.57 | -0.06 | -2.67% | 2.33% | 18.5% |
| 2 | -1.25 | -0.17 | -1.93% | 1.43% | 11.4% |
| 5 | -1.03 | -0.19 | -1.49% | 0.97% | 7.7% |
| 10 | -0.74 | -0.11 | -1.07% | 0.67% | 5.3% |
| 20 | -0.46 | 0.02 | -0.71% | 0.50% | 4.0% |
| 40 | -0.26 | 0.14 | -0.42% | 0.42% | 3.3% |
| 60 | -0.17 | 0.20 | -0.28% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.18 | 0.16 | 0.15 | 0.15 | 0.17 | 0.15 | 0.16 | 0.17 | 0.21 | 0.19 | 0.17 | 0.15 | 0.14 | 0.12 | 0.11 | 0.11 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.49 | -0.79 | -0.09 | -0.80 | -0.49 | -0.79 |
| 2013 | 0.33 | 0.74 | 0.15 | 2.73 | 0.58 | 0.74 | 0.15 |
| 2014 | 0.11 | 0.77 | 0.25 | 1.06 | -1.07 | 0.77 | 0.25 |
| 2015 | 0.70 | 1.19 | 0.82 | 2.21 | 0.67 | 1.19 | 0.82 |
| 2016 | -0.09 | -2.17 | -2.54 | -1.47 | -3.24 | -2.17 | -2.54 |
| 2017 | 0.09 | 0.70 | 0.28 | -0.57 | -2.52 | 0.70 | 0.28 |
| 2018 | 0.27 | 1.07 | 0.66 | -0.75 | -2.61 | 1.07 | 0.66 |
| 2019 | -0.20 | -1.99 | -2.39 | -2.82 | -4.57 | -1.99 | -2.39 |
| 2020 | -0.12 | 0.40 | 0.12 | -2.56 | -3.74 | 0.40 | 0.12 |
| 2021 | 0.54 | 2.16 | 1.82 | 2.98 | 1.39 | 2.16 | 1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: -397% of the gross P&L (14% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.34% against 0.34%).
- Against the market: long side 0.19% a year (Sharpe 0.16), short side 0.14% (Sharpe 0.11; positive = its names lagged the market); long share 58%. Raw: long 7.85%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.10% | 0.10 | 0.33 |
| mid | 82% | 0.28% | 0.27 | 0.33 |
| high | -11% | -0.04% | -0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.094% | -27.8% | 2302 |
| TITN@2007-12-06 | TITN | 0.085% | 25.1% | 1044 |
| SGMS@2004-01-02 | SGMS | -0.063% | -18.6% | 2366 |
| MODI@2004-01-02 | MOD | 0.054% | 16.0% | 1966 |
| NVDA@2004-01-02 | NVDA | 0.053% | 15.7% | 2363 |
| OCZ@2010-04-23 | OCZ | -0.049% | -14.5% | 57 |
| STMP@2004-01-02 |  | 0.048% | 14.1% | 2332 |
| NVAX@2004-01-02 | NVAX | -0.045% | -13.3% | 973 |
| BLNK@2018-02-14 | BLNK | -0.044% | -13.1% | 336 |
| ADM@2004-01-02 | ADM | -0.044% | -13.0% | 2409 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | TITN@2007-12-06 | TITN | -0.05985 | -21.8% | 1.3027% | 38.5% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.05654 | 17.6% | -0.9967% | -29.4% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01565 | 23.0% | -0.3603% | -10.6% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02239 | -15.2% | 0.3399% | 10.0% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01085 | 30.1% | -0.3272% | -9.7% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.09542 | -3.2% | -0.3083% | -9.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00145 | 199.7% | 0.2889% | 8.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00166 | 168.1% | -0.2793% | -8.2% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.05823 | 4.6% | 0.2678% | 7.9% |  |
| 2012-06-29 | MODI@2004-01-02 | MOD | 0.04188 | 6.0% | 0.2498% | 7.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 728% of the gross P&L (15% of the absolute contributions); top 10 names: -134%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.12% against -0.10%).
- Against the market: long side 0.59% a year (Sharpe 0.38), short side -0.71% (Sharpe -0.44; positive = its names lagged the market); long share -518%. Raw: long 8.27%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 548% | -0.56% | -0.56 | 0.32 |
| mid | 45% | -0.05% | -0.04 | 0.32 |
| high | -493% | 0.50% | 0.51 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.152% | 149.9% | 1550 |
| GME@2004-01-02 | GME | 0.145% | -142.7% | 1420 |
| TITN@2007-12-06 | TITN | 0.094% | -92.2% | 646 |
| AZZ@2004-01-02 | AZZ | -0.073% | 71.6% | 1434 |
| MODI@2004-01-02 | MOD | 0.059% | -57.9% | 1169 |
| AVII@2004-01-02 | SRPT | 0.059% | -57.8% | 1513 |
| SCHN@2004-01-02 | SCHN | 0.052% | -51.4% | 1596 |
| RAD@2004-01-02 | RAD | 0.049% | -48.7% | 926 |
| ACAD@2004-05-27 | ACAD | -0.048% | 47.8% | 1461 |
| MW@2004-01-02 | TLRD | -0.048% | 47.0% | 1194 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.07663 | 17.6% | -1.3508% | 133.3% |  |
| 2012-06-07 | TITN@2007-12-06 | TITN | -0.05985 | -21.8% | 1.3027% | -128.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00227 | 199.7% | 0.4532% | -44.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00307 | 134.8% | 0.4146% | -40.9% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02521 | -15.2% | 0.3826% | -37.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00336 | 92.7% | 0.3116% | -30.8% |  |
| 2012-07-02 | GBX@2004-01-02 | GBX | 0.03114 | -10.0% | -0.3099% | 30.6% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.09542 | -3.2% | -0.3083% | 30.4% |  |
| 2012-07-10 | XRTX@2004-06-24 | XRTX | 0.03953 | -7.7% | -0.3041% | 30.0% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.07663 | 3.8% | 0.2942% | -29.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.20 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **12,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
