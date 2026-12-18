# r2_sh26_svr_deretailed_proxy__ps

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10 on the per-stock residual: q* of d minus its fit from the stock's own 126-session OLS of q* on the off-exchange share, log trade size and the volume surprise (sessions d-126 .. d-1; catalogue variant), Z_63 then M_10.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.28 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.52 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 12% / -20% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.09 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.65 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.32 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.32 | 0.32 |
| residual Sharpe after momentum and reversal | 0.28 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.46 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.79 | -0.58 |
| P&L t-stat, gross, unsmoothed | 1.00 | 1.01 |
| Sharpe, gross, best-net half-life | 0.22 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.33 | **0.28** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.32 | 0.26 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | -0.07 | 0.03 | -0.02 | -0.03 | -0.03 | -0.02 | 0.01 | 0.04 | -0.01 | -0.03 | -0.02 | -0.01 | -0.01 | 0.02 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.00 | 0.32 | -3.00% | 3.07% | 24.3% |
| 2 | -1.97 | 0.18 | -1.97% | 1.90% | 15.1% |
| 5 | -1.47 | 0.24 | -1.48% | 1.47% | 11.7% |
| 10 | -1.09 | 0.33 | -1.11% | 1.20% | 9.5% |
| 20 | -0.87 | 0.30 | -0.94% | 1.01% | 8.0% |
| 40 | -0.73 | 0.23 | -0.88% | 0.90% | 7.2% |
| 60 | -0.62 | 0.22 | -0.82% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.06 | -0.06 | -0.04 | -0.03 | -0.02 | -0.02 | -0.02 | -0.01 | 0.00 | -0.00 | 0.01 | 0.01 | 0.02 | 0.04 | 0.05 | 0.06 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | 0.51 | -1.19 | -0.40 | -4.39 | -0.05 | -1.11 |
| 2013 | 0.15 | 1.07 | -0.59 | 0.15 | -4.62 | 0.74 | -0.24 |
| 2014 | 0.22 | 1.22 | -0.34 | 1.28 | -2.62 | 0.62 | -0.07 |
| 2015 | 0.19 | 0.64 | -0.99 | 1.12 | -2.54 | -0.47 | -1.44 |
| 2016 | -0.03 | -0.27 | -1.84 | 0.92 | -2.62 | -0.24 | -1.23 |
| 2017 | 0.23 | 0.74 | -0.89 | 1.94 | -1.79 | -0.60 | -1.61 |
| 2018 | -0.34 | 0.27 | -1.14 | 0.16 | -3.14 | 0.38 | -0.54 |
| 2019 | -0.22 | -0.98 | -2.40 | -1.19 | -4.41 | 0.28 | -0.66 |
| 2020 | -0.01 | 0.72 | -0.35 | 0.17 | -2.04 | 0.26 | -0.44 |
| 2021 | -0.18 | -0.34 | -1.44 | -0.44 | -3.15 | 0.77 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.33

- Top 1% of name-days: 27% of the gross P&L (12% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.50% against 0.34%).
- Against the market: long side 0.26% a year (Sharpe 0.45), short side 0.05% (Sharpe 0.09; positive = its names lagged the market); long share 83%. Raw: long 8.13%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.07% | 0.10 | 0.33 |
| mid | 47% | 0.16% | 0.22 | 0.34 |
| high | 31% | 0.11% | 0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YELL@2004-01-02 | YRCW | -0.037% | -11.1% | 1386 |
| ZGNX@2010-11-23 | ZGNX | -0.033% | -9.8% | 1574 |
| ZONA@2004-01-02 | RPRX | 0.032% | 9.5% | 674 |
| FSLR@2006-11-17 | FSLR | -0.030% | -9.0% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.030% | -8.9% | 2014 |
| NVAX@2004-01-02 | NVAX | 0.029% | 8.6% | 985 |
| AERI@2013-10-25 | AERI | 0.028% | 8.2% | 1723 |
| CCXI@2012-02-08 | CCXI | -0.027% | -8.0% | 483 |
| MARA@2014-07-28 | MARA | 0.026% | 7.6% | 251 |
| MVIS@2004-01-02 | MVIS | -0.025% | -7.6% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00138 | 281.1% | -0.3871% | -11.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00150 | 146.0% | -0.2195% | -6.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1643% | -4.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1621% | -4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1603% | -4.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00128 | 120.1% | -0.1539% | -4.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00158 | 87.3% | 0.1377% | 4.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00122 | 98.0% | -0.1199% | -3.6% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00128 | -91.8% | 0.1175% | 3.5% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00121 | 92.4% | -0.1116% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -4% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.47% against 0.32%).
- Against the market: long side 0.32% a year (Sharpe 0.58), short side -0.01% (Sharpe -0.02; positive = its names lagged the market); long share 104%. Raw: long 8.20%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.08% | 0.10 | 0.33 |
| mid | 70% | 0.22% | 0.32 | 0.34 |
| high | 6% | 0.02% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YELL@2004-01-02 | YRCW | -0.037% | -11.6% | 1386 |
| HP@2004-01-02 | HP | 0.034% | 10.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.033% | -10.2% | 1574 |
| FOSL@2004-01-02 | FOSL | 0.031% | 9.7% | 2053 |
| GME@2004-01-02 | GME | 0.027% | 8.3% | 2285 |
| MGNX@2013-10-10 | MGNX | -0.026% | -8.1% | 1742 |
| XENT@2014-07-24 | XENT | 0.023% | 7.1% | 1616 |
| CROX@2006-02-08 | CROX | -0.022% | -6.8% | 2517 |
| LXU@2004-01-02 | LXU | -0.022% | -6.8% | 1592 |
| HEES@2006-01-31 | HEES | 0.022% | 6.8% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2335% | -7.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2167% | -6.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1170% | -3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00089 | 130.0% | -0.1155% | -3.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00085 | 119.6% | -0.1014% | -3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00072 | 140.1% | 0.1012% | 3.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00068 | 146.0% | -0.0994% | -3.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00077 | 124.5% | -0.0963% | -3.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 130.4% | -0.0957% | -3.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00093 | 101.1% | 0.0943% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.02 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **63,891**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
