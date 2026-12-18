# r2_ea1_surp_firmz__ed30

EA1 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): main score on records last edited within 30 days of the release.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -193% / 14% / -36% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 2.72 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.03 | 0.01 |
| residual Sharpe after momentum and reversal | 0.27 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.30 |
| rank IC x 100 | 0.16 | 0.21 |
| IC t-stat | 2.72 | 3.05 |
| P&L t-stat, gross, unsmoothed | -0.08 | 0.02 |
| Sharpe, gross, best-net half-life | 0.31 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.27** | 0.13 | -0.04 | 0.13 |
| unsmoothed (h0) | -0.03 | -0.07 | 0.09 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | -0.12 | 0.03 | 0.01 | -0.06 | 0.29 | 0.09 | 0.07 | 0.15 | -0.17 | -0.15 | 0.04 | -0.06 | 0.08 | 0.17 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | -0.03 | -2.21% | 1.93% | 15.3% |
| 2 | -1.13 | -0.21 | -1.82% | 1.24% | 9.9% |
| 5 | -0.94 | -0.22 | -1.41% | 0.85% | 6.7% |
| 10 | -0.65 | -0.08 | -0.96% | 0.60% | 4.8% |
| 20 | -0.37 | 0.09 | -0.57% | 0.47% | 3.7% |
| 40 | -0.14 | 0.25 | -0.22% | 0.39% | 3.1% |
| 60 | -0.05 | 0.31 | -0.08% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.15 | 0.15 | 0.15 | 0.17 | 0.17 | 0.17 | 0.19 | 0.20 | 0.22 | 0.22 | 0.19 | 0.18 | 0.17 | 0.19 | 0.16 | 0.17 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | -0.98 | -1.29 | -2.26 | -3.01 | -0.98 | -1.29 |
| 2013 | -0.01 | 0.33 | -0.03 | 2.06 | 1.05 | 0.33 | -0.03 |
| 2014 | 0.00 | 0.28 | -0.11 | -0.46 | -1.51 | 0.28 | -0.11 |
| 2015 | 0.55 | 1.37 | 0.99 | 2.25 | 1.09 | 1.37 | 0.99 |
| 2016 | 0.15 | -1.36 | -1.74 | -0.89 | -2.38 | -1.36 | -1.74 |
| 2017 | 0.33 | 1.04 | 0.64 | 1.01 | -0.59 | 1.04 | 0.64 |
| 2018 | 0.18 | 1.27 | 0.84 | -1.05 | -2.52 | 1.27 | 0.84 |
| 2019 | -0.20 | -1.89 | -2.30 | -2.62 | -4.04 | -1.89 | -2.30 |
| 2020 | 0.02 | -0.15 | -0.50 | -1.82 | -2.88 | -0.15 | -0.50 |
| 2021 | 0.66 | 2.78 | 2.47 | 2.42 | 1.08 | 2.78 | 2.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -193% of the gross P&L (14% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.53% against 0.52%).
- Against the market: long side 0.58% a year (Sharpe 0.52), short side -0.09% (Sharpe -0.07; positive = its names lagged the market); long share 117%. Raw: long 8.05%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.19% | 0.19 | 0.36 |
| mid | 46% | 0.24% | 0.21 | 0.33 |
| high | 17% | 0.09% | 0.11 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NITE@2004-01-02 | KCG | -0.132% | -25.5% | 32 |
| STMP@2004-01-02 |  | 0.083% | 16.1% | 2332 |
| RCPT@2013-05-09 |  | -0.071% | -13.7% | 330 |
| CWEI@2004-01-02 |  | -0.059% | -11.3% | 1197 |
| ACAD@2004-05-27 | ACAD | -0.052% | -10.0% | 2218 |
| FSL@2011-05-26 |  | 0.049% | 9.4% | 868 |
| GHL@2004-05-06 | GHL | -0.047% | -9.1% | 2106 |
| TIBX@2004-01-02 |  | -0.046% | -9.0% | 617 |
| AMBA@2012-10-10 | AMBA | 0.045% | 8.6% | 2078 |
| PJC@2004-01-02 | PIPR | 0.043% | 8.2% | 2375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.01466 | -62.8% | -0.9208% | -17.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.01181 | 57.0% | 0.6729% | 13.0% |  |
| 2012-08-01 | NITE@2004-01-02 | KCG | 0.01825 | -32.8% | -0.5988% | -11.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00381 | 87.0% | -0.3315% | -6.4% |  |
| 2012-07-20 | TIBX@2004-01-02 | TIBX | 0.09830 | -3.4% | -0.3307% | -6.4% |  |
| 2012-07-20 | CLB@2004-01-02 | CLB | -0.08145 | -4.0% | 0.3266% | 6.3% |  |
| 2012-07-20 | CY@2004-01-02 | CY | -0.04707 | -6.7% | 0.3168% | 6.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00135 | 230.9% | 0.3113% | 6.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00303 | 95.9% | 0.2910% | 5.6% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.00940 | 30.1% | -0.2832% | -5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: 1329% of the gross P&L (15% of the absolute contributions); top 10 names: 160%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against -0.05%).
- Against the market: long side 1.36% a year (Sharpe 0.81), short side -1.43% (Sharpe -0.82; positive = its names lagged the market); long share -1968%. Raw: long 8.84%, short -8.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 200% | -0.10% | -0.08 | 0.35 |
| mid | 752% | -0.38% | -0.30 | 0.33 |
| high | -852% | 0.43% | 0.44 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | 0.109% | -216.3% | 252 |
| AZZ@2004-01-02 | AZZ | -0.100% | 198.2% | 1308 |
| SIG@2004-11-16 | SIG | 0.086% | -170.5% | 1341 |
| FUL@2004-01-02 | FUL | 0.082% | -162.4% | 1133 |
| NITE@2004-01-02 | KCG | -0.075% | 148.1% | 32 |
| SHFL@2004-01-02 | SHFL | 0.063% | -124.5% | 179 |
| ACAD@2004-05-27 | ACAD | -0.063% | 124.4% | 1377 |
| FINL@2004-01-02 | FINL | -0.062% | 122.0% | 763 |
| TSRO@2012-06-28 | TSRO | -0.061% | 121.3% | 714 |
| TIBX@2004-01-02 | TIBX | -0.060% | 119.3% | 281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | CSIQ@2006-11-09 | CSIQ | 0.03122 | 20.6% | 0.6434% | -127.7% |  |
| 2013-07-16 | SHFL@2004-01-02 | SHFL | 0.02318 | 22.0% | 0.5094% | -101.1% |  |
| 2012-10-22 | CAE@2004-01-02 | CASC | -0.02734 | 18.0% | -0.4908% | 97.4% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00630 | -62.8% | -0.3955% | 78.5% |  |
| 2013-01-22 | RIMM@2004-01-02 | RIMM | 0.02819 | 13.0% | 0.3666% | -72.8% |  |
| 2014-01-21 | RI@2004-01-02 | RT | -0.04236 | -8.3% | 0.3512% | -69.7% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00872 | 40.2% | 0.3506% | -69.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00521 | 64.4% | -0.3356% | 66.6% |  |
| 2013-01-14 | RIMM@2004-01-02 | RIMM | 0.03238 | 10.3% | 0.3319% | -65.9% |  |
| 2012-07-20 | TIBX@2004-01-02 | TIBX | 0.09830 | -3.4% | -0.3307% | 65.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.11 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **13,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
