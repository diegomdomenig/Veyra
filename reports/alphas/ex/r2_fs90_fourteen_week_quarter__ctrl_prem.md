# r2_fs90_fourteen_week_quarter__ctrl_prem

Control: +1 for every name from 10 sessions before its expected release (a year after the last) through the session after; other names 0.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.36 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.51 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 224% / 24% / 52% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | 0.0029 / 0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.88 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.45 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.43 | 0.45 |
| residual Sharpe after momentum and reversal | 0.36 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.52 |
| rank IC x 100 | -0.09 | 0.10 |
| IC t-stat | -0.75 | 0.80 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.37 |
| Sharpe, gross, best-net half-life | -0.01 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.45 | **0.36** | 0.04 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.34 | 0.03 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.10 | -0.11 | -0.00 | 0.00 | -0.04 | -0.09 | 0.11 | -0.09 | 0.06 | -0.00 | 0.02 | 0.00 | 0.06 | -0.02 | 0.04 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.43 | -2.84% | 3.62% | 28.7% |
| 2 | -0.78 | 0.45 | -1.74% | 2.49% | 19.7% |
| 5 | -0.91 | 0.28 | -1.70% | 1.97% | 15.6% |
| 10 | -1.16 | 0.03 | -1.84% | 1.63% | 12.9% |
| 20 | -1.19 | -0.10 | -1.78% | 1.38% | 10.9% |
| 40 | -0.95 | -0.06 | -1.52% | 1.17% | 9.3% |
| 60 | -0.76 | -0.01 | -1.31% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.12 | -0.12 | -0.06 | -0.09 | -0.03 | -0.16 | -0.20 | -0.23 | -0.27 | -0.32 | -0.35 | -0.36 | -0.32 | -0.36 | -0.37 | -0.32 | -0.31 | -0.24 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.20 | -0.25 | 1.20 | -0.79 | 0.30 | -0.42 |
| 2013 | -0.55 | -0.13 | -1.74 | 0.19 | -1.98 | 3.45 | 2.64 |
| 2014 | 0.13 | 1.08 | -0.55 | 1.14 | -0.96 | 1.06 | 0.15 |
| 2015 | 0.06 | 0.57 | -0.72 | 0.04 | -1.72 | 0.83 | 0.01 |
| 2016 | 0.69 | 1.79 | 0.42 | 1.55 | -0.35 | -1.05 | -1.81 |
| 2017 | 0.04 | 0.77 | -0.56 | 1.35 | -0.51 | -0.68 | -1.66 |
| 2018 | -1.14 | -1.41 | -2.63 | -1.13 | -2.75 | -0.10 | -0.94 |
| 2019 | -0.22 | 0.45 | -0.73 | 0.31 | -1.18 | -1.67 | -2.38 |
| 2020 | -0.05 | 1.53 | 0.73 | 1.79 | 0.70 | -1.07 | -1.75 |
| 2021 | -0.00 | -1.49 | -2.69 | -1.95 | -3.48 | 0.07 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.45

- Top 1% of name-days: 224% of the gross P&L (24% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.11% against 1.00%).
- Against the market: long side 1.03% a year (Sharpe 0.43), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 8.89%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.45% | 0.30 | 0.32 |
| mid | 10% | 0.10% | 0.07 | 0.33 |
| high | 45% | 0.45% | 0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.132% | 13.2% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.087% | 8.7% | 2517 |
| ATU@2004-01-02 | EPAC | -0.085% | -8.5% | 2517 |
| RH@2012-11-02 | RH | 0.084% | 8.4% | 2055 |
| BBBY@2004-01-02 | BBBY | -0.081% | -8.1% | 2496 |
| CIEN@2004-01-02 | CIEN | 0.079% | 7.9% | 2517 |
| MOV@2004-01-02 | MOV | 0.078% | 7.8% | 2517 |
| SWB@2004-01-02 |  | 0.077% | 7.7% | 2055 |
| BWS@2004-01-02 | CAL | 0.075% | 7.5% | 2517 |
| WGO@2004-01-02 | WGO | 0.074% | 7.4% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00337 | 124.5% | 0.4197% | 4.2% |  |
| 2019-12-19 | RAD@2004-01-02 | RAD | 0.00984 | 42.3% | 0.4164% | 4.2% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00560 | -62.3% | -0.3489% | -3.5% |  |
| 2020-09-17 | MLHR@2004-01-02 | MLHR | 0.01026 | 33.5% | 0.3436% | 3.4% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00545 | 57.1% | 0.3114% | 3.1% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00514 | -60.4% | -0.3102% | -3.1% |  |
| 2019-09-06 | DOMO@2018-06-29 | DOMO | 0.00769 | -37.4% | -0.2880% | -2.9% |  |
| 2015-12-09 | VRA@2010-10-21 | VRA | 0.00617 | 46.1% | 0.2847% | 2.9% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.00697 | -40.8% | -0.2841% | -2.8% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00620 | 43.1% | 0.2668% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 234% of the gross P&L (27% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.13% against 1.03%).
- Against the market: long side 1.09% a year (Sharpe 0.41), short side -0.05% (Sharpe -0.05; positive = its names lagged the market); long share 105%. Raw: long 8.95%, short -7.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.50% | 0.32 | 0.32 |
| mid | 27% | 0.28% | 0.19 | 0.32 |
| high | 25% | 0.26% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.134% | 13.0% | 2517 |
| SIG@2004-11-16 | SIG | 0.123% | 11.9% | 2517 |
| PLAY@2014-10-10 | PLAY | 0.116% | 11.2% | 1574 |
| CONN@2004-01-02 | CONN | 0.098% | 9.5% | 1970 |
| RAD@2004-01-02 | RAD | 0.094% | 9.1% | 1488 |
| ATU@2004-01-02 | EPAC | -0.088% | -8.6% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.086% | 8.4% | 2517 |
| SWB@2004-01-02 |  | 0.086% | 8.3% | 2055 |
| THO@2004-01-02 | THO | 0.083% | 8.0% | 2517 |
| BWS@2004-01-02 | CAL | 0.081% | 7.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00652 | 76.6% | 0.4996% | 4.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00496 | 95.2% | 0.4719% | 4.6% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00821 | 57.1% | 0.4690% | 4.5% |  |
| 2019-12-19 | RAD@2004-01-02 | RAD | 0.01047 | 42.3% | 0.4428% | 4.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00319 | 124.5% | 0.3975% | 3.9% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00550 | -62.3% | -0.3425% | -3.3% |  |
| 2019-09-06 | DOMO@2018-06-29 | DOMO | 0.00909 | -37.4% | -0.3403% | -3.3% |  |
| 2019-06-05 | PVTL@2018-04-20 | PVTL | 0.00797 | -41.3% | -0.3288% | -3.2% |  |
| 2017-09-07 | RH@2012-11-02 | RH | 0.00729 | 44.8% | 0.3263% | 3.2% |  |
| 2015-12-23 | MVSN@2004-01-02 | ROVI | 0.01110 | 29.2% | 0.3238% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.10 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **62,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
