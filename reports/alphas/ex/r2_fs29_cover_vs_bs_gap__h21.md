# r2_fs29_cover_vs_bs_gap__h21

As the main score, held 21 sessions from the filing.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.21 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.18 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 283% / 35% / -42% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.71 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.99% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.05 |
| best-gross half-life | 2 | 20 |
| Sharpe, gross, unsmoothed | 0.05 | -0.21 |
| residual Sharpe after momentum and reversal | 0.21 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.10 |
| rank IC x 100 | -0.10 | -0.01 |
| IC t-stat | -1.71 | -0.21 |
| P&L t-stat, gross, unsmoothed | 0.17 | -0.64 |
| Sharpe, gross, best-net half-life | -0.05 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.20 |
| best-net half-life | 40 | 40 |
| style R² | 0.51 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.12 | **0.21** | -0.19 | 0.03 | 0.08 |
| unsmoothed (h0) | 0.05 | 0.12 | -0.20 | 0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | -0.35 | 0.04 | 0.02 | -0.16 | -0.51 | 0.00 | -0.42 | 0.05 | 0.35 | 0.40 | 0.44 | 0.38 | -0.36 | 0.51 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.05 | -3.76% | 3.70% | 29.4% |
| 2 | -0.67 | 0.12 | -2.05% | 2.17% | 17.2% |
| 5 | -0.58 | 0.08 | -1.37% | 1.31% | 10.4% |
| 10 | -0.47 | 0.04 | -0.96% | 0.80% | 6.3% |
| 20 | -0.39 | -0.00 | -0.80% | 0.55% | 4.3% |
| 40 | -0.36 | -0.05 | -0.78% | 0.43% | 3.4% |
| 60 | -0.37 | -0.09 | -0.84% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.11 | -0.09 | -0.11 | -0.11 | -0.07 | -0.09 | -0.09 | -0.09 | -0.08 | -0.06 | -0.06 | -0.04 | -0.05 | -0.04 | -0.04 | -0.01 | -0.02 | -0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.48 | -1.30 | -0.75 | -1.84 | -0.13 | -0.58 |
| 2013 | 0.04 | -0.06 | -1.05 | 0.13 | -1.31 | -0.72 | -1.20 |
| 2014 | 0.03 | 0.64 | -0.29 | 1.16 | -0.05 | 0.01 | -0.37 |
| 2015 | -0.19 | -0.07 | -0.87 | -0.43 | -1.39 | -0.70 | -0.99 |
| 2016 | -0.22 | 0.81 | 0.06 | -0.02 | -1.12 | 1.97 | 1.65 |
| 2017 | -0.30 | 0.71 | -0.32 | 0.07 | -1.34 | -1.33 | -1.70 |
| 2018 | -0.12 | -0.69 | -1.46 | -0.01 | -1.23 | 0.04 | -0.30 |
| 2019 | -0.18 | 0.06 | -0.78 | -0.02 | -1.12 | 0.12 | -0.17 |
| 2020 | -0.27 | -1.57 | -2.24 | -1.74 | -2.65 | -1.52 | -1.75 |
| 2021 | 0.33 | 1.96 | 1.31 | 2.03 | 1.22 | 1.84 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.12

- Top 1% of name-days: 283% of the gross P&L (35% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.55% against 0.37%).
- Against the market: long side 1.43% a year (Sharpe 0.58), short side -1.08% (Sharpe -0.38; positive = its names lagged the market); long share 406%. Raw: long 9.30%, short -8.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 198% | 0.74% | 0.38 | 0.32 |
| mid | -50% | -0.18% | -0.10 | 0.33 |
| high | -48% | -0.18% | -0.09 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.244% | 65.8% | 2517 |
| PLCE@2004-01-02 | PLCE | 0.244% | 65.6% | 2517 |
| CRMT@2004-01-02 | CRMT | 0.237% | 63.9% | 1222 |
| COUP@2016-10-06 | COUP | -0.209% | -56.3% | 1070 |
| PAY@2005-04-29 |  | -0.173% | -46.7% | 1679 |
| SIG@2004-11-16 | SIG | -0.173% | -46.6% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.168% | 45.2% | 2143 |
| PRGS@2004-01-02 | PRGS | -0.167% | -44.9% | 2517 |
| CPRT@2004-01-02 | CPRT | -0.166% | -44.7% | 2517 |
| CVM@2004-01-02 | CVM | -0.162% | -43.5% | 415 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.03981 | 45.4% | -1.8068% | -48.7% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01958 | 72.5% | -1.4204% | -38.3% |  |
| 2016-01-29 | MU@2004-01-02 | MU | 0.10756 | 11.6% | 1.2459% | 33.6% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.03646 | -24.1% | 0.8775% | 23.7% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | -0.07054 | 11.7% | -0.8264% | -22.3% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.05033 | 14.1% | -0.7076% | -19.1% |  |
| 2016-01-21 | MU@2004-01-02 | MU | 0.08360 | 8.0% | 0.6655% | 17.9% |  |
| 2015-10-08 | ZUMZ@2005-05-06 | ZUMZ | 0.06446 | 10.2% | 0.6575% | 17.7% |  |
| 2016-01-29 | AYI@2004-01-02 | AYI | -0.09840 | 6.7% | -0.6559% | -17.7% |  |
| 2021-07-20 | CRMT@2004-01-02 | CRMT | 0.09729 | 6.5% | 0.6309% | 17.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: 480% of the gross P&L (23% of the absolute contributions); top 10 names: 109%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.25% against 0.20%).
- Against the market: long side 1.24% a year (Sharpe 0.41), short side -1.06% (Sharpe -0.32; positive = its names lagged the market); long share 687%. Raw: long 9.15%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 362% | 0.71% | 0.30 | 0.31 |
| mid | -165% | -0.32% | -0.14 | 0.33 |
| high | -97% | -0.19% | -0.08 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.348% | 178.2% | 839 |
| PLCE@2004-01-02 | PLCE | 0.300% | 153.9% | 834 |
| MU@2004-01-02 | MU | -0.283% | -144.9% | 837 |
| COUP@2016-10-06 | COUP | -0.263% | -134.6% | 358 |
| AVGO@2009-08-06 | AVGO | 0.249% | 127.4% | 587 |
| CRMT@2004-01-02 | CRMT | 0.240% | 123.1% | 313 |
| SIG@2004-11-16 | SIG | -0.224% | -114.8% | 832 |
| ORCL@2004-01-02 | ORCL | 0.212% | 108.6% | 825 |
| BLOX@2012-04-20 | BLOX | -0.183% | -94.0% | 272 |
| HQY@2014-07-31 | HQY | -0.183% | -93.6% | 476 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | PETS@2004-01-23 | PETS | -0.06049 | -26.4% | 1.5952% | 81.8% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.07836 | -19.2% | 1.5083% | 77.4% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.02284 | 45.4% | -1.0366% | -53.2% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.04291 | -24.1% | 1.0327% | 53.0% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | -0.08760 | 11.7% | -1.0263% | -52.6% |  |
| 2015-10-08 | ZUMZ@2005-05-06 | ZUMZ | 0.09190 | 10.2% | 0.9374% | 48.1% |  |
| 2016-01-29 | MU@2004-01-02 | MU | 0.07944 | 11.6% | 0.9202% | 47.2% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.06419 | 14.1% | -0.9025% | -46.3% |  |
| 2016-01-21 | MU@2004-01-02 | MU | 0.10862 | 8.0% | 0.8646% | 44.4% |  |
| 2021-07-16 | CRMT@2004-01-02 | CRMT | 0.10862 | 7.4% | 0.8057% | 41.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.13 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **9,760**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
