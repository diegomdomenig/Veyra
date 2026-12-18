# r2_fq4_sbc_burden__mcap

Dilution yield: -(TTM stock pay / previous close market cap) (variant c).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.52** |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.60 / -0.64 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.52 / -0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 13% / -31% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.47% / -0.57% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.52 | -0.33 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.67 | -0.43 |
| residual Sharpe after momentum and reversal | -0.60 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.52 | -0.24 |
| rank IC x 100 | 0.16 | 0.52 |
| IC t-stat | 1.37 | 2.52 |
| P&L t-stat, gross, unsmoothed | -2.04 | -1.27 |
| Sharpe, gross, best-net half-life | -0.52 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.78 | -0.46 |
| best-net half-life | 40 | 40 |
| style R² | 0.28 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.52 | **-0.60** | 0.10 | -0.01 | 0.05 |
| unsmoothed (h0) | -0.67 | -0.64 | 0.11 | -0.10 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.02 | -0.07 | 0.01 | -0.07 | -0.17 | 0.30 | 0.02 | 0.09 | 0.12 | 0.18 | 0.04 | 0.19 | 0.05 | -0.16 | 0.28 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.67 | -2.14% | 0.46% | 3.7% |
| 2 | -0.89 | -0.61 | -1.87% | 0.33% | 2.7% |
| 5 | -0.84 | -0.58 | -1.76% | 0.30% | 2.4% |
| 10 | -0.80 | -0.54 | -1.65% | 0.29% | 2.3% |
| 20 | -0.79 | -0.53 | -1.60% | 0.28% | 2.2% |
| 40 | -0.78 | -0.52 | -1.56% | 0.28% | 2.2% |
| 60 | -0.80 | -0.53 | -1.57% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.16 | 0.17 | 0.18 | 0.18 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 | 0.20 | 0.21 | 0.22 | 0.22 | 0.22 | 0.23 | 0.23 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 0.48 | 0.16 | 0.31 | -0.09 | 0.48 | 0.16 |
| 2013 | -0.03 | -1.21 | -1.57 | -1.15 | -1.62 | -1.21 | -1.57 |
| 2014 | -0.30 | -2.99 | -3.35 | -3.03 | -3.51 | -2.99 | -3.35 |
| 2015 | 0.29 | -1.09 | -1.43 | -1.09 | -1.52 | -1.09 | -1.43 |
| 2016 | 0.20 | 0.44 | 0.17 | 0.49 | 0.16 | 0.44 | 0.17 |
| 2017 | 0.02 | -0.69 | -0.96 | -0.67 | -1.03 | -0.69 | -0.96 |
| 2018 | 0.02 | -0.78 | -1.10 | -0.97 | -1.38 | -0.78 | -1.10 |
| 2019 | 0.57 | 0.49 | 0.22 | 0.31 | -0.05 | 0.49 | 0.22 |
| 2020 | -0.14 | -1.16 | -1.38 | -1.74 | -1.99 | -1.16 | -1.38 |
| 2021 | 0.53 | 0.13 | -0.06 | 0.01 | -0.24 | 0.13 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.52

- Top 1% of name-days: 19% of the gross P&L (13% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe -0.52 (return a year -1.00% against -1.03%).
- Against the market: long side -0.47% a year (Sharpe -0.32), short side -0.57% (Sharpe -0.36; positive = its names lagged the market); long share 45%. Raw: long 7.40%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | -0.06% | -0.06 | 0.34 |
| mid | 21% | -0.22% | -0.22 | 0.34 |
| high | 73% | -0.75% | -0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.114% | -11.1% | 565 |
| UBNT@2011-10-14 | UI | 0.081% | -7.8% | 2307 |
| ADPT@2014-06-25 | ADPT | -0.075% | 7.3% | 442 |
| BLNK@2018-02-14 | BLNK | 0.066% | -6.4% | 336 |
| TSLA@2010-06-29 | TSLA | -0.066% | 6.4% | 2478 |
| MELI@2007-08-10 | MELI | 0.066% | -6.4% | 2517 |
| IMMU@2004-01-02 |  | 0.066% | -6.4% | 926 |
| CWEI@2004-01-02 |  | 0.063% | -6.1% | 1296 |
| DDS@2004-01-02 | DDS | 0.062% | -6.0% | 2517 |
| WLT@2004-01-02 | WLT | -0.057% | 5.6% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00310 | 151.2% | 0.4692% | -4.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00238 | 145.0% | 0.3445% | -3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2073% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1881% | 1.8% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00321 | -57.4% | -0.1844% | 1.8% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00256 | -71.8% | -0.1843% | 1.8% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00265 | -68.0% | -0.1803% | 1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00089 | 199.7% | 0.1768% | -1.7% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00259 | -67.2% | -0.1742% | 1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1602% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.67

- Top 1% of name-days: 31% of the gross P&L (13% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe -0.66 (return a year -1.37% against -1.43%).
- Against the market: long side -0.60% a year (Sharpe -0.41), short side -0.84% (Sharpe -0.51; positive = its names lagged the market); long share 42%. Raw: long 7.29%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | -0.07% | -0.06 | 0.33 |
| mid | 31% | -0.45% | -0.43 | 0.34 |
| high | 64% | -0.91% | -0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.117% | -8.2% | 565 |
| ADPT@2014-06-25 | ADPT | -0.077% | 5.4% | 442 |
| UBNT@2011-10-14 | UI | 0.076% | -5.3% | 2307 |
| MELI@2007-08-10 | MELI | 0.063% | -4.4% | 2517 |
| IMMU@2004-01-02 |  | 0.063% | -4.4% | 921 |
| TSLA@2010-06-29 | TSLA | -0.062% | 4.3% | 2478 |
| CWEI@2004-01-02 |  | 0.059% | -4.1% | 1293 |
| WLT@2004-01-02 | WLT | -0.059% | 4.1% | 670 |
| DDS@2004-01-02 | DDS | 0.058% | -4.1% | 2517 |
| GME@2004-01-02 | GME | 0.056% | -3.9% | 2262 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00284 | 151.2% | 0.4300% | -3.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00195 | 145.0% | 0.2829% | -2.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00174 | 134.8% | 0.2346% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00183 | 112.4% | 0.2055% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1907% | 1.3% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00329 | -57.4% | -0.1887% | 1.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00271 | -68.0% | -0.1845% | 1.3% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00255 | -71.8% | -0.1832% | 1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1778% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1735% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.35 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **19,126**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
