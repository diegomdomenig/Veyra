# r2_lc11_passenger_rev__anysign

[D], minus the passenger's own move whatever its sign.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.09 / -0.41 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.03 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 599% / 26% / 70% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0050 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / -0.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.18 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.37 | -0.34 |
| residual Sharpe after momentum and reversal | -0.09 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.03 | 0.18 |
| rank IC x 100 | -0.11 | -0.23 |
| IC t-stat | -0.48 | -1.38 |
| P&L t-stat, gross, unsmoothed | -1.17 | -1.12 |
| Sharpe, gross, best-net half-life | -0.02 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.02 | **-0.09** | -0.04 | 0.08 | 0.02 |
| unsmoothed (h0) | -0.37 | -0.41 | 0.05 | 0.06 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.13 | -0.02 | -0.01 | -0.00 | 0.02 | -0.06 | -0.07 | -0.03 | -0.03 | 0.03 | 0.05 | 0.07 | 0.03 | -0.02 | 0.03 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.43 | -0.37 | -23.89% | 21.08% | 167.3% |
| 2 | -2.05 | -0.22 | -8.50% | 7.32% | 58.1% |
| 5 | -1.34 | -0.15 | -4.50% | 3.74% | 29.7% |
| 10 | -0.92 | -0.08 | -2.72% | 2.23% | 17.7% |
| 20 | -0.64 | -0.03 | -1.72% | 1.39% | 11.0% |
| 40 | -0.48 | -0.02 | -1.24% | 0.94% | 7.5% |
| 60 | -0.43 | -0.02 | -1.11% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.21 | -0.23 | -0.24 | 0.18 | -0.20 | 0.07 | -0.28 | 0.49 | 0.00 | -0.05 | 0.11 | -0.25 | 0.16 | 0.06 | -0.02 | 0.19 | -0.16 | 0.07 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | -1.16 | -1.68 | -1.66 | -4.81 | -0.99 | -1.42 |
| 2013 | -1.48 | 0.16 | -0.50 | -2.07 | -6.02 | 0.36 | -0.25 |
| 2014 | 0.15 | 1.23 | 0.36 | 0.06 | -4.29 | 0.98 | 0.21 |
| 2015 | -0.14 | -1.78 | -2.36 | -0.48 | -3.60 | -1.91 | -2.42 |
| 2016 | 0.49 | 0.05 | -0.60 | 0.55 | -3.40 | 0.07 | -0.52 |
| 2017 | 1.15 | 1.49 | 0.75 | 0.36 | -3.30 | 0.78 | 0.13 |
| 2018 | -0.48 | 0.67 | -0.08 | 1.09 | -2.65 | 0.85 | 0.16 |
| 2019 | -1.29 | 0.15 | -0.48 | -1.02 | -4.36 | 0.51 | -0.05 |
| 2020 | -1.11 | -0.88 | -1.30 | -0.87 | -2.77 | -0.91 | -1.31 |
| 2021 | 0.81 | 0.48 | 0.24 | 0.40 | -1.81 | 0.44 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.02

- Top 1% of name-days: 599% of the gross P&L (26% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.08% against -0.05%).
- Against the market: long side -0.05% a year (Sharpe -0.02), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 80%. Raw: long 7.79%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 357% | -0.17% | -0.17 | 0.18 |
| mid | 731% | -0.35% | -0.27 | 0.25 |
| high | -988% | 0.47% | 0.19 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | 0.654% | -1365.2% | 251 |
| APHA@2018-11-02 |  | -0.407% | 849.7% | 143 |
| AVII@2004-01-02 | SRPT | -0.351% | 731.8% | 2327 |
| APPY@2007-08-28 | RIOT | 0.330% | -689.9% | 439 |
| MRNA@2018-12-07 | MRNA | -0.153% | 319.4% | 524 |
| FDX@2004-01-02 | FDX | -0.104% | 218.0% | 2517 |
| MGG@2004-01-02 | MGM | -0.095% | 198.4% | 2517 |
| CGC@2018-05-24 | CGC | 0.094% | -196.0% | 652 |
| GPRO@2014-06-26 | GPRO | -0.093% | 194.4% | 1244 |
| RCL@2004-01-02 | RCL | 0.092% | -191.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-05 | MARA@2014-07-28 | MARA | 0.09511 | 23.4% | 2.2287% | -465.8% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.05641 | 31.8% | 1.7962% | -375.4% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | 0.06835 | 24.8% | 1.6950% | -354.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01974 | 68.6% | -1.3546% | 283.1% |  |
| 2012-10-04 | AVII@2004-01-02 | SRPT | 0.08606 | -15.6% | -1.3427% | 280.6% |  |
| 2021-01-05 | APPY@2007-08-28 | RIOT | 0.09516 | 11.7% | 1.1144% | -232.9% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.05194 | 21.1% | -1.0959% | 229.1% |  |
| 2021-01-07 | APPY@2007-08-28 | RIOT | 0.05645 | 17.8% | 1.0071% | -210.5% |  |
| 2015-09-02 | SCMP@2007-08-02 | SCMP | 0.12711 | 7.0% | 0.8896% | -185.9% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.02339 | -35.8% | 0.8377% | -175.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.37

- Top 1% of name-days: 86% of the gross P&L (55% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -2.32% against -2.57%).
- Against the market: long side -1.57% a year (Sharpe -0.29), short side -0.98% (Sharpe -0.17; positive = its names lagged the market); long share 62%. Raw: long 6.10%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.34% | -0.11 | 0.22 |
| mid | 106% | -2.72% | -0.62 | 0.25 |
| high | -19% | 0.49% | 0.09 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AA@2016-11-01 | AA | 0.403% | -15.6% | 960 |
| BAC@2004-01-02 | BAC | 0.391% | -15.2% | 2394 |
| AMD@2004-01-02 | AMD | 0.360% | -14.0% | 1431 |
| IHP@2004-01-02 | DIN | -0.351% | 13.6% | 2394 |
| MLNX@2007-02-08 |  | -0.309% | 12.0% | 2015 |
| MSFT@2004-01-02 | MSFT | 0.284% | -11.0% | 2394 |
| PBYI@2012-10-19 | PBYI | -0.281% | 10.9% | 1850 |
| WYNN@2004-01-02 | WYNN | -0.280% | 10.9% | 2394 |
| FCEL@2004-01-02 | FCEL | 0.273% | -10.6% | 254 |
| NTLA@2016-05-06 | NTLA | -0.270% | 10.5% | 960 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-16 | AA@2016-11-01 | AA | -0.34914 | -11.9% | 4.1523% | -16.2% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.07529 | 52.1% | -3.9237% | 15.3% |  |
| 2020-04-27 | WYNN@2004-01-02 | WYNN | -0.34913 | 8.0% | -2.8072% | 10.9% |  |
| 2020-10-09 | NTLA@2016-05-06 | NTLA | -0.18224 | 14.7% | -2.6772% | 10.4% |  |
| 2021-01-05 | MARA@2014-07-28 | MARA | 0.11314 | 23.4% | 2.6512% | -10.3% |  |
| 2021-03-19 | WSM@2004-01-02 | WSM | 0.31471 | 8.2% | 2.5847% | -10.1% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | -0.05826 | 39.2% | -2.2810% | 8.9% |  |
| 2021-08-16 | TRNE@2019-05-03 | DM | 0.30665 | -6.9% | -2.1249% | 8.3% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.05874 | -36.0% | -2.1136% | 8.2% |  |
| 2019-02-27 | ISIS@2004-01-02 | IONS | -0.13805 | 15.1% | -2.0880% | 8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.00 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **14,086**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
