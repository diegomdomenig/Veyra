# r2_nw39_channel_reaction_drift__h5

Composite, H = 5 (variant c).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.21 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 25% / -38% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 5.1% |
| cost-model cost a year | 2.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.01 | -0.00 |
| residual Sharpe after momentum and reversal | 0.21 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.33 |
| rank IC x 100 | 0.05 | 0.11 |
| IC t-stat | 1.00 | 2.30 |
| P&L t-stat, gross, unsmoothed | -0.02 | -0.00 |
| Sharpe, gross, best-net half-life | 0.30 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.21** | 0.18 | -0.02 | 0.10 |
| unsmoothed (h0) | -0.01 | 0.10 | 0.10 | -0.37 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.01 | 0.16 | -0.01 | -0.04 | 0.08 | 0.31 | 0.02 | 0.11 | 0.04 | -0.13 | -0.11 | -0.16 | -0.07 | 0.13 | 0.13 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | -0.01 | -10.40% | 10.10% | 80.2% |
| 2 | -0.98 | -0.11 | -5.61% | 4.75% | 37.7% |
| 5 | -0.82 | -0.11 | -3.47% | 2.75% | 21.8% |
| 10 | -0.65 | -0.06 | -2.18% | 1.71% | 13.6% |
| 20 | -0.42 | 0.05 | -1.19% | 1.08% | 8.6% |
| 40 | -0.15 | 0.24 | -0.38% | 0.75% | 5.9% |
| 60 | -0.05 | 0.30 | -0.12% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.00 | -0.01 | 0.00 | 0.05 | 0.03 | 0.04 | 0.02 | 0.01 | -0.01 | 0.04 | 0.02 | 0.09 | 0.09 | 0.04 | 0.04 | 0.03 | 0.01 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.33 | 0.88 | -0.29 | -2.15 | 1.33 | 0.88 |
| 2013 | 0.14 | 1.03 | 0.55 | 0.78 | -0.85 | 1.03 | 0.55 |
| 2014 | 0.01 | -0.88 | -1.27 | -0.44 | -2.30 | -0.88 | -1.27 |
| 2015 | -0.11 | -0.52 | -0.89 | -0.33 | -1.68 | -0.52 | -0.89 |
| 2016 | 0.10 | -1.18 | -1.67 | -0.76 | -1.95 | -1.18 | -1.67 |
| 2017 | 0.15 | 2.64 | 2.29 | 0.84 | -0.57 | 2.64 | 2.29 |
| 2018 | -0.28 | 0.05 | -0.31 | -2.26 | -3.52 | 0.05 | -0.31 |
| 2019 | 0.11 | 1.61 | 1.27 | 0.77 | -0.22 | 1.61 | 1.27 |
| 2020 | 0.32 | -0.44 | -0.74 | 1.09 | 0.15 | -0.44 | -0.74 |
| 2021 | 0.05 | -0.06 | -0.32 | -0.04 | -1.01 | -0.06 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: -60% of the gross P&L (25% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.84% against 0.77%).
- Against the market: long side 0.58% a year (Sharpe 0.19), short side 0.16% (Sharpe 0.06; positive = its names lagged the market); long share 78%. Raw: long 8.46%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.54% | 0.42 | 0.25 |
| mid | 84% | 0.65% | 0.39 | 0.32 |
| high | -54% | -0.42% | -0.28 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOXC@2016-11-15 | MOXC | -0.201% | -26.2% | 85 |
| PBYI@2012-10-19 | PBYI | -0.177% | -23.0% | 1847 |
| TSLA@2010-06-29 | TSLA | -0.160% | -20.7% | 2517 |
| DVAX@2004-02-19 | DVAX | 0.148% | 19.2% | 874 |
| IMMU@2004-01-02 |  | 0.147% | 19.1% | 909 |
| VUZI@2015-01-28 | VUZI | 0.138% | 17.9% | 209 |
| NVAX@2004-01-02 | NVAX | -0.112% | -14.5% | 945 |
| CPRX@2006-11-08 | CPRX | 0.103% | 13.4% | 35 |
| AVRO@2018-06-21 | AVRO | -0.092% | -12.0% | 336 |
| X@2004-01-02 | X | -0.089% | -11.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00503 | 295.4% | -1.4859% | -19.3% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02514 | -35.6% | -0.8960% | -11.7% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | 0.03283 | -24.7% | -0.8117% | -10.6% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.04589 | -16.8% | 0.7694% | 10.0% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.06487 | 11.2% | 0.7251% | 9.4% |  |
| 2021-03-11 | VUZI@2015-01-28 | VUZI | 0.03107 | 20.5% | 0.6372% | 8.3% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00885 | 64.4% | 0.5698% | 7.4% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.01904 | 27.4% | 0.5216% | 6.8% |  |
| 2017-08-02 | DVAX@2004-02-19 | DVAX | 0.08839 | 5.6% | 0.4943% | 6.4% |  |
| 2017-08-03 | DVAX@2004-02-19 | DVAX | 0.08263 | 5.9% | 0.4891% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 5425% of the gross P&L (17% of the absolute contributions); top 10 names: -2990%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.25% against -0.05%).
- Against the market: long side -0.74% a year (Sharpe -0.11), short side 0.65% (Sharpe 0.10; positive = its names lagged the market); long share 889%. Raw: long 7.34%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3974% | 2.05% | 0.42 | 0.21 |
| mid | -653% | 0.34% | 0.06 | 0.29 |
| high | 4726% | -2.44% | -0.50 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 1.040% | -2011.6% | 51 |
| AVII@2004-01-02 | SRPT | -0.616% | 1192.8% | 396 |
| INSY@2013-05-02 | INSY | 0.486% | -941.3% | 224 |
| ITEK@2015-02-18 | RCKT | 0.486% | -940.5% | 64 |
| CCXI@2012-02-08 | CCXI | 0.470% | -910.3% | 33 |
| TSLA@2010-06-29 | TSLA | 0.392% | -758.4% | 1380 |
| NABI@2004-01-02 | VXRT | -0.374% | 723.8% | 55 |
| AVEO@2010-03-12 | AVEO | 0.367% | -709.6% | 37 |
| OMER@2009-10-08 | OMER | -0.362% | 699.9% | 236 |
| RVNC@2014-02-06 | RVNC | -0.344% | 665.3% | 123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.10640 | 57.0% | 6.0642% | -1174.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.04928 | 83.4% | 4.1094% | -796.1% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.05153 | 73.9% | -3.8060% | 737.3% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.07210 | -49.6% | 3.5775% | -693.1% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.05571 | -61.9% | 3.4510% | -668.6% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.06876 | -39.2% | -2.6946% | 522.0% |  |
| 2019-11-18 | I@2013-04-18 | I | 0.06244 | -40.1% | -2.5051% | 485.3% |  |
| 2017-05-24 | PBYI@2012-10-19 | PBYI | 0.08430 | 29.7% | 2.5012% | -484.6% |  |
| 2016-02-26 | PTCT@2013-06-20 | PTCT | -0.08209 | -29.4% | 2.4149% | -467.8% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.04220 | 55.9% | -2.3601% | 457.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.03 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **76,610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
