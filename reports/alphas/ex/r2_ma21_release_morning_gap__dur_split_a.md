# r2_ma21_release_morning_gap__dur_split_a

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: ``__dur_split`` on payroll and CPI days only.

Family MA, catalogue idea MA21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.93 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0078 |
| IC information ratio, annualised | 2.33 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0087 / 2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / -0.27% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.20.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.86 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.49 | 0.52 |
| residual Sharpe after momentum and reversal | 0.94 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.86 |
| rank IC x 100 | 0.78 | 1.05 |
| IC t-stat | 2.81 | 2.77 |
| P&L t-stat, gross, unsmoothed | 1.50 | 1.53 |
| Sharpe, gross, best-net half-life | 0.21 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.12 |
| best-net half-life | 20 | 5 |
| style R² | 0.06 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.91 | **0.94** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.49 | 0.47 | 0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.08 | -0.12 | 0.02 | 0.01 | -0.08 | -0.17 | 0.07 | -0.09 | -0.04 | 0.08 | 0.05 | 0.07 | 0.03 | -0.14 | 0.06 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.85 | 0.49 | -2.09% | 2.40% | 19.1% |
| 2 | -0.88 | 0.91 | -1.16% | 2.23% | 17.7% |
| 5 | -0.65 | 0.55 | -1.14% | 1.89% | 15.0% |
| 10 | -0.33 | 0.20 | -0.63% | 0.77% | 6.1% |
| 20 | -0.26 | 0.21 | -0.49% | 0.64% | 5.0% |
| 40 | -0.29 | 0.14 | -0.53% | 0.54% | 4.3% |
| 60 | -0.27 | 0.15 | -0.48% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.78 | 0.83 | -0.02 | 0.31 | -0.09 | 0.30 | -0.53 | 0.17 | 0.11 | 0.27 | -0.16 | 0.32 | 0.21 | -0.32 | -0.12 | -0.64 | 0.34 | -0.24 | 0.17 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.59 | 1.31 | -1.65 | 2.84 | -4.28 | -0.25 | -0.86 |
| 2013 | 0.17 | 1.09 | -2.27 | 0.36 | -5.13 | -1.01 | -1.85 |
| 2014 | 0.05 | -1.00 | -4.22 | -0.22 | -5.46 | -0.91 | -1.86 |
| 2015 | 0.99 | 2.06 | -0.23 | 0.88 | -3.01 | 1.08 | 0.41 |
| 2016 | 0.62 | -0.24 | -2.45 | -0.08 | -3.76 | 0.42 | 0.06 |
| 2017 | -0.21 | 1.39 | -1.21 | -0.72 | -5.79 | 0.82 | 0.22 |
| 2018 | 1.55 | 2.28 | -0.19 | 1.48 | -3.75 | 2.60 | 1.83 |
| 2019 | 1.84 | 0.85 | -0.44 | 1.36 | -0.68 | 0.87 | 0.30 |
| 2020 | -0.66 | 0.67 | -0.24 | -0.87 | -2.72 | -0.74 | -1.01 |
| 2021 | 1.80 | 1.47 | 0.21 | 1.30 | -1.99 | 0.12 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.91

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.19% against 1.18%).
- Against the market: long side 0.60% a year (Sharpe 0.72), short side 0.58% (Sharpe 0.68; positive = its names lagged the market); long share 51%. Raw: long 2.66%, short -1.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.06% | 0.12 | 0.14 |
| mid | 53% | 0.63% | 1.07 | 0.15 |
| high | 42% | 0.49% | 0.69 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.023% | -2.0% | 662 |
| EQT@2004-01-02 | EQT | 0.022% | 1.9% | 1140 |
| SCH@2004-01-02 | SCHW | 0.021% | 1.8% | 1140 |
| NVAX@2004-01-02 | NVAX | -0.021% | -1.8% | 442 |
| UNT@2004-01-02 | UNT | 0.020% | 1.7% | 895 |
| UNFI@2004-01-02 | UNFI | 0.020% | 1.7% | 1140 |
| WLL@2004-01-02 | WLL | 0.018% | 1.5% | 954 |
| BZH@2004-01-02 | BZH | 0.017% | 1.4% | 892 |
| BAC@2004-01-02 | BAC | 0.016% | 1.4% | 1140 |
| GES@2004-01-02 | GES | 0.016% | 1.4% | 1140 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | -0.00191 | -61.3% | 0.1169% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0927% | 0.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00140 | -64.1% | 0.0900% | 0.8% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00116 | 71.6% | -0.0829% | -0.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00092 | 88.3% | -0.0814% | -0.7% |  |
| 2021-01-14 | GME@2004-01-02 | GME | -0.00288 | 27.1% | -0.0780% | -0.7% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.00188 | -39.2% | -0.0735% | -0.6% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00131 | 50.9% | -0.0666% | -0.6% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00174 | 37.3% | 0.0649% | 0.6% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00107 | 60.8% | 0.0648% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -37% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.34% against 0.34%).
- Against the market: long side 0.17% a year (Sharpe 0.39), short side 0.17% (Sharpe 0.37; positive = its names lagged the market); long share 50%. Raw: long 0.93%, short -0.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.00% | -0.01 | 0.03 |
| mid | 47% | 0.16% | 0.59 | 0.03 |
| high | 54% | 0.18% | 0.45 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.012% | -3.6% | 94 |
| SSP@2004-01-02 | SSP | 0.009% | 2.6% | 196 |
| WPXw@2011-12-12 | WPX | 0.009% | 2.6% | 156 |
| NKTR@2004-01-02 | NKTR | 0.008% | 2.5% | 240 |
| AYX@2017-03-24 | AYX | 0.008% | 2.5% | 59 |
| GME@2004-01-02 | GME | -0.008% | -2.4% | 218 |
| OMER@2009-10-08 | OMER | -0.008% | -2.4% | 136 |
| UNFI@2004-01-02 | UNFI | 0.008% | 2.3% | 240 |
| KRA@2009-12-17 | KRA | 0.007% | 2.2% | 236 |
| KBH@2004-01-02 | KBH | -0.007% | -2.1% | 240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | SM@2004-01-02 | SM | -0.00191 | -61.3% | 0.1169% | 3.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00093 | 99.8% | 0.0927% | 2.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00140 | -64.1% | 0.0900% | 2.7% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00131 | 50.9% | -0.0666% | -2.0% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00101 | 58.7% | 0.0592% | 1.8% |  |
| 2020-05-13 | UNFI@2004-01-02 | UNFI | 0.00128 | 45.6% | 0.0585% | 1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00048 | 119.6% | -0.0570% | -1.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00060 | -92.8% | -0.0561% | -1.7% | yes |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00134 | 37.8% | 0.0508% | 1.5% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | -0.00108 | -45.8% | 0.0493% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.53 | 1.38 |

## Trials

Trials in this window, every evaluation counted: **42,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
