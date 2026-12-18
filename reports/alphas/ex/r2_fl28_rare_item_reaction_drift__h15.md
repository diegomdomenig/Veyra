# r2_fl28_rare_item_reaction_drift__h15

FL28 rare-item reaction drift: sum over non-earnings 8-Ks of (u - 0.5) x z0, u the rank of the filing's item surprisal for the firm (rate = its sessions with the item over 756 sessions plus the universe's rate, over 4 years) among the prior 231 sessions' filings, z0 the industry-adjusted day-0 reaction over its 63-session sigma, clipped at 3; held sessions t0+1 .. t0+15.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 17% / -10% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.74 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.46 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.50 |
| residual Sharpe after momentum and reversal | 0.66 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.56 |
| rank IC x 100 | 0.09 | 0.06 |
| IC t-stat | 1.25 | 0.94 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.55 |
| Sharpe, gross, best-net half-life | -0.01 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.79 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.66** | -0.01 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.55 | 0.66 | -0.01 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.00 | 0.01 | -0.05 | -0.05 | -0.01 | 0.05 | -0.02 | -0.01 | 0.02 | 0.02 | 0.02 | 0.02 | -0.02 | 0.01 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 0.55 | -2.05% | 2.45% | 19.4% |
| 2 | -1.39 | 0.40 | -1.61% | 1.81% | 14.4% |
| 5 | -1.28 | 0.29 | -1.42% | 1.49% | 11.9% |
| 10 | -1.08 | 0.26 | -1.15% | 1.18% | 9.3% |
| 20 | -0.88 | 0.19 | -0.92% | 0.87% | 6.9% |
| 40 | -0.79 | 0.06 | -0.85% | 0.66% | 5.2% |
| 60 | -0.75 | -0.01 | -0.82% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.03 | 0.06 | -0.01 | -0.01 | -0.03 | -0.05 | -0.00 | -0.02 | -0.01 | -0.02 | -0.02 | 0.03 | 0.11 | 0.09 | 0.05 | 0.08 | 0.15 | 0.13 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.81 | -3.39 | -0.81 | -3.39 | -2.33 | -3.21 |
| 2013 | 0.05 | -0.23 | -3.15 | -0.23 | -3.15 | 0.67 | -0.27 |
| 2014 | 0.23 | 0.53 | -2.32 | 0.53 | -2.32 | 0.89 | 0.05 |
| 2015 | -0.25 | -0.62 | -3.04 | -0.62 | -3.04 | -0.94 | -1.77 |
| 2016 | 0.14 | 1.70 | -0.62 | 1.70 | -0.62 | -0.10 | -0.85 |
| 2017 | 0.22 | 1.53 | -1.06 | 1.53 | -1.06 | 0.46 | -0.32 |
| 2018 | -0.16 | 2.27 | 0.08 | 2.27 | 0.08 | 0.82 | 0.01 |
| 2019 | 0.44 | 0.75 | -1.48 | 0.75 | -1.48 | -0.92 | -1.65 |
| 2020 | 0.29 | 0.30 | -1.35 | 0.30 | -1.35 | 0.66 | 0.13 |
| 2021 | 0.07 | -0.02 | -2.11 | -0.02 | -2.11 | 0.21 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: 48% of the gross P&L (17% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.70% against 0.65%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 0.63% (Sharpe 0.60; positive = its names lagged the market); long share 1%. Raw: long 7.86%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.04% | 0.05 | 0.30 |
| mid | 80% | 0.52% | 0.64 | 0.32 |
| high | 13% | 0.09% | 0.12 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRN@2004-01-02 | TRN | 0.048% | 7.5% | 2517 |
| END@2004-06-15 | END | -0.042% | -6.6% | 291 |
| ADS@2004-01-02 | ADS | -0.042% | -6.5% | 2517 |
| CADE@2017-04-13 | CADE | 0.038% | 5.9% | 775 |
| HOC@2004-01-02 | HFC | -0.038% | -5.9% | 2517 |
| BBG@2004-12-10 | HPR | 0.037% | 5.7% | 1364 |
| CWEI@2004-01-02 |  | 0.037% | 5.7% | 1340 |
| FSLR@2006-11-17 | FSLR | -0.035% | -5.5% | 2517 |
| THRX@2004-10-05 | INVA | -0.035% | -5.4% | 2517 |
| TDSC@2004-01-02 | DDD | -0.035% | -5.4% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00158 | 172.2% | -0.2714% | -4.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00115 | 230.9% | 0.2649% | 4.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00145 | 130.4% | -0.1894% | -2.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00190 | 92.6% | -0.1759% | -2.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00182 | 87.7% | -0.1600% | -2.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00196 | -81.2% | 0.1593% | 2.5% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00152 | 103.9% | -0.1574% | -2.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00155 | 96.0% | -0.1483% | -2.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00163 | -85.4% | -0.1389% | -2.2% | yes |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00197 | -69.4% | -0.1365% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.06 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **22,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
