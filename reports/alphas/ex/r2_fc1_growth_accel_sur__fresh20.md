# r2_fc1_growth_accel_sur__fresh20

The main score in the first 20 sessions after the release only (names outside at 0).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.19 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.19 |
| residual Sharpe after momentum and reversal | 0.28 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.25 |
| rank IC x 100 | 0.16 | 0.16 |
| IC t-stat | 2.95 | 2.82 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.59 |
| Sharpe, gross, best-net half-life | 0.44 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.28** | 0.26 | -0.01 | 0.41 |
| unsmoothed (h0) | 0.29 | 0.25 | 0.11 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.12 | 0.07 | -0.02 | 0.00 | -0.07 | 0.59 | -0.02 | 0.07 | 0.18 | -0.18 | -0.19 | -0.12 | -0.07 | 0.16 | 0.42 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.29 | -2.98% | 3.56% | 28.3% |
| 2 | -0.88 | 0.15 | -2.06% | 2.17% | 17.2% |
| 5 | -0.77 | 0.15 | -1.32% | 1.33% | 10.6% |
| 10 | -0.52 | 0.23 | -0.75% | 0.83% | 6.6% |
| 20 | -0.25 | 0.32 | -0.38% | 0.60% | 4.8% |
| 40 | -0.02 | 0.41 | -0.03% | 0.50% | 4.0% |
| 60 | 0.06 | 0.44 | 0.11% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.12 | 0.12 | 0.08 | 0.07 | 0.09 | 0.07 | 0.08 | 0.07 | 0.08 | 0.05 | 0.05 | 0.06 | 0.10 | 0.08 | 0.08 | 0.05 | 0.10 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.74 | 1.26 | 1.02 | -0.44 | 1.74 | 1.26 |
| 2013 | 0.27 | 0.31 | -0.32 | 0.54 | -1.09 | 0.31 | -0.32 |
| 2014 | 0.09 | 1.02 | 0.43 | 0.32 | -1.42 | 1.02 | 0.43 |
| 2015 | 0.23 | 0.78 | 0.36 | 0.80 | -0.82 | 0.78 | 0.36 |
| 2016 | 0.24 | -0.67 | -1.17 | -0.83 | -2.38 | -0.67 | -1.17 |
| 2017 | 0.08 | 1.02 | 0.51 | 0.63 | -0.80 | 1.02 | 0.51 |
| 2018 | 0.33 | 0.46 | -0.06 | 1.47 | -0.01 | 0.46 | -0.06 |
| 2019 | 0.40 | -0.03 | -0.44 | -0.41 | -1.78 | -0.03 | -0.44 |
| 2020 | -0.16 | -0.42 | -0.63 | -0.02 | -0.92 | -0.42 | -0.63 |
| 2021 | 0.15 | 1.79 | 1.42 | -0.09 | -1.17 | 1.79 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -72% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.87% against 0.82%).
- Against the market: long side 1.19% a year (Sharpe 0.92), short side -0.38% (Sharpe -0.35; positive = its names lagged the market); long share 147%. Raw: long 9.06%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.31% | 0.35 | 0.31 |
| mid | 50% | 0.41% | 0.44 | 0.34 |
| high | 13% | 0.10% | 0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -7.1% | 2259 |
| NVAX@2004-01-02 | NVAX | 0.058% | 7.1% | 925 |
| TLRY@2018-07-19 | TLRY | -0.049% | -6.0% | 579 |
| SGMS@2004-01-02 | SGMS | -0.046% | -5.6% | 2517 |
| EXPI@2018-05-21 | EXPI | 0.045% | 5.5% | 288 |
| W@2014-10-02 | W | -0.042% | -5.2% | 1474 |
| MSTR@2004-01-02 | MSTR | 0.042% | 5.1% | 2369 |
| EDMC@2009-10-02 | EDMC | 0.041% | 5.0% | 125 |
| PTC@2004-01-02 | PAR | 0.039% | 4.7% | 442 |
| UNXLD@2010-12-10 | UNXL | -0.038% | -4.7% | 423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00150 | 134.8% | -0.2023% | -2.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00321 | 62.5% | 0.2007% | 2.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00129 | 151.2% | 0.1951% | 2.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00296 | 64.4% | -0.1907% | -2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00193 | 98.0% | 0.1895% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1573% | -1.9% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00311 | 47.5% | 0.1475% | 1.8% |  |
| 2020-04-08 | SGRY@2015-10-01 | SGRY | 0.00369 | 39.1% | 0.1446% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1432% | 1.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00152 | 92.7% | -0.1409% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -48% of the gross P&L (22% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.96% against 0.83%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 0.85% (Sharpe 0.31; positive = its names lagged the market); long share -1%. Raw: long 7.86%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.28% | 0.16 | 0.30 |
| mid | 50% | 0.41% | 0.23 | 0.32 |
| high | 16% | 0.13% | 0.07 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | 0.206% | 24.9% | 772 |
| SAFM@2004-01-02 | SAFM | 0.192% | 23.2% | 766 |
| SGH@2017-05-24 | SGH | -0.183% | -22.1% | 280 |
| KBH@2004-01-02 | KBH | 0.174% | 21.0% | 714 |
| PDCO@2004-01-02 | PDCO | -0.161% | -19.5% | 794 |
| AIR@2004-01-02 | AIR | -0.149% | -18.0% | 796 |
| RH@2012-11-02 | RH | 0.148% | 17.9% | 634 |
| AYI@2004-01-02 | AYI | -0.139% | -16.8% | 780 |
| RECN@2004-01-02 | RGP | -0.132% | -16.0% | 740 |
| RHAT@2004-01-02 |  | -0.123% | -14.9% | 613 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.04339 | 24.8% | -1.0767% | -13.0% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.03744 | 27.8% | -1.0401% | -12.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.01563 | 64.4% | -1.0059% | -12.2% |  |
| 2012-07-10 | QSC@2004-01-02 | QCOR | -0.03615 | -21.8% | 0.7884% | 9.5% |  |
| 2012-01-19 | CREE@2004-01-02 | CREE | 0.12714 | 5.7% | 0.7280% | 8.8% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.05069 | 14.1% | -0.7127% | -8.6% |  |
| 2019-01-14 | MW@2004-01-02 | TLRD | 0.03719 | -17.8% | -0.6613% | -8.0% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.02387 | 27.1% | 0.6481% | 7.8% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.03128 | -20.7% | 0.6464% | 7.8% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.01135 | 50.7% | -0.5752% | -7.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.20 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **11,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
