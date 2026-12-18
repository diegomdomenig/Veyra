# r2_ea5_surp_rev_margin_split__pct

EA5 in percent, own-scaled: EA4's revenue surprise over the firm's own revenue-surprise std, plus 0.25 x the margin surprise (actual EPS/revenue over the consensus margin - 1) over the firm's own margin-surprise std (previous 8, at least 4); releases where both have their own scale; linear decay over 42 sessions.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 4.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / -0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.33 |
| residual Sharpe after momentum and reversal | 0.56 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.56 |
| rank IC x 100 | 0.32 | 0.35 |
| IC t-stat | 4.22 | 4.37 |
| P&L t-stat, gross, unsmoothed | 1.40 | 1.02 |
| Sharpe, gross, best-net half-life | 0.66 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.56** | 0.31 | 0.00 | 0.57 |
| unsmoothed (h0) | 0.47 | 0.34 | 0.21 | -0.01 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.22 | 0.05 | -0.03 | 0.08 | 0.68 | -0.01 | 0.41 | 0.09 | -0.40 | -0.37 | -0.31 | -0.31 | 0.38 | 0.60 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.47 | -1.12% | 1.67% | 13.3% |
| 2 | -0.41 | 0.45 | -0.62% | 1.09% | 8.6% |
| 5 | -0.14 | 0.52 | -0.20% | 0.75% | 5.9% |
| 10 | 0.06 | 0.55 | 0.09% | 0.53% | 4.2% |
| 20 | 0.19 | 0.57 | 0.32% | 0.40% | 3.2% |
| 40 | 0.32 | 0.62 | 0.56% | 0.33% | 2.6% |
| 60 | 0.38 | 0.66 | 0.71% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.30 | 0.29 | 0.30 | 0.30 | 0.31 | 0.29 | 0.30 | 0.31 | 0.33 | 0.31 | 0.28 | 0.25 | 0.23 | 0.22 | 0.19 | 0.20 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.47 | 1.02 | 0.60 | 2.54 | 1.58 | 1.02 | 0.60 |
| 2014 | 0.12 | 1.56 | 1.06 | 1.41 | -0.40 | 1.56 | 1.06 |
| 2015 | 0.52 | 1.93 | 1.65 | 0.81 | -0.28 | 1.93 | 1.65 |
| 2016 | 0.08 | -1.94 | -2.24 | -1.40 | -2.84 | -1.94 | -2.24 |
| 2017 | 0.37 | 1.98 | 1.67 | 0.34 | -1.10 | 1.98 | 1.67 |
| 2018 | 0.39 | 1.03 | 0.70 | 0.23 | -1.12 | 1.03 | 0.70 |
| 2019 | 0.28 | -1.00 | -1.30 | -0.48 | -1.67 | -1.00 | -1.30 |
| 2020 | 0.36 | 0.84 | 0.63 | 0.51 | -0.44 | 0.84 | 0.63 |
| 2021 | 0.39 | 1.47 | 1.17 | 1.18 | -0.26 | 1.47 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -52% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.26% against 1.22%).
- Against the market: long side 1.24% a year (Sharpe 0.92), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 7.61%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.16% | 0.22 | 0.25 |
| mid | 31% | 0.38% | 0.44 | 0.28 |
| high | 55% | 0.67% | 0.73 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BOBE@2004-01-02 |  | 0.148% | 12.1% | 1160 |
| SONC@2004-01-02 |  | -0.122% | -10.0% | 1390 |
| RHAT@2004-01-02 |  | 0.112% | 9.2% | 1536 |
| ESL@2004-01-02 |  | -0.092% | -7.6% | 1451 |
| PKE@2004-01-02 | PKE | -0.072% | -5.9% | 67 |
| IHS@2005-11-11 | INFO | -0.063% | -5.2% | 2146 |
| CONN@2004-01-02 | CONN | 0.063% | 5.2% | 1702 |
| STMP@2004-01-02 |  | 0.061% | 5.0% | 2078 |
| ENDP@2004-01-02 | ENDP | -0.046% | -3.8% | 1406 |
| NVDA@2004-01-02 | NVDA | 0.042% | 3.5% | 2050 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.14669 | 3.6% | 0.5267% | 4.3% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.11960 | 4.0% | -0.4746% | -3.9% |  |
| 2013-07-11 | RHAT@2004-01-02 | RHT | 0.08698 | 4.6% | 0.4031% | 3.3% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.15249 | 2.5% | -0.3836% | -3.2% |  |
| 2013-06-26 | RHAT@2004-01-02 | RHT | 0.14683 | 2.0% | 0.2978% | 2.4% |  |
| 2013-06-26 | BOBE@2004-01-02 | BOBE | 0.15249 | 2.0% | 0.2975% | 2.4% |  |
| 2013-07-01 | BOBE@2004-01-02 | BOBE | 0.14203 | 1.9% | 0.2660% | 2.2% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.16470 | 1.6% | 0.2656% | 2.2% |  |
| 2013-07-02 | BOBE@2004-01-02 | BOBE | 0.13301 | 1.9% | 0.2501% | 2.1% |  |
| 2013-07-01 | SONC@2004-01-02 | SONC | -0.14203 | 1.6% | -0.2343% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -44% of the gross P&L (14% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.78% against 0.77%).
- Against the market: long side 0.99% a year (Sharpe 0.60), short side -0.24% (Sharpe -0.13; positive = its names lagged the market); long share 131%. Raw: long 7.38%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.10% | -0.12 | 0.25 |
| mid | 22% | 0.17% | 0.19 | 0.27 |
| high | 90% | 0.69% | 0.74 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | -0.120% | -15.6% | 1200 |
| BOBE@2004-01-02 |  | 0.118% | 15.4% | 773 |
| SONC@2004-01-02 |  | -0.102% | -13.3% | 882 |
| CONN@2004-01-02 | CONN | 0.092% | 12.0% | 822 |
| RHAT@2004-01-02 |  | 0.088% | 11.5% | 949 |
| PKE@2004-01-02 | PKE | -0.080% | -10.4% | 43 |
| ESL@2004-01-02 |  | -0.073% | -9.5% | 863 |
| AZZ@2004-01-02 | AZZ | -0.063% | -8.2% | 1266 |
| HIBB@2004-01-02 | HIBB | 0.060% | 7.8% | 1236 |
| IHS@2005-11-11 | INFO | -0.059% | -7.7% | 1383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-27 | RHAT@2004-01-02 | RHT | 0.13721 | 3.6% | 0.4926% | 6.4% |  |
| 2013-06-26 | SONC@2004-01-02 | SONC | -0.15249 | 2.5% | -0.3836% | -5.0% |  |
| 2013-07-05 | SONC@2004-01-02 | SONC | -0.09521 | 4.0% | -0.3778% | -4.9% |  |
| 2013-07-11 | RHAT@2004-01-02 | RHT | 0.06784 | 4.6% | 0.3144% | 4.1% |  |
| 2013-06-26 | RHAT@2004-01-02 | RHT | 0.14683 | 2.0% | 0.2978% | 3.9% |  |
| 2013-06-26 | BOBE@2004-01-02 | BOBE | 0.15249 | 2.0% | 0.2975% | 3.9% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01010 | 27.8% | -0.2807% | -3.7% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00564 | 48.1% | 0.2717% | 3.6% |  |
| 2013-06-27 | BOBE@2004-01-02 | BOBE | 0.15994 | 1.6% | 0.2579% | 3.4% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.01175 | 21.6% | -0.2535% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.32 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **39,888**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
