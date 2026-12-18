# r2_lc11_passenger_rev__both_thr1_hold5

As both_thr1, held 5 sessions with weights 1, .6, .4, .3, .2.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.16 / -0.37 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.06 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -195% / 33% / -1251% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0030 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.23% / -0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.24 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.16 | -0.04 |
| residual Sharpe after momentum and reversal | -0.16 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | 0.28 |
| rank IC x 100 | 0.06 | 0.02 |
| IC t-stat | 0.32 | 0.12 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.11 |
| Sharpe, gross, best-net half-life | -0.30 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.61 |
| best-net half-life | 40 | 20 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.02 | **-0.16** | -0.02 | 0.15 | 0.06 |
| unsmoothed (h0) | -0.16 | -0.37 | 0.02 | 0.21 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | -0.04 | 0.04 | -0.04 | -0.02 | -0.26 | -0.07 | -0.07 | -0.15 | 0.11 | 0.13 | 0.10 | 0.11 | -0.08 | 0.11 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.47 | -0.16 | -8.19% | 7.39% | 58.7% |
| 2 | -1.62 | -0.02 | -4.45% | 4.15% | 32.9% |
| 5 | -1.23 | 0.02 | -2.84% | 2.64% | 21.0% |
| 10 | -0.98 | -0.01 | -2.00% | 1.74% | 13.8% |
| 20 | -0.88 | -0.13 | -1.61% | 1.13% | 9.0% |
| 40 | -0.88 | -0.30 | -1.56% | 0.78% | 6.2% |
| 60 | -0.88 | -0.38 | -1.59% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.12 | -0.16 | 0.05 | 0.19 | 0.07 | 0.11 | 0.14 | 0.09 | -0.03 | -0.19 | -0.16 | -0.04 | 0.16 | 0.05 | -0.17 | -0.08 | -0.17 | -0.01 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.83 | 2.98 | 1.50 | 1.07 | -1.74 | 2.35 | 1.62 |
| 2013 | -0.45 | -0.66 | -2.20 | 0.62 | -2.22 | 0.05 | -0.61 |
| 2014 | -1.02 | -0.16 | -2.01 | -0.16 | -3.89 | -0.15 | -0.99 |
| 2015 | -0.23 | -0.55 | -1.88 | -1.60 | -4.42 | -0.64 | -1.24 |
| 2016 | 0.88 | 0.12 | -1.44 | -0.25 | -3.09 | 0.21 | -0.42 |
| 2017 | 0.49 | 1.55 | 0.13 | 1.82 | -0.89 | 1.09 | 0.46 |
| 2018 | 0.60 | 0.82 | -0.57 | 0.02 | -2.38 | 0.41 | -0.33 |
| 2019 | 0.36 | -0.26 | -1.63 | -0.95 | -3.38 | 0.01 | -0.63 |
| 2020 | -1.49 | -0.51 | -1.40 | -0.33 | -1.90 | -1.47 | -1.95 |
| 2021 | 0.62 | -1.61 | -2.47 | -1.06 | -2.56 | -2.28 | -2.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.02

- Top 1% of name-days: -195% of the gross P&L (33% of the absolute contributions); top 10 names: -1251%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.13% against 0.05%).
- Against the market: long side -0.34% a year (Sharpe -0.17), short side 0.41% (Sharpe 0.19; positive = its names lagged the market); long share -438%. Raw: long 7.50%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -346% | -0.17% | -0.15 | 0.19 |
| mid | 814% | 0.40% | 0.29 | 0.25 |
| high | -368% | -0.18% | -0.09 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | 0.143% | 292.9% | 251 |
| NVDA@2004-01-02 | NVDA | -0.138% | -283.2% | 2517 |
| WDC@2004-01-02 | WDC | -0.127% | -261.3% | 2517 |
| RAD@2004-01-02 | RAD | 0.115% | 236.6% | 1488 |
| CCL@2004-01-02 | CCL | -0.115% | -235.0% | 2517 |
| APPY@2007-08-28 | RIOT | -0.114% | -234.6% | 439 |
| NVAX@2004-01-02 | NVAX | -0.104% | -214.2% | 985 |
| FRO@2004-01-02 | FRO | -0.091% | -186.1% | 926 |
| APHA@2018-11-02 |  | -0.090% | -184.8% | 143 |
| EBS@2006-11-15 | EBS | -0.089% | -181.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00773 | 108.3% | -0.8377% | -172.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01136 | 68.6% | -0.7794% | -160.1% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.01306 | -46.5% | 0.6074% | 124.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00629 | 96.0% | -0.6040% | -124.1% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01372 | 39.3% | -0.5389% | -110.7% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00829 | 60.6% | 0.5028% | 103.3% |  |
| 2020-03-09 | XEC@2004-01-02 | XEC | 0.01212 | -38.2% | -0.4630% | -95.1% |  |
| 2020-03-19 | WEN@2004-01-02 | WEN | -0.01010 | 42.7% | -0.4315% | -88.6% |  |
| 2019-12-06 | BLI@2004-01-02 | BIG | 0.01281 | 31.6% | 0.4046% | 83.1% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00802 | 48.9% | -0.3927% | -80.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 78% of the gross P&L (45% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.38% against -0.54%).
- Against the market: long side -0.69% a year (Sharpe -0.26), short side 0.23% (Sharpe 0.08; positive = its names lagged the market); long share 150%. Raw: long 7.11%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.13% | -0.08 | 0.20 |
| mid | 23% | -0.12% | -0.07 | 0.25 |
| high | 52% | -0.28% | -0.10 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAVE@2011-05-26 | SAVE | 0.196% | -36.1% | 2412 |
| WDC@2004-01-02 | WDC | -0.181% | 33.4% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.164% | -30.2% | 695 |
| NVAX@2004-01-02 | NVAX | -0.159% | 29.3% | 985 |
| KOSS@2004-01-02 | KOSS | -0.154% | 28.3% | 169 |
| NVDA@2004-01-02 | NVDA | -0.135% | 24.8% | 2517 |
| BKW@2012-06-20 | QSR | 0.130% | -24.0% | 2142 |
| KORS@2011-12-15 | CPRI | 0.128% | -23.5% | 2286 |
| GPRO@2014-06-26 | GPRO | -0.117% | 21.5% | 1244 |
| DALw@2007-04-26 | DAL | -0.111% | 20.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.02338 | 68.6% | -1.6045% | 29.6% |  |
| 2021-08-09 | AXSM@2015-11-19 | AXSM | -0.02933 | -46.5% | 1.3639% | -25.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.01122 | 108.3% | -1.2149% | 22.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01483 | 74.1% | 1.0997% | -20.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.01112 | 96.0% | -1.0675% | 19.7% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.01579 | 52.1% | -0.8227% | 15.2% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.01866 | -35.8% | 0.6682% | -12.3% |  |
| 2019-05-09 | RYAM@2014-06-30 | RYAM | 0.01789 | -33.7% | -0.6028% | 11.1% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01348 | -44.4% | 0.5990% | -11.0% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00965 | 60.6% | 0.5850% | -10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.09 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **14,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
