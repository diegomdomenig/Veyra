# r2_fc12_expected_sue_next__z

The main score, winsorised z-score instead of rank.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.31 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.50 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 27% / 38% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 11.7% |
| cost-model cost a year | 4.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.29 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.08 | -0.16 |
| residual Sharpe after momentum and reversal | 0.31 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.29 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 2.05 | 2.10 |
| P&L t-stat, gross, unsmoothed | 0.23 | -0.46 |
| Sharpe, gross, best-net half-life | 0.50 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.24 |
| best-net half-life | 5 | 5 |
| style R² | 0.18 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.50 | **0.31** | 0.24 | 0.07 | 0.15 |
| unsmoothed (h0) | 0.08 | -0.03 | 0.22 | 0.07 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.11 | -0.03 | -0.01 | 0.00 | -0.04 | 0.32 | -0.11 | 0.04 | 0.13 | -0.13 | -0.13 | 0.02 | -0.03 | 0.19 | 0.18 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.08 | -3.79% | 4.00% | 31.8% |
| 2 | -0.30 | 0.28 | -1.37% | 2.40% | 19.1% |
| 5 | -0.10 | 0.50 | -0.29% | 1.47% | 11.7% |
| 10 | -0.19 | 0.37 | -0.37% | 0.87% | 6.9% |
| 20 | -0.21 | 0.24 | -0.37% | 0.55% | 4.4% |
| 40 | -0.31 | 0.08 | -0.54% | 0.43% | 3.4% |
| 60 | -0.33 | 0.04 | -0.57% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.12 | 0.15 | 0.14 | 0.17 | 0.13 | 0.13 | 0.12 | 0.09 | 0.12 | 0.14 | 0.15 | 0.12 | 0.12 | 0.16 | 0.16 | 0.18 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 2.08 | 1.24 | 0.12 | -0.86 | 2.08 | 1.24 |
| 2013 | 0.05 | 0.27 | -0.60 | -1.60 | -2.87 | 0.27 | -0.60 |
| 2014 | 0.05 | -0.15 | -1.03 | -0.39 | -1.34 | -0.15 | -1.03 |
| 2015 | 0.35 | 0.80 | 0.20 | -0.15 | -0.84 | 0.80 | 0.20 |
| 2016 | 0.07 | 1.10 | 0.50 | 1.16 | 0.38 | 1.10 | 0.50 |
| 2017 | 0.23 | 0.72 | -0.04 | 1.37 | 0.56 | 0.72 | -0.04 |
| 2018 | -0.00 | 1.30 | 0.62 | 0.76 | 0.01 | 1.30 | 0.62 |
| 2019 | -0.33 | 0.38 | -0.16 | -0.03 | -0.86 | 0.38 | -0.16 |
| 2020 | 0.22 | -0.80 | -1.15 | -1.40 | -1.97 | -0.80 | -1.15 |
| 2021 | 0.27 | 0.75 | 0.12 | 0.95 | 0.17 | 0.75 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.50

- Top 1% of name-days: 57% of the gross P&L (27% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.36% against 1.43%).
- Against the market: long side 0.97% a year (Sharpe 0.40), short side 0.44% (Sharpe 0.19; positive = its names lagged the market); long share 69%. Raw: long 8.77%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.06% | 0.62 | 0.28 |
| mid | 42% | 0.60% | 0.38 | 0.31 |
| high | -16% | -0.23% | -0.14 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.170% | 11.9% | 1921 |
| KFY@2004-01-02 | KFY | 0.149% | 10.4% | 2043 |
| SFIX@2017-11-17 | SFIX | -0.122% | -8.6% | 478 |
| LE@2014-04-07 | LE | 0.118% | 8.3% | 1227 |
| CTRN@2005-05-18 | CTRN | 0.117% | 8.2% | 1420 |
| SGH@2017-05-24 | SGH | 0.107% | 7.5% | 771 |
| NIHD@2004-01-02 | NIHD | 0.100% | 7.0% | 281 |
| ASPS@2009-08-10 | ASPS | -0.096% | -6.8% | 1797 |
| SNX@2004-01-02 | SNX | 0.096% | 6.7% | 2010 |
| AEOS@2004-01-02 | AEO | -0.093% | -6.5% | 2074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.01070 | 85.2% | 0.9117% | 6.4% |  |
| 2019-09-25 | SGH@2017-05-24 | SGH | -0.06744 | -11.4% | 0.7708% | 5.4% |  |
| 2020-12-22 | SPWH@2014-04-17 | SPWH | 0.01805 | 39.6% | 0.7147% | 5.0% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.01744 | 39.2% | -0.6846% | -4.8% |  |
| 2016-06-16 | KFY@2004-01-02 | KFY | -0.03526 | -19.1% | 0.6740% | 4.7% |  |
| 2017-09-28 | CMTL@2004-01-02 | CMTL | 0.03756 | -17.4% | -0.6537% | -4.6% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.01993 | -29.9% | -0.5964% | -4.2% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.02161 | -27.5% | 0.5938% | 4.2% |  |
| 2019-09-26 | SGH@2017-05-24 | SGH | -0.05965 | -9.8% | 0.5867% | 4.1% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01079 | 52.7% | -0.5683% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -97% of the gross P&L (30% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.50% against 0.44%).
- Against the market: long side 0.28% a year (Sharpe 0.06), short side 0.11% (Sharpe 0.02; positive = its names lagged the market); long share 72%. Raw: long 8.27%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 409% | 1.79% | 0.51 | 0.26 |
| mid | -18% | -0.08% | -0.02 | 0.28 |
| high | -291% | -1.28% | -0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | -0.578% | -131.9% | 402 |
| ZUMZ@2005-05-06 | ZUMZ | 0.407% | 92.8% | 544 |
| LE@2014-04-07 | LE | 0.375% | 85.6% | 361 |
| RAD@2004-01-02 | RAD | 0.304% | 69.4% | 241 |
| FL@2004-01-02 | FL | -0.291% | -66.3% | 590 |
| KFY@2004-01-02 | KFY | 0.272% | 62.0% | 542 |
| ANF@2004-01-02 | ANF | -0.271% | -61.8% | 623 |
| ADXS@2013-10-17 | ADXS | -0.249% | -56.9% | 150 |
| MOV@2004-01-02 | MOV | -0.248% | -56.6% | 490 |
| OMER@2009-10-08 | OMER | 0.238% | 54.3% | 426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.07079 | -27.5% | 1.9454% | 44.5% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.04315 | -39.9% | -1.7216% | -39.4% |  |
| 2018-12-13 | MW@2004-01-02 | TLRD | -0.05708 | -29.8% | 1.7034% | 38.9% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.04726 | -34.4% | 1.6233% | 37.1% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.05079 | -31.4% | -1.5961% | -36.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.01264 | 124.5% | 1.5736% | 36.0% |  |
| 2020-03-18 | SIG@2004-11-16 | SIG | 0.04623 | -33.0% | -1.5269% | -34.9% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.03879 | 39.2% | -1.5220% | -34.8% |  |
| 2019-12-11 | PLAB@2004-01-02 | PLAB | -0.07325 | 20.4% | -1.4918% | -34.1% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | -0.04529 | 32.3% | -1.4614% | -33.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.08 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **61,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
