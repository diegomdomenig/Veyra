# r2_an1_rc_quiet_signed__h10

As main, DECAY over 10 sessions.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -111% / 19% / -45% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.51 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.22 | 0.32 |
| residual Sharpe after momentum and reversal | 0.18 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.52 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 1.19 | 1.76 |
| P&L t-stat, gross, unsmoothed | 0.64 | 1.01 |
| Sharpe, gross, best-net half-life | 0.37 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.37 | **0.18** | 0.08 | 0.06 | 0.07 |
| unsmoothed (h0) | 0.22 | 0.25 | 0.11 | -0.11 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.06 | -0.00 | 0.03 | 0.06 | -0.02 | 0.22 | -0.17 | 0.07 | -0.02 | -0.14 | -0.06 | -0.03 | -0.01 | 0.08 | 0.11 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.22 | -5.37% | 6.11% | 48.5% |
| 2 | -0.88 | 0.10 | -3.18% | 3.29% | 26.1% |
| 5 | -0.76 | 0.06 | -2.18% | 2.10% | 16.7% |
| 10 | -0.61 | 0.09 | -1.42% | 1.38% | 11.0% |
| 20 | -0.39 | 0.20 | -0.75% | 0.89% | 7.0% |
| 40 | -0.21 | 0.30 | -0.35% | 0.60% | 4.8% |
| 60 | -0.10 | 0.37 | -0.16% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.07 | 0.06 | 0.01 | 0.06 | 0.09 | 0.03 | 0.09 | 0.08 | 0.08 | 0.07 | 0.02 | -0.04 | -0.06 | -0.05 | -0.01 | 0.00 | 0.01 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.73 | 0.15 | 1.05 | -0.59 | 0.73 | 0.15 |
| 2013 | 0.19 | 2.04 | 1.49 | 2.20 | 0.43 | 2.04 | 1.49 |
| 2014 | -0.03 | 1.85 | 1.35 | 0.22 | -1.62 | 1.85 | 1.35 |
| 2015 | 0.16 | 1.24 | 0.73 | 0.87 | -0.74 | 1.24 | 0.73 |
| 2016 | -0.03 | -1.60 | -2.02 | 0.28 | -1.30 | -1.60 | -2.02 |
| 2017 | -0.01 | 1.78 | 1.24 | 1.05 | -0.49 | 1.78 | 1.24 |
| 2018 | -0.00 | -1.18 | -1.70 | -0.57 | -2.16 | -1.18 | -1.70 |
| 2019 | 0.09 | 0.42 | -0.10 | -0.65 | -1.94 | 0.42 | -0.10 |
| 2020 | -0.00 | -1.37 | -1.74 | -1.06 | -1.95 | -1.37 | -1.74 |
| 2021 | -0.05 | 1.57 | 1.16 | 0.31 | -0.99 | 1.57 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.37

- Top 1% of name-days: -111% of the gross P&L (19% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.56% against 0.59%).
- Against the market: long side 0.31% a year (Sharpe 0.21), short side 0.27% (Sharpe 0.17; positive = its names lagged the market); long share 53%. Raw: long 8.18%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.37% | 0.52 | 0.17 |
| mid | 17% | 0.10% | 0.09 | 0.33 |
| high | 20% | 0.12% | 0.10 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRY@2018-07-26 | BRY | -0.080% | -13.5% | 37 |
| RRC@2004-01-02 | RRC | -0.066% | -11.1% | 2303 |
| HP@2004-01-02 | HP | -0.065% | -11.0% | 2517 |
| AG@2010-12-15 | AG | -0.065% | -10.9% | 1447 |
| NVAX@2004-01-02 | NVAX | 0.065% | 10.9% | 453 |
| SWN@2004-01-02 | SWN | -0.064% | -10.8% | 1697 |
| SM@2004-01-02 | SM | 0.063% | 10.7% | 2305 |
| AR@2013-10-10 | AR | 0.063% | 10.5% | 1102 |
| DTIL@2019-03-28 | DTIL | -0.059% | -9.9% | 440 |
| TNK@2007-12-13 | TNK | -0.056% | -9.5% | 733 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-05 | NBR@2004-01-02 | NBR | 0.03319 | 13.0% | 0.4314% | 7.3% |  |
| 2020-08-13 | NBR@2004-01-02 | NBR | 0.02182 | -16.7% | -0.3648% | -6.1% |  |
| 2021-02-18 | SM@2004-01-02 | SM | 0.01593 | -21.1% | -0.3355% | -5.6% |  |
| 2021-07-06 | MFS@2016-03-04 | WBT | -0.04223 | 7.9% | -0.3352% | -5.6% |  |
| 2013-07-09 | YELL@2004-01-02 | YRCW | 0.02320 | 13.7% | 0.3177% | 5.3% |  |
| 2021-07-13 | MFS@2016-03-04 | WBT | -0.04034 | -6.7% | 0.2687% | 4.5% |  |
| 2021-02-22 | SM@2004-01-02 | SM | 0.01379 | 18.4% | 0.2534% | 4.3% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | -0.00748 | -33.5% | 0.2507% | 4.2% |  |
| 2012-06-11 | FIO@2011-06-09 | FIO | 0.03183 | -7.8% | -0.2483% | -4.2% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00502 | 48.9% | -0.2456% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -70% of the gross P&L (13% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.22% against 0.99%).
- Against the market: long side 1.16% a year (Sharpe 0.31), short side -0.17% (Sharpe -0.05; positive = its names lagged the market); long share 118%. Raw: long 9.05%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.75% | 0.31 | 0.15 |
| mid | 17% | 0.17% | 0.05 | 0.32 |
| high | 7% | 0.07% | 0.02 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTSC@2004-01-02 | MTSC | -0.216% | -21.7% | 10 |
| WXS@2005-02-16 | WEX | 0.195% | 19.7% | 200 |
| ATW@2004-01-02 | ATW | 0.179% | 18.0% | 342 |
| WLL@2004-01-02 | WLL | 0.173% | 17.4% | 400 |
| Z@2011-07-20 | Z | 0.171% | 17.2% | 238 |
| RRC@2004-01-02 | RRC | -0.169% | -17.0% | 517 |
| KBH@2004-01-02 | KBH | -0.167% | -16.8% | 496 |
| CREE@2004-01-02 | CREE | -0.166% | -16.7% | 363 |
| SLAB@2004-01-02 | SLAB | -0.162% | -16.3% | 74 |
| EQT@2004-01-02 | EQT | -0.159% | -15.9% | 219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01257 | 130.4% | -1.6393% | -16.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.02478 | -59.5% | -1.4750% | -14.9% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.02595 | 46.6% | 1.2101% | 12.2% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01857 | 59.3% | -1.1014% | -11.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00917 | 112.4% | 1.0307% | 10.4% |  |
| 2020-03-12 | MTSC@2004-01-02 | MTSC | 0.05025 | -19.4% | -0.9732% | -9.8% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01801 | -53.9% | -0.9700% | -9.8% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.01664 | 57.4% | -0.9558% | -9.6% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02676 | 35.4% | -0.9474% | -9.5% |  |
| 2020-03-16 | KBH@2004-01-02 | KBH | 0.03096 | -30.2% | -0.9355% | -9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.07 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **86,921**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
