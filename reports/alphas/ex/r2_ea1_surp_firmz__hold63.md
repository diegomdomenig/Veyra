# r2_ea1_surp_firmz__hold63

EA1: consensus EPS surprise over the close before the release, scaled by the std of the firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; held 63 sessions (variant c).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.33 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / -0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -194% / 14% / -79% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.95 |
| IC t-stat (Newey-West, 10 lags) | 5.39 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.00% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.01 | 0.06 |
| residual Sharpe after momentum and reversal | 0.33 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.44 |
| rank IC x 100 | 0.37 | 0.48 |
| IC t-stat | 5.39 | 5.25 |
| P&L t-stat, gross, unsmoothed | 0.02 | 0.18 |
| Sharpe, gross, best-net half-life | 0.37 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.33** | 0.12 | -0.04 | 0.14 |
| unsmoothed (h0) | 0.01 | -0.05 | 0.07 | -0.02 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | -0.18 | 0.04 | -0.00 | -0.09 | 0.30 | 0.09 | 0.08 | 0.16 | -0.16 | -0.13 | 0.04 | -0.05 | 0.08 | 0.19 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.01 | -0.99% | 0.76% | 6.0% |
| 2 | -0.68 | -0.09 | -0.92% | 0.56% | 4.5% |
| 5 | -0.62 | -0.10 | -0.86% | 0.49% | 3.9% |
| 10 | -0.52 | -0.04 | -0.73% | 0.44% | 3.5% |
| 20 | -0.32 | 0.11 | -0.47% | 0.39% | 3.1% |
| 40 | -0.10 | 0.29 | -0.15% | 0.35% | 2.8% |
| 60 | 0.00 | 0.37 | 0.00% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.35 | 0.33 | 0.32 | 0.32 | 0.32 | 0.31 | 0.30 | 0.30 | 0.31 | 0.31 | 0.31 | 0.30 | 0.30 | 0.30 | 0.32 | 0.31 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -1.63 | -1.86 | -1.20 | -1.58 | -1.63 | -1.86 |
| 2013 | 0.41 | 1.00 | 0.45 | 1.63 | 0.51 | 1.00 | 0.45 |
| 2014 | 0.24 | 1.18 | 0.67 | -0.26 | -1.25 | 1.18 | 0.67 |
| 2015 | 0.80 | 1.75 | 1.37 | 2.58 | 1.74 | 1.75 | 1.37 |
| 2016 | 0.28 | -1.38 | -1.75 | -1.41 | -2.23 | -1.38 | -1.75 |
| 2017 | 0.65 | 1.08 | 0.69 | 1.09 | 0.22 | 1.08 | 0.69 |
| 2018 | 0.30 | 0.99 | 0.56 | 0.05 | -0.87 | 0.99 | 0.56 |
| 2019 | -0.40 | -1.39 | -1.83 | -2.58 | -3.41 | -1.39 | -1.83 |
| 2020 | 0.17 | -0.18 | -0.55 | -1.62 | -2.29 | -0.18 | -0.55 |
| 2021 | 1.12 | 2.94 | 2.65 | 2.96 | 2.33 | 2.94 | 2.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -194% of the gross P&L (14% of the absolute contributions); top 10 names: -79%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.55% against 0.57%).
- Against the market: long side 0.55% a year (Sharpe 0.58), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 100%. Raw: long 8.22%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.42% | 0.43 | 0.32 |
| mid | 62% | 0.36% | 0.36 | 0.32 |
| high | -36% | -0.21% | -0.21 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.138% | -24.2% | 2409 |
| PEGA@2004-01-02 | PEGA | -0.120% | -20.9% | 2409 |
| NAV@2004-01-02 |  | -0.076% | -13.3% | 2302 |
| STMP@2004-01-02 |  | 0.062% | 10.9% | 2332 |
| MODI@2004-01-02 | MOD | 0.059% | 10.3% | 1966 |
| SGMS@2004-01-02 | SGMS | -0.052% | -9.0% | 2366 |
| TSLA@2010-06-29 | TSLA | -0.051% | -8.9% | 2374 |
| APOL@2004-01-02 |  | -0.051% | -8.8% | 1176 |
| GME@2004-01-02 | GME | -0.045% | -7.9% | 2127 |
| BF.B@2004-01-02 | BF.B | -0.042% | -7.3% | 2409 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.06623 | 17.6% | -1.1675% | -20.4% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04352 | -15.2% | 0.6606% | 11.5% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13242 | -4.0% | -0.5335% | -9.3% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04821 | 11.0% | -0.5300% | -9.3% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.08309 | 6.3% | 0.5222% | 9.1% |  |
| 2012-06-21 | PEGA@2004-01-02 | PEGA | 0.07875 | -5.9% | -0.4676% | -8.2% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08991 | -5.0% | 0.4533% | 7.9% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.09221 | 4.6% | -0.4219% | -7.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00210 | 199.7% | 0.4204% | 7.3% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05342 | 7.6% | -0.4069% | -7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: -15695% of the gross P&L (13% of the absolute contributions); top 10 names: -3938%.
- Returns clipped at ±30%: gross Sharpe -0.00 (return a year -0.01% against 0.01%).
- Against the market: long side 0.49% a year (Sharpe 0.53), short side -0.50% (Sharpe -0.44; positive = its names lagged the market); long share -5622%. Raw: long 8.17%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -523% | -0.04% | -0.05 | 0.32 |
| mid | 1042% | 0.09% | 0.11 | 0.32 |
| high | -418% | -0.03% | -0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.150% | -1797.8% | 2199 |
| ADM@2004-01-02 | ADM | -0.100% | -1198.1% | 2250 |
| PEGA@2004-01-02 | PEGA | -0.073% | -878.2% | 2114 |
| MODI@2004-01-02 | MOD | 0.057% | 687.0% | 1593 |
| WOR@2004-01-02 | WOR | 0.050% | 602.7% | 2157 |
| APOL@2004-01-02 |  | -0.048% | -577.3% | 1023 |
| SGMS@2004-01-02 | SGMS | -0.034% | -407.5% | 1969 |
| SCHN@2004-01-02 | SCHN | 0.034% | 406.0% | 2194 |
| BF.B@2004-01-02 | BF.B | -0.033% | -394.3% | 1054 |
| OCZ@2010-04-23 | OCZ | -0.032% | -380.7% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09722 | 17.6% | -1.7137% | -2051.7% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13242 | -4.0% | -0.5335% | -638.7% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03289 | -15.2% | 0.4992% | 597.6% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.07015 | 6.3% | 0.4408% | 527.8% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05632 | 7.3% | -0.4127% | -494.1% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05413 | 7.6% | -0.4123% | -493.7% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03654 | 11.0% | -0.4017% | -480.9% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.07919 | -5.0% | 0.3993% | 478.0% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08675 | 4.6% | -0.3969% | -475.1% |  |
| 2012-06-21 | PEGA@2004-01-02 | PEGA | 0.06563 | -5.9% | -0.3897% | -466.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.35 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **12,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
