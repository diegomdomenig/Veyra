# dx_analyst_down_drift

Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; linear decay over h sessions [h=10, rank].

Family D, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2427% / 32% / -2% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.08 | **0.01** | 0.12 | -0.02 | 0.05 |
| unsmoothed (h0) | 0.08 | 0.01 | 0.12 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.02 | 0.20 | -0.08 | 0.12 | -0.14 | 0.45 | -0.17 | 0.33 | -0.12 | -0.27 | -0.27 | -0.23 | -0.23 | 0.22 | 0.37 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.08 | -2.97% | 2.90% | 23.0% |
| 2 | -1.05 | -0.04 | -2.26% | 1.94% | 15.4% |
| 5 | -0.97 | -0.09 | -1.85% | 1.43% | 11.4% |
| 10 | -0.92 | -0.18 | -1.60% | 1.03% | 8.2% |
| 20 | -0.81 | -0.21 | -1.31% | 0.72% | 5.7% |
| 40 | -0.66 | -0.17 | -1.04% | 0.53% | 4.2% |
| 60 | -0.55 | -0.11 | -0.89% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.03 | -0.04 | -0.00 | -0.03 | 0.03 | 0.07 | 0.03 | 0.07 | 0.06 | 0.08 | 0.06 | 0.04 | 0.10 | 0.10 | 0.07 | -0.02 | 0.06 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | 0.40 | -1.21 | 0.40 | -1.21 | -0.84 | -1.43 |
| 2013 | 0.18 | 3.76 | 1.87 | 3.76 | 1.87 | 1.59 | 0.99 |
| 2014 | 0.41 | 1.39 | -0.11 | 1.39 | -0.11 | 1.17 | 0.69 |
| 2015 | -0.65 | 1.13 | -0.27 | 1.13 | -0.27 | 1.20 | 0.80 |
| 2016 | -0.47 | -0.33 | -1.74 | -0.33 | -1.74 | -1.35 | -1.69 |
| 2017 | 0.50 | 0.24 | -1.26 | 0.24 | -1.26 | 0.54 | 0.05 |
| 2018 | -0.17 | -0.74 | -2.14 | -0.74 | -2.14 | -2.87 | -3.37 |
| 2019 | 0.15 | -0.06 | -1.57 | -0.06 | -1.57 | -0.24 | -0.78 |
| 2020 | 0.04 | -2.10 | -2.93 | -2.10 | -2.93 | -0.67 | -1.02 |
| 2021 | -0.07 | -0.05 | -1.17 | -0.05 | -1.17 | 1.06 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.08

- Top 1% of name-days: -2427% of the gross P&L (32% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.22% against 0.18%).
- Against the market: long side -0.14% a year (Sharpe -0.09), short side 0.32% (Sharpe 0.12; positive = its names lagged the market); long share -76%. Raw: long 7.74%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 148% | 0.27% | 0.21 | 0.20 |
| mid | 181% | 0.33% | 0.22 | 0.30 |
| high | -228% | -0.42% | -0.23 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.094% | -51.9% | 2517 |
| HAL@2004-01-02 | HAL | 0.092% | 50.4% | 2517 |
| LACO@2004-01-02 | GDEN | 0.091% | 50.0% | 583 |
| MGNX@2013-10-10 | MGNX | -0.076% | -41.6% | 1742 |
| EQT@2004-01-02 | EQT | -0.075% | -41.2% | 2517 |
| FCX@2004-01-02 | FCX | -0.074% | -40.5% | 2497 |
| IPOA@2017-09-29 | SPCE | 0.067% | 36.8% | 545 |
| WXS@2005-02-16 | WEX | 0.064% | 35.4% | 2517 |
| MRVL@2004-01-02 | MRVL | 0.064% | 35.1% | 2517 |
| RF@2004-01-02 | RF | -0.064% | -35.1% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00747 | 108.3% | -0.8093% | -44.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00555 | 130.4% | -0.7237% | -39.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00632 | 83.4% | -0.5269% | -29.0% |  |
| 2020-11-09 | FANG@2012-10-12 | FANG | -0.01451 | 31.0% | -0.4494% | -24.7% |  |
| 2020-11-09 | CNK@2007-04-24 | CNK | -0.00980 | 45.2% | -0.4428% | -24.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00443 | 99.8% | -0.4425% | -24.4% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00733 | 59.3% | -0.4347% | -23.9% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | -0.00969 | -40.8% | 0.3952% | 21.8% |  |
| 2018-08-09 | ELF@2016-09-22 | ELF | -0.01144 | -33.9% | 0.3884% | 21.4% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00675 | 57.4% | -0.3874% | -21.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.13 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **88,412**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
