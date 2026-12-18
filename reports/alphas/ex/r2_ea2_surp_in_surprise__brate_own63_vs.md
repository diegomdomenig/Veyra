# r2_ea2_surp_in_surprise__brate_own63_vs

EA2 control: the beat rate alone ((beats - misses) / n over the previous 8 releases, at least 4), own history, held 63 sessions, inverse-volatility sizing: is __ez only habitual beating?.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.93 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.04 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.28 |
| IC t-stat (Newey-West, 10 lags) | 6.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0052 / 6.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.76 | 0.36 |
| residual Sharpe after momentum and reversal | 0.93 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.62 |
| rank IC x 100 | 0.49 | 0.69 |
| IC t-stat | 6.71 | 5.99 |
| P&L t-stat, gross, unsmoothed | 2.37 | 1.15 |
| Sharpe, gross, best-net half-life | 0.98 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.98 | **0.93** | 0.06 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.76 | 0.67 | 0.08 | 0.00 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | -0.10 | 0.11 | -0.01 | -0.01 | 0.22 | 0.03 | 0.32 | 0.02 | -0.22 | -0.21 | -0.02 | -0.16 | 0.11 | 0.19 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.76 | 0.05% | 0.62% | 4.9% |
| 2 | 0.29 | 0.85 | 0.34% | 0.42% | 3.3% |
| 5 | 0.37 | 0.86 | 0.42% | 0.35% | 2.8% |
| 10 | 0.42 | 0.88 | 0.48% | 0.32% | 2.5% |
| 20 | 0.46 | 0.91 | 0.53% | 0.30% | 2.3% |
| 40 | 0.52 | 0.95 | 0.59% | 0.28% | 2.3% |
| 60 | 0.54 | 0.98 | 0.62% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.51 | 0.51 | 0.50 | 0.51 | 0.50 | 0.50 | 0.51 | 0.51 | 0.51 | 0.51 | 0.51 | 0.50 | 0.50 | 0.50 | 0.49 | 0.51 | 0.51 | 0.51 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.14 | -0.23 | -0.57 | -0.48 | -1.10 | -0.23 | -0.57 |
| 2014 | 0.50 | 1.75 | 1.19 | 1.08 | 0.11 | 1.75 | 1.19 |
| 2015 | 0.79 | 3.00 | 2.51 | 2.88 | 2.09 | 3.00 | 2.51 |
| 2016 | -0.15 | -0.39 | -0.82 | -1.35 | -2.06 | -0.39 | -0.82 |
| 2017 | 0.77 | 1.98 | 1.45 | 2.11 | 1.20 | 1.98 | 1.45 |
| 2018 | 0.59 | 2.20 | 1.68 | 1.93 | 1.06 | 2.20 | 1.68 |
| 2019 | 0.33 | -0.32 | -0.84 | -0.66 | -1.58 | -0.32 | -0.84 |
| 2020 | 0.30 | 0.11 | -0.35 | 0.46 | -0.22 | 0.11 | -0.35 |
| 2021 | 0.99 | 2.50 | 2.05 | 2.11 | 1.45 | 2.50 | 2.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.98

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 1.18% against 1.11%).
- Against the market: long side 0.89% a year (Sharpe 0.61), short side 0.23% (Sharpe 0.19; positive = its names lagged the market); long share 79%. Raw: long 7.17%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.50% | 0.76 | 0.25 |
| mid | 17% | 0.19% | 0.27 | 0.29 |
| high | 38% | 0.42% | 0.61 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.097% | -8.7% | 2159 |
| SJM@2004-01-02 | SJM | 0.087% | 7.8% | 2159 |
| THO@2004-01-02 | THO | -0.060% | -5.4% | 2156 |
| PEGA@2004-01-02 | PEGA | -0.058% | -5.2% | 2159 |
| COO@2004-01-02 | COO | -0.042% | -3.7% | 2158 |
| MOV@2004-01-02 | MOV | 0.041% | 3.6% | 2159 |
| TSLA@2010-06-29 | TSLA | -0.040% | -3.6% | 2115 |
| STMP@2004-01-02 |  | 0.038% | 3.4% | 2078 |
| ROL@2004-01-02 | ROL | -0.032% | -2.9% | 2062 |
| UNF@2004-01-02 | UNF | 0.029% | 2.7% | 2145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.04822 | -11.2% | -0.5399% | -4.9% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.08501 | 6.1% | 0.5188% | 4.7% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.16377 | 3.1% | 0.5011% | 4.5% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.09211 | -5.1% | -0.4733% | -4.3% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | -0.09721 | -3.5% | 0.3364% | 3.0% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.12435 | -2.4% | -0.2993% | -2.7% |  |
| 2013-06-13 | PEGA@2004-01-02 | PEGA | -0.11027 | 2.6% | -0.2876% | -2.6% |  |
| 2013-06-17 | PEGA@2004-01-02 | PEGA | -0.08773 | 3.2% | -0.2811% | -2.5% |  |
| 2013-06-11 | MOV@2004-01-02 | MOV | 0.13420 | -1.9% | -0.2520% | -2.3% |  |
| 2013-06-13 | MOV@2004-01-02 | MOV | 0.10294 | 2.4% | 0.2477% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: -23% of the gross P&L (11% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 0.98% against 0.89%).
- Against the market: long side 0.84% a year (Sharpe 0.57), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 95%. Raw: long 7.13%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.46% | 0.74 | 0.25 |
| mid | 15% | 0.13% | 0.18 | 0.29 |
| high | 33% | 0.30% | 0.41 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.071% | -8.0% | 1958 |
| ADM@2004-01-02 | ADM | -0.067% | -7.5% | 2125 |
| SJM@2004-01-02 | SJM | 0.059% | 6.7% | 2068 |
| UNF@2004-01-02 | UNF | 0.044% | 5.0% | 1879 |
| THO@2004-01-02 | THO | -0.042% | -4.8% | 2011 |
| LULU@2007-07-30 | LULU | -0.040% | -4.5% | 2037 |
| BKS@2004-01-02 | BKS | -0.038% | -4.3% | 1147 |
| TSLA@2010-06-29 | TSLA | -0.038% | -4.3% | 2001 |
| STMP@2004-01-02 |  | 0.035% | 4.0% | 1857 |
| ROL@2004-01-02 | ROL | -0.031% | -3.5% | 2043 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-20 | NAV@2004-01-02 | NAV | 0.04935 | -11.2% | -0.5526% | -6.2% |  |
| 2013-06-07 | SJM@2004-01-02 | SJM | 0.16377 | 3.1% | 0.5011% | 5.6% |  |
| 2013-06-20 | MOV@2004-01-02 | MOV | 0.08661 | -5.1% | -0.4450% | -5.0% |  |
| 2013-06-12 | LULU@2007-07-30 | LULU | 0.08484 | -5.2% | -0.4439% | -5.0% |  |
| 2013-06-27 | MOV@2004-01-02 | MOV | 0.05037 | 6.1% | 0.3074% | 3.5% |  |
| 2013-06-20 | COO@2004-01-02 | COO | -0.10340 | -2.8% | 0.2946% | 3.3% |  |
| 2013-06-12 | MOV@2004-01-02 | MOV | 0.11442 | -2.4% | -0.2753% | -3.1% |  |
| 2013-06-26 | BKS@2004-01-02 | BKS | -0.04578 | 5.4% | -0.2493% | -2.8% |  |
| 2013-06-11 | MOV@2004-01-02 | MOV | 0.13240 | -1.9% | -0.2486% | -2.8% |  |
| 2013-06-12 | ZQK@2004-01-02 | ZQK | -0.08484 | -2.6% | 0.2215% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.38 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **22,836**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
