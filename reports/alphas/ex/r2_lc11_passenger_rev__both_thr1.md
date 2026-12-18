# r2_lc11_passenger_rev__both_thr1

As both, mover threshold |z_j| > 1 (and above the passenger's |z|).

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.15 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.01 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 138% / 30% / 357% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0045 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.25 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.79 |
| annual return, net of 5 bps | -1.76% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.13 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.29 | -0.36 |
| residual Sharpe after momentum and reversal | -0.15 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.15 |
| rank IC x 100 | 0.19 | 0.05 |
| IC t-stat | 0.83 | 0.29 |
| P&L t-stat, gross, unsmoothed | -0.91 | -1.13 |
| Sharpe, gross, best-net half-life | -0.31 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.67 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.03 | **-0.15** | -0.04 | 0.12 | 0.04 |
| unsmoothed (h0) | -0.29 | -0.35 | -0.04 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | -0.06 | 0.06 | -0.04 | -0.03 | -0.27 | -0.07 | -0.07 | -0.14 | 0.14 | 0.15 | 0.12 | 0.14 | -0.08 | 0.12 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.27 | -0.29 | -22.81% | 21.00% | 166.7% |
| 2 | -2.64 | -0.15 | -8.73% | 7.99% | 63.4% |
| 5 | -1.73 | -0.04 | -4.54% | 4.19% | 33.3% |
| 10 | -1.25 | -0.03 | -2.85% | 2.54% | 20.2% |
| 20 | -1.07 | -0.14 | -2.12% | 1.59% | 12.7% |
| 40 | -0.98 | -0.28 | -1.87% | 1.08% | 8.6% |
| 60 | -0.91 | -0.31 | -1.76% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | -0.00 | -0.25 | -0.15 | 0.24 | -0.14 | 0.05 | 0.13 | 0.12 | 0.25 | -0.22 | -0.10 | -0.17 | 0.33 | 0.05 | -0.12 | 0.14 | -0.06 | -0.13 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.95 | 2.45 | 0.97 | -0.83 | -4.73 | 2.58 | 1.80 |
| 2013 | -0.77 | -0.22 | -1.69 | 1.13 | -3.52 | 0.27 | -0.43 |
| 2014 | -0.87 | 0.05 | -1.94 | 0.79 | -5.82 | 0.73 | -0.12 |
| 2015 | -0.60 | -0.07 | -1.52 | -1.33 | -5.66 | -0.48 | -1.12 |
| 2016 | 0.40 | -0.19 | -1.83 | -0.58 | -5.56 | 0.36 | -0.37 |
| 2017 | 1.63 | 2.21 | 0.84 | 1.81 | -2.67 | 1.50 | 0.83 |
| 2018 | 0.42 | 0.68 | -0.80 | -0.78 | -5.30 | -0.72 | -1.48 |
| 2019 | -0.18 | -0.46 | -1.81 | -1.62 | -5.82 | 0.08 | -0.63 |
| 2020 | 0.20 | -0.86 | -1.69 | -0.69 | -3.43 | -1.78 | -2.30 |
| 2021 | 0.73 | -1.68 | -2.47 | -0.13 | -3.07 | -2.31 | -2.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.03

- Top 1% of name-days: 138% of the gross P&L (30% of the absolute contributions); top 10 names: 357%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against -0.06%).
- Against the market: long side -0.30% a year (Sharpe -0.15), short side 0.28% (Sharpe 0.13; positive = its names lagged the market); long share 1540%. Raw: long 7.53%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 810% | -0.47% | -0.44 | 0.19 |
| mid | -1053% | 0.61% | 0.44 | 0.25 |
| high | 343% | -0.20% | -0.10 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.168% | -290.6% | 588 |
| APHA@2018-11-02 |  | -0.152% | 262.2% | 143 |
| WDC@2004-01-02 | WDC | -0.128% | 221.6% | 2517 |
| MARA@2014-07-28 | MARA | 0.124% | -214.0% | 251 |
| SAVE@2011-05-26 | SAVE | 0.117% | -202.0% | 2412 |
| NVDA@2004-01-02 | NVDA | -0.117% | 201.5% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.114% | 196.8% | 985 |
| MSTR@2004-01-02 | MSTR | -0.099% | 170.6% | 2517 |
| APPY@2007-08-28 | RIOT | -0.097% | 167.7% | 439 |
| ACB@2018-10-23 | ACB | 0.091% | -156.6% | 337 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-06 | TLRY@2018-07-19 | TLRY | 0.05203 | 23.1% | 1.2043% | -208.5% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.03743 | 30.3% | 1.1353% | -196.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01023 | 68.6% | -0.7021% | 121.5% |  |
| 2020-04-06 | LYFT@2019-03-29 | LYFT | 0.03830 | 17.0% | 0.6493% | -112.4% |  |
| 2021-02-11 | ACB@2018-10-23 | ACB | -0.02691 | -23.5% | 0.6329% | -109.5% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.04542 | 11.9% | -0.5389% | 93.3% |  |
| 2020-11-10 | TLRY@2018-07-19 | TLRY | 0.02992 | -17.5% | -0.5244% | 90.8% |  |
| 2021-01-07 | APPY@2007-08-28 | RIOT | -0.02854 | 17.8% | -0.5092% | 88.1% |  |
| 2014-11-05 | ZU@2013-11-15 | ZU | -0.02326 | -21.7% | 0.5045% | -87.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00505 | 96.0% | -0.4850% | 83.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 95% of the gross P&L (52% of the absolute contributions); top 10 names: 94%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -1.44% against -1.56%).
- Against the market: long side 0.75% a year (Sharpe 0.18), short side -2.19% (Sharpe -0.48; positive = its names lagged the market); long share -53%. Raw: long 8.50%, short -10.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | -1.33% | -0.48 | 0.22 |
| mid | -9% | 0.13% | 0.04 | 0.26 |
| high | 23% | -0.36% | -0.09 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | -0.310% | 19.8% | 2515 |
| MLNX@2007-02-08 |  | -0.292% | 18.7% | 2095 |
| NVAX@2004-01-02 | NVAX | -0.276% | 17.7% | 984 |
| ESPR@2013-06-26 | ESPR | 0.252% | -16.1% | 1760 |
| IHP@2004-01-02 | DIN | -0.225% | 14.4% | 2515 |
| WYNN@2004-01-02 | WYNN | -0.219% | 14.0% | 2515 |
| SNX@2004-01-02 | SNX | -0.201% | 12.9% | 2515 |
| CMCSA@2004-01-02 | CMCSA | 0.198% | -12.7% | 2515 |
| ABM@2004-01-02 | ABM | -0.196% | 12.5% | 2515 |
| INTC@2004-01-02 | INTC | -0.194% | 12.5% | 2515 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.06069 | 52.1% | -3.1628% | 20.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03352 | 74.1% | 2.4851% | -16.0% |  |
| 2020-06-18 | ABM@2004-01-02 | ABM | -0.10105 | 20.0% | -2.0191% | 13.0% |  |
| 2020-03-18 | IHP@2004-01-02 | DIN | 0.04064 | -44.2% | -1.7968% | 11.5% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.05616 | 30.3% | 1.7035% | -10.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01476 | 114.4% | -1.6875% | 10.8% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.02775 | 57.2% | 1.5873% | -10.2% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.04208 | -35.8% | 1.5073% | -9.7% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.04110 | -36.0% | -1.4789% | 9.5% |  |
| 2020-08-03 | CODX@2017-07-12 | CODX | -0.05106 | 28.3% | -1.4466% | 9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.32 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **14,842**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
