# r2_an1_rc_quiet_signed__nonews

Quiet by news only: rating changes without a NEWS / ERN article, moves ignored.

Family AN, catalogue idea AN1; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.29 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.17 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 197% / 23% / -177% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -1.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.12 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.51 | -0.63 |
| residual Sharpe after momentum and reversal | -0.29 | -0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.10 |
| rank IC x 100 | 0.02 | -0.01 |
| IC t-stat | 0.17 | -0.11 |
| P&L t-stat, gross, unsmoothed | -0.75 | -0.98 |
| Sharpe, gross, best-net half-life | -0.21 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.40 |
| best-net half-life | 40 | 40 |
| style R² | 0.37 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.20 | **-0.29** | 0.16 | -0.02 | 0.12 |
| unsmoothed (h0) | -0.51 | -0.51 | 0.08 | -0.15 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.02 | 0.22 | 0.16 | 0.02 | -0.13 | 0.40 | 0.07 | 0.03 | 0.03 | -0.24 | -0.20 | -0.30 | -0.16 | 0.19 | 0.37 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | -0.51 | -5.38% | 3.20% | 25.4% |
| 2 | -1.51 | -0.84 | -5.14% | 2.03% | 16.1% |
| 5 | -1.29 | -0.71 | -3.81% | 1.48% | 11.7% |
| 10 | -0.90 | -0.39 | -2.35% | 1.07% | 8.5% |
| 20 | -0.62 | -0.20 | -1.47% | 0.75% | 6.0% |
| 40 | -0.58 | -0.21 | -1.26% | 0.55% | 4.3% |
| 60 | -0.59 | -0.24 | -1.25% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.06 | -0.01 | -0.13 | -0.16 | -0.14 | -0.17 | -0.14 | -0.11 | -0.11 | -0.12 | -0.08 | -0.13 | -0.06 | 0.04 | -0.08 | -0.05 | -0.03 | 0.07 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.01 | 0.54 | 0.15 | 0.52 | -0.38 | 0.57 | 0.23 |
| 2023 | 0.05 | -1.10 | -1.56 | -1.57 | -2.49 | -1.20 | -1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.20

- Top 1% of name-days: 197% of the gross P&L (23% of the absolute contributions); top 10 names: -177%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.38% against -0.47%).
- Against the market: long side 0.73% a year (Sharpe 0.41), short side -1.25% (Sharpe -0.65; positive = its names lagged the market); long share -140%. Raw: long 1.66%, short -2.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | -0.30% | -0.29 | 0.16 |
| mid | 199% | -0.93% | -0.61 | 0.34 |
| high | -163% | 0.76% | 0.48 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FGEN@2014-11-14 | FGEN | -0.268% | 57.5% | 376 |
| OLPX@2021-09-30 | OLPX | 0.230% | -49.3% | 81 |
| FTI@2004-01-02 | FTI | 0.222% | -47.7% | 501 |
| SILK@2019-04-04 | SILK | 0.218% | -46.8% | 501 |
| GPS@2004-01-02 | GPS | 0.217% | -46.7% | 501 |
| SEDG@2015-03-26 | SEDG | 0.197% | -42.3% | 501 |
| W@2014-10-02 | W | 0.196% | -42.2% | 501 |
| LYFT@2019-03-29 | LYFT | -0.185% | 39.7% | 501 |
| KBH@2004-01-02 | KBH | -0.183% | 39.3% | 501 |
| CVNA@2017-04-28 | CVNA | 0.179% | -38.5% | 481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00533 | -83.1% | -0.4432% | 47.9% | yes |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | -0.00755 | -56.7% | 0.4283% | -46.3% |  |
| 2022-03-18 | STNE@2018-10-25 | STNE | -0.00729 | 42.0% | -0.3063% | 33.1% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | -0.00509 | -49.0% | 0.2495% | -27.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00283 | 79.2% | 0.2240% | -24.2% |  |
| 2023-08-28 | NVCR@2015-10-02 | NVCR | 0.00595 | -37.5% | -0.2233% | 24.1% |  |
| 2023-11-17 | GPS@2004-01-02 | GPS | 0.00716 | 30.6% | 0.2188% | -23.7% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00343 | -61.5% | 0.2107% | -22.8% |  |
| 2023-05-12 | FSLR@2006-11-17 | FSLR | -0.00771 | 26.5% | -0.2042% | 22.1% |  |
| 2022-09-16 | VERV@2021-06-17 | VERV | 0.01671 | -11.9% | -0.1990% | 21.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.51

- Top 1% of name-days: 167% of the gross P&L (11% of the absolute contributions); top 10 names: 86%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.91% against -1.93%).
- Against the market: long side 0.54% a year (Sharpe 0.19), short side -2.43% (Sharpe -0.78; positive = its names lagged the market); long share -29%. Raw: long 1.46%, short -3.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | -1.74% | -0.85 | 0.15 |
| mid | 81% | -1.57% | -0.59 | 0.34 |
| high | -71% | 1.38% | 0.52 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FL@2004-01-02 | FL | -0.550% | 28.5% | 192 |
| OKTA@2017-04-07 | OKTA | 0.511% | -26.5% | 168 |
| CVNA@2017-04-28 | CVNA | 0.501% | -25.9% | 102 |
| PING@2019-09-19 | PING | -0.453% | 23.4% | 22 |
| SHLS@2021-01-27 | SHLS | -0.436% | 22.6% | 178 |
| FGEN@2014-11-14 | FGEN | -0.431% | 22.3% | 58 |
| LPSN@2004-01-02 | LPSN | -0.415% | 21.5% | 21 |
| IPOE@2020-11-30 | SOFI | -0.392% | 20.3% | 42 |
| ALB@2004-01-02 | ALB | 0.352% | -18.2% | 142 |
| EBS@2006-11-15 | EBS | -0.342% | 17.7% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.01060 | -83.1% | -0.8806% | 22.9% | yes |
| 2022-08-03 | PING@2019-09-19 | PING | -0.01444 | 60.7% | -0.8767% | 22.8% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | 0.01074 | -60.9% | -0.6536% | 17.0% |  |
| 2022-02-24 | SJI@2004-01-02 | SJI | -0.01562 | 39.9% | -0.6225% | 16.2% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00919 | -61.5% | 0.5648% | -14.7% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00971 | -57.7% | -0.5604% | 14.6% |  |
| 2023-11-07 | DDOG@2019-09-19 | DDOG | -0.01775 | 28.5% | -0.5055% | 13.2% |  |
| 2023-08-10 | KORS@2011-12-15 | CPRI | -0.00893 | 55.7% | -0.4978% | 13.0% |  |
| 2022-11-21 | SHC@2020-11-20 | SHC | -0.01512 | 32.9% | -0.4973% | 13.0% |  |
| 2023-08-28 | NVCR@2015-10-02 | NVCR | 0.01136 | -37.5% | -0.4262% | 11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.05 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **6,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
