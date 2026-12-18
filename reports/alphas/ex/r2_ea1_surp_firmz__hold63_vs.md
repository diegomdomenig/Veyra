# r2_ea1_surp_firmz__hold63_vs

EA1: consensus EPS surprise over the close before the release, scaled by the std of the firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; held 63 sessions; inverse-volatility sizing.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -162% / 12% / -57% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.95 |
| IC t-stat (Newey-West, 10 lags) | 5.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.19 |
| residual Sharpe after momentum and reversal | 0.37 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.50 |
| rank IC x 100 | 0.37 | 0.48 |
| IC t-stat | 5.39 | 5.25 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.57 |
| Sharpe, gross, best-net half-life | 0.42 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.37** | 0.12 | -0.03 | 0.17 |
| unsmoothed (h0) | 0.15 | 0.10 | 0.07 | -0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | -0.15 | 0.03 | 0.01 | -0.09 | 0.33 | 0.07 | 0.09 | 0.16 | -0.17 | -0.14 | 0.04 | -0.06 | 0.09 | 0.20 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.15 | -0.86% | 0.80% | 6.4% |
| 2 | -0.70 | 0.01 | -0.81% | 0.59% | 4.6% |
| 5 | -0.66 | -0.02 | -0.78% | 0.52% | 4.1% |
| 10 | -0.57 | 0.02 | -0.69% | 0.47% | 3.7% |
| 20 | -0.39 | 0.15 | -0.49% | 0.43% | 3.4% |
| 40 | -0.17 | 0.32 | -0.22% | 0.39% | 3.1% |
| 60 | -0.04 | 0.42 | -0.06% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.35 | 0.33 | 0.32 | 0.32 | 0.32 | 0.31 | 0.30 | 0.30 | 0.31 | 0.31 | 0.31 | 0.30 | 0.30 | 0.30 | 0.32 | 0.31 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -2.19 | -2.47 | -1.57 | -2.01 | -2.19 | -2.47 |
| 2013 | 0.41 | 1.75 | 1.02 | 2.35 | 0.90 | 1.75 | 1.02 |
| 2014 | 0.24 | 1.09 | 0.40 | -0.36 | -1.67 | 1.09 | 0.40 |
| 2015 | 0.80 | 1.99 | 1.51 | 2.95 | 1.88 | 1.99 | 1.51 |
| 2016 | 0.28 | -1.00 | -1.49 | -0.76 | -1.90 | -1.00 | -1.49 |
| 2017 | 0.65 | 1.28 | 0.75 | 1.29 | 0.13 | 1.28 | 0.75 |
| 2018 | 0.30 | 0.94 | 0.39 | 0.05 | -1.06 | 0.94 | 0.39 |
| 2019 | -0.40 | -1.09 | -1.66 | -2.17 | -3.24 | -1.09 | -1.66 |
| 2020 | 0.17 | -0.04 | -0.47 | -1.10 | -1.89 | -0.04 | -0.47 |
| 2021 | 1.12 | 2.83 | 2.47 | 2.91 | 2.14 | 2.83 | 2.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -162% of the gross P&L (12% of the absolute contributions); top 10 names: -57%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.57% against 0.55%).
- Against the market: long side 0.49% a year (Sharpe 0.36), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 92%. Raw: long 8.16%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.44% | 0.55 | 0.30 |
| mid | 45% | 0.25% | 0.31 | 0.31 |
| high | -25% | -0.14% | -0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.189% | -34.3% | 2409 |
| PEGA@2004-01-02 | PEGA | -0.091% | -16.5% | 2409 |
| BF.B@2004-01-02 | BF.B | -0.064% | -11.6% | 2409 |
| NAV@2004-01-02 |  | -0.048% | -8.8% | 2302 |
| APOL@2004-01-02 |  | -0.047% | -8.5% | 1176 |
| STMP@2004-01-02 |  | 0.042% | 7.7% | 2332 |
| CYBX@2004-01-02 | LIVN | 0.042% | 7.6% | 2409 |
| MODI@2004-01-02 | MOD | 0.041% | 7.5% | 1966 |
| TSLA@2010-06-29 | TSLA | -0.035% | -6.3% | 2374 |
| ABM@2004-01-02 | ABM | 0.033% | 5.9% | 2408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.04275 | 17.6% | -0.7536% | -13.7% |  |
| 2012-06-19 | ADM@2004-01-02 | ADM | 0.12191 | -3.6% | -0.4442% | -8.1% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.06295 | 6.3% | 0.3956% | 7.2% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02558 | -15.2% | 0.3883% | 7.1% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.09092 | -4.0% | -0.3663% | -6.7% |  |
| 2012-06-14 | FO@2004-01-02 | BEAM | -0.11700 | 2.9% | -0.3352% | -6.1% |  |
| 2012-06-21 | PEGA@2004-01-02 | PEGA | 0.05598 | -5.9% | -0.3324% | -6.0% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02895 | 11.0% | -0.3183% | -5.8% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.05959 | -5.0% | 0.3004% | 5.5% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.06363 | 4.6% | -0.2911% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -487% of the gross P&L (11% of the absolute contributions); top 10 names: -141%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.20% against 0.18%).
- Against the market: long side 0.49% a year (Sharpe 0.36), short side -0.33% (Sharpe -0.26; positive = its names lagged the market); long share 305%. Raw: long 8.16%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.09% | 0.13 | 0.30 |
| mid | 57% | 0.10% | 0.15 | 0.31 |
| high | -5% | -0.01% | -0.01 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.143% | -79.7% | 2250 |
| NAV@2004-01-02 |  | -0.104% | -58.2% | 2199 |
| BF.B@2004-01-02 | BF.B | -0.052% | -28.9% | 1054 |
| PEGA@2004-01-02 | PEGA | -0.050% | -28.0% | 2114 |
| WOR@2004-01-02 | WOR | 0.048% | 26.6% | 2157 |
| MODI@2004-01-02 | MOD | 0.045% | 25.1% | 1593 |
| APOL@2004-01-02 |  | -0.043% | -23.9% | 1023 |
| SVU@2004-01-02 |  | 0.039% | 22.1% | 1060 |
| CYBX@2004-01-02 | LIVN | 0.038% | 21.3% | 2106 |
| AVAV@2007-01-23 | AVAV | -0.031% | -17.5% | 2099 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.06934 | 17.6% | -1.2224% | -68.4% |  |
| 2012-06-19 | ADM@2004-01-02 | ADM | 0.11181 | -3.6% | -0.4074% | -22.8% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.02722 | -13.8% | 0.3744% | 21.0% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.09092 | -4.0% | -0.3663% | -20.5% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02273 | -15.2% | 0.3450% | 19.3% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.05271 | 6.3% | 0.3312% | 18.5% |  |
| 2012-06-14 | FO@2004-01-02 | BEAM | -0.10182 | 2.9% | -0.2917% | -16.3% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.03726 | 7.6% | -0.2838% | -15.9% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.06139 | 4.6% | -0.2809% | -15.7% |  |
| 2012-06-21 | PEGA@2004-01-02 | PEGA | 0.04592 | -5.9% | -0.2727% | -15.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.35 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **13,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
