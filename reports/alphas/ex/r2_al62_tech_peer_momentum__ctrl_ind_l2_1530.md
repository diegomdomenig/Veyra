# r2_al62_tech_peer_momentum__ctrl_ind_l2_1530

AL62 control: industry momentum, the company's 2-digit SIC mean return over row t-1 and the partial day to 15:30 of t, on AL62's E, market-neutralised.

Family AL, catalogue idea AL62; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.42 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 15% / 23% |
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 12.6% |
| cost-model cost a year | 5.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.77% / -0.83% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 34% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.95.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.28 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | 0.21 |
| residual Sharpe after momentum and reversal | 0.42 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.20 |
| rank IC x 100 | -0.17 | -0.19 |
| IC t-stat | -0.82 | -0.80 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.66 |
| Sharpe, gross, best-net half-life | 0.43 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.42** | 0.45 | -0.23 | 0.38 |
| unsmoothed (h0) | 0.09 | 0.28 | -0.01 | -0.22 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.21 | 0.10 | 0.07 | -0.04 | -0.04 | 0.48 | 0.21 | 0.22 | 0.15 | -0.28 | -0.25 | -0.23 | -0.18 | 0.21 | 0.34 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.88 | 0.09 | -11.75% | 11.88% | 94.3% |
| 2 | -1.77 | 0.08 | -7.37% | 7.44% | 59.0% |
| 5 | -1.18 | 0.08 | -5.02% | 5.12% | 40.6% |
| 10 | -0.86 | 0.08 | -3.66% | 3.75% | 29.8% |
| 20 | -0.52 | 0.17 | -2.24% | 2.72% | 21.6% |
| 40 | -0.16 | 0.33 | -0.72% | 1.94% | 15.4% |
| 60 | 0.02 | 0.43 | 0.10% | 1.59% | 12.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.00 | -0.05 | 0.16 | 0.05 | -0.28 | -0.07 | 0.13 | 0.24 | -0.03 | -0.10 | -0.14 | -0.18 | -0.12 | -0.15 | -0.22 | -0.27 | 0.22 | -0.16 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.86 | 0.77 | 0.35 | 2.06 | -2.09 | 0.77 | 0.35 |
| 2013 | -0.19 | 1.63 | 0.84 | 0.30 | -4.12 | 1.63 | 0.84 |
| 2014 | -0.36 | 0.85 | 0.28 | 0.66 | -2.99 | 0.85 | 0.28 |
| 2015 | -1.53 | 0.71 | 0.37 | -1.98 | -5.03 | 0.71 | 0.37 |
| 2016 | -0.81 | -0.01 | -0.58 | -0.28 | -3.11 | -0.01 | -0.58 |
| 2017 | 1.16 | -0.48 | -0.98 | 2.00 | -1.45 | -0.48 | -0.98 |
| 2018 | -0.23 | 1.09 | 0.67 | -1.25 | -4.96 | 1.09 | 0.67 |
| 2019 | 0.63 | -0.70 | -1.14 | 1.47 | -1.37 | -0.70 | -1.14 |
| 2020 | -1.08 | 0.74 | 0.50 | -0.89 | -2.74 | 0.74 | 0.50 |
| 2021 | -0.14 | 0.11 | -0.26 | 0.25 | -2.52 | 0.11 | -0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: 19% of the gross P&L (15% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.51% against 1.94%).
- Against the market: long side 2.77% a year (Sharpe 0.74), short side -0.83% (Sharpe -0.34; positive = its names lagged the market); long share 143%. Raw: long 10.63%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.24% | 0.14 | 0.25 |
| mid | 52% | 1.01% | 0.48 | 0.29 |
| high | 35% | 0.69% | 0.28 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.215% | 11.1% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.192% | 9.9% | 2014 |
| PDC@2004-01-05 | PES | 0.115% | 5.9% | 817 |
| SPWRA@2008-09-30 | SPWR | 0.107% | 5.5% | 2331 |
| ROKU@2017-09-28 | ROKU | -0.103% | -5.3% | 819 |
| BCRX@2004-01-02 | BCRX | -0.087% | -4.5% | 835 |
| FOE@2004-01-02 | FOE | 0.083% | 4.3% | 2311 |
| SGMO@2004-01-02 | SGMO | -0.078% | -4.0% | 1890 |
| NVDA@2004-01-02 | NVDA | 0.072% | 3.7% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.070% | -3.6% | 1202 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01355 | 199.7% | 2.7070% | 14.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00665 | 281.1% | 1.8697% | 9.7% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | 0.03145 | 30.8% | 0.9678% | 5.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00871 | 68.6% | 0.5975% | 3.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00968 | 61.6% | 0.5961% | 3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00339 | 172.2% | -0.5842% | -3.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00584 | 87.3% | -0.5101% | -2.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00401 | 120.1% | -0.4813% | -2.5% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.02032 | -22.6% | 0.4583% | 2.4% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.01508 | -30.0% | -0.4520% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: 192% of the gross P&L (11% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.32% against 0.38%).
- Against the market: long side 1.48% a year (Sharpe 0.51), short side -1.10% (Sharpe -0.38; positive = its names lagged the market); long share 386%. Raw: long 9.36%, short -8.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 253% | 0.95% | 0.62 | 0.24 |
| mid | 37% | 0.14% | 0.09 | 0.28 |
| high | -191% | -0.72% | -0.35 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | -0.108% | -28.8% | 669 |
| SPWRA@2008-09-30 | SPWR | -0.087% | -23.0% | 2331 |
| HZNP@2011-07-28 | HZNP | 0.077% | 20.6% | 1993 |
| ICPT@2012-10-11 | ICPT | 0.071% | 19.0% | 2014 |
| GOGO@2013-06-21 | GOGO | -0.070% | -18.7% | 1193 |
| BE@2018-07-25 | BE | -0.069% | -18.3% | 547 |
| ITCI@2014-01-31 | ITCI | 0.063% | 16.8% | 1595 |
| PBYI@2012-10-19 | PBYI | -0.062% | -16.4% | 1911 |
| UAA@2016-12-07 | UAA | 0.058% | 15.5% | 1027 |
| LYV@2005-12-22 | LYV | 0.056% | 15.0% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00232 | 281.1% | 0.6515% | 17.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00300 | 168.1% | -0.5035% | -13.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00241 | 199.7% | 0.4805% | 12.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00159 | 295.4% | -0.4703% | -12.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00188 | 230.9% | 0.4344% | 11.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00203 | 193.5% | 0.3927% | 10.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00526 | 68.6% | 0.3611% | 9.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00252 | 130.0% | 0.3278% | 8.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00279 | 99.8% | 0.2782% | 7.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00158 | 172.2% | -0.2716% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.02 | -0.46 |

## Trials

Trials in this window, every evaluation counted: **58,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
