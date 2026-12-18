# r2_fc1_growth_accel_sur__fresh20

The main score in the first 20 sessions after the release only (names outside at 0).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.11 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.21 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.21 |
| residual Sharpe after momentum and reversal | 0.32 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.27 |
| rank IC x 100 | 0.17 | 0.17 |
| IC t-stat | 3.11 | 2.91 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.63 |
| Sharpe, gross, best-net half-life | 0.47 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.32** | 0.26 | -0.01 | 0.41 |
| unsmoothed (h0) | 0.29 | 0.25 | 0.11 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.12 | 0.07 | -0.01 | 0.00 | -0.07 | 0.59 | -0.01 | 0.07 | 0.18 | -0.18 | -0.19 | -0.12 | -0.07 | 0.16 | 0.42 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | 0.29 | -2.99% | 3.56% | 28.3% |
| 2 | -0.88 | 0.16 | -2.05% | 2.17% | 17.2% |
| 5 | -0.77 | 0.15 | -1.32% | 1.33% | 10.6% |
| 10 | -0.51 | 0.25 | -0.73% | 0.83% | 6.6% |
| 20 | -0.23 | 0.34 | -0.35% | 0.60% | 4.8% |
| 40 | 0.00 | 0.43 | 0.00% | 0.50% | 4.0% |
| 60 | 0.09 | 0.47 | 0.16% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.12 | 0.11 | 0.09 | 0.07 | 0.10 | 0.08 | 0.10 | 0.09 | 0.09 | 0.05 | 0.04 | 0.06 | 0.11 | 0.08 | 0.08 | 0.07 | 0.12 | 0.09 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.70 | 1.23 | 0.84 | -0.75 | 1.70 | 1.23 |
| 2013 | 0.30 | 0.47 | -0.16 | 0.63 | -1.00 | 0.47 | -0.16 |
| 2014 | 0.09 | 1.24 | 0.65 | 0.25 | -1.48 | 1.24 | 0.65 |
| 2015 | 0.22 | 0.78 | 0.37 | 0.75 | -0.87 | 0.78 | 0.37 |
| 2016 | 0.25 | -0.63 | -1.13 | -0.83 | -2.36 | -0.63 | -1.13 |
| 2017 | 0.09 | 0.96 | 0.45 | 0.61 | -0.82 | 0.96 | 0.45 |
| 2018 | 0.31 | 0.44 | -0.08 | 1.45 | -0.01 | 0.44 | -0.08 |
| 2019 | 0.40 | 0.01 | -0.41 | -0.38 | -1.78 | 0.01 | -0.41 |
| 2020 | -0.14 | -0.39 | -0.60 | 0.07 | -0.84 | -0.39 | -0.60 |
| 2021 | 0.15 | 1.77 | 1.40 | -0.02 | -1.10 | 1.77 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: -64% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 0.92% against 0.87%).
- Against the market: long side 1.25% a year (Sharpe 0.96), short side -0.39% (Sharpe -0.35; positive = its names lagged the market); long share 145%. Raw: long 9.12%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.33% | 0.37 | 0.31 |
| mid | 48% | 0.42% | 0.45 | 0.34 |
| high | 15% | 0.13% | 0.14 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -6.7% | 2259 |
| NVAX@2004-01-02 | NVAX | 0.058% | 6.6% | 925 |
| SGMS@2004-01-02 | SGMS | -0.047% | -5.4% | 2517 |
| EXPI@2018-05-21 | EXPI | 0.045% | 5.1% | 288 |
| W@2014-10-02 | W | -0.042% | -4.8% | 1474 |
| EDMC@2009-10-02 | EDMC | 0.041% | 4.7% | 125 |
| TSLA@2010-06-29 | TSLA | 0.039% | 4.4% | 2305 |
| PTC@2004-01-02 | PAR | 0.039% | 4.4% | 442 |
| ENPH@2012-03-30 | ENPH | 0.038% | 4.4% | 964 |
| UNXLD@2010-12-10 | UNXL | -0.038% | -4.4% | 423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00150 | 134.8% | -0.2018% | -2.3% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00320 | 62.5% | 0.1998% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00129 | 151.2% | 0.1950% | 2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00195 | 98.0% | 0.1909% | 2.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00296 | 64.4% | -0.1902% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1557% | -1.8% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00303 | 47.5% | 0.1440% | 1.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00168 | -84.5% | 0.1422% | 1.6% | yes |
| 2020-04-08 | SGRY@2015-10-01 | SGRY | 0.00360 | 39.1% | 0.1411% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1410% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -59% of the gross P&L (22% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.95% against 0.82%).
- Against the market: long side 0.05% a year (Sharpe 0.02), short side 0.78% (Sharpe 0.29; positive = its names lagged the market); long share 6%. Raw: long 7.92%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.33% | 0.19 | 0.30 |
| mid | 56% | 0.46% | 0.26 | 0.32 |
| high | 4% | 0.04% | 0.02 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | 0.212% | 25.9% | 772 |
| SAFM@2004-01-02 | SAFM | 0.197% | 24.0% | 766 |
| SGH@2017-05-24 | SGH | -0.184% | -22.4% | 280 |
| KBH@2004-01-02 | KBH | 0.176% | 21.5% | 714 |
| PDCO@2004-01-02 | PDCO | -0.160% | -19.5% | 794 |
| AIR@2004-01-02 | AIR | -0.146% | -17.8% | 796 |
| RH@2012-11-02 | RH | 0.146% | 17.8% | 634 |
| AYI@2004-01-02 | AYI | -0.134% | -16.3% | 780 |
| RECN@2004-01-02 | RGP | -0.130% | -15.9% | 740 |
| RHAT@2004-01-02 |  | -0.125% | -15.3% | 613 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.04593 | 24.8% | -1.1396% | -13.9% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.03719 | 27.8% | -1.0330% | -12.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.01554 | 64.4% | -1.0000% | -12.2% |  |
| 2012-01-19 | CREE@2004-01-02 | CREE | 0.12454 | 5.7% | 0.7131% | 8.7% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.05069 | 14.1% | -0.7127% | -8.7% |  |
| 2019-01-14 | MW@2004-01-02 | TLRD | 0.03730 | -17.8% | -0.6631% | -8.1% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.03185 | -20.7% | 0.6583% | 8.0% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.02370 | 27.1% | 0.6434% | 7.9% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.01136 | 50.7% | -0.5758% | -7.0% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.02154 | 21.4% | -0.4611% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.20 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **56,618**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
