# r2_ow1_skill_trade_follow__tb_h42_late

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, live 42 sessions from the 6th session after disclosure (copycat test).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.87 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.81 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 19% / 11% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.91 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 5.7% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.67 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.75 | 0.61 |
| residual Sharpe after momentum and reversal | 0.87 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.69 |
| rank IC x 100 | 0.16 | 0.14 |
| IC t-stat | 2.91 | 2.52 |
| P&L t-stat, gross, unsmoothed | 2.44 | 1.99 |
| Sharpe, gross, best-net half-life | 0.68 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.78 | **0.87** | -0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.75 | 0.83 | -0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.06 | 0.05 | 0.00 | -0.02 | -0.04 | 0.09 | -0.04 | -0.01 | 0.01 | -0.00 | 0.02 | -0.01 | -0.07 | 0.02 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.75 | -1.11% | 2.09% | 16.6% |
| 2 | -0.18 | 0.77 | -0.29% | 1.26% | 10.0% |
| 5 | 0.02 | 0.78 | 0.04% | 0.93% | 7.4% |
| 10 | 0.05 | 0.68 | 0.08% | 0.72% | 5.7% |
| 20 | -0.01 | 0.53 | -0.01% | 0.57% | 4.5% |
| 40 | -0.02 | 0.45 | -0.03% | 0.47% | 3.7% |
| 60 | 0.03 | 0.47 | 0.05% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.18 | 0.20 | 0.19 | 0.17 | 0.19 | 0.16 | 0.17 | 0.16 | 0.13 | 0.14 | 0.13 | 0.14 | 0.16 | 0.18 | 0.20 | 0.15 | 0.14 | 0.16 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.08 | -0.96 | -0.06 | -1.76 | 0.08 | -0.64 |
| 2013 | 0.17 | 2.20 | 1.29 | 2.06 | 0.28 | 2.05 | 1.31 |
| 2014 | 0.58 | 2.80 | 1.94 | 3.29 | 1.71 | 2.35 | 1.61 |
| 2015 | 0.39 | 0.28 | -0.48 | -0.35 | -1.78 | 0.12 | -0.51 |
| 2016 | 0.27 | -0.38 | -1.15 | 0.49 | -0.85 | -0.32 | -0.98 |
| 2017 | -0.13 | -0.78 | -1.59 | -1.10 | -2.53 | -0.81 | -1.50 |
| 2018 | 0.05 | 1.36 | 0.54 | 1.32 | -0.25 | 1.09 | 0.41 |
| 2019 | 0.37 | 0.44 | -0.27 | 0.75 | -0.54 | 0.07 | -0.51 |
| 2020 | 0.08 | 1.36 | 0.74 | 1.08 | -0.13 | 1.54 | 1.02 |
| 2021 | 0.08 | 0.82 | 0.15 | 0.50 | -0.84 | 0.73 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.78

- Top 1% of name-days: 42% of the gross P&L (19% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.19% against 1.22%).
- Against the market: long side 0.40% a year (Sharpe 0.26), short side 0.80% (Sharpe 0.49; positive = its names lagged the market); long share 34%. Raw: long 8.26%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.03 | 0.34 |
| mid | 63% | 0.77% | 0.72 | 0.37 |
| high | 34% | 0.42% | 0.53 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.081% | 6.6% | 943 |
| ZGNX@2010-11-23 | ZGNX | -0.076% | -6.3% | 1574 |
| NVAX@2004-01-02 | NVAX | 0.062% | 5.1% | 985 |
| GME@2004-01-02 | GME | 0.060% | 5.0% | 2285 |
| SM@2004-01-02 | SM | 0.059% | 4.8% | 2307 |
| SONO@2018-08-02 | SONO | 0.053% | 4.3% | 610 |
| GPRE@2006-03-15 | GPRE | -0.051% | -4.2% | 1869 |
| CSIQ@2006-11-09 | CSIQ | -0.050% | -4.1% | 2142 |
| BWS@2004-01-02 | CAL | -0.048% | -3.9% | 2517 |
| VECO@2004-01-02 | VECO | 0.045% | 3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00263 | 172.2% | -0.4529% | -3.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00277 | 103.9% | 0.2883% | 2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00245 | 112.4% | 0.2750% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00160 | 171.6% | -0.2738% | -2.2% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00348 | 72.0% | -0.2506% | -2.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00231 | 103.9% | 0.2401% | 2.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00275 | 85.8% | -0.2362% | -1.9% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00244 | 92.8% | 0.2261% | 1.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00257 | 85.3% | 0.2189% | 1.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00289 | 74.3% | 0.2148% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 51% of the gross P&L (20% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.17% against 1.23%).
- Against the market: long side 0.51% a year (Sharpe 0.31), short side 0.69% (Sharpe 0.40; positive = its names lagged the market); long share 42%. Raw: long 8.37%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.34 |
| mid | 64% | 0.78% | 0.69 | 0.37 |
| high | 34% | 0.42% | 0.51 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.086% | 7.0% | 943 |
| ZGNX@2010-11-23 | ZGNX | -0.074% | -6.0% | 1574 |
| CSIQ@2006-11-09 | CSIQ | -0.066% | -5.4% | 2142 |
| GPRE@2006-03-15 | GPRE | -0.062% | -5.0% | 1869 |
| SONO@2018-08-02 | SONO | 0.060% | 4.9% | 610 |
| MAXR@2017-10-10 | MAXR | 0.054% | 4.4% | 756 |
| SM@2004-01-02 | SM | 0.046% | 3.7% | 2307 |
| INSM@2004-01-02 | INSM | 0.046% | 3.7% | 2055 |
| BWS@2004-01-02 | CAL | -0.046% | -3.7% | 2517 |
| LXU@2004-01-02 | LXU | 0.043% | 3.5% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00263 | 172.2% | -0.4522% | -3.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00253 | 112.4% | 0.2846% | 2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00250 | 103.9% | 0.2601% | 2.1% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00346 | -72.3% | -0.2503% | -2.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00270 | 92.5% | -0.2501% | -2.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00251 | 92.8% | 0.2331% | 1.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00221 | 103.9% | 0.2299% | 1.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00266 | 85.3% | 0.2268% | 1.8% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00303 | 74.3% | 0.2253% | 1.8% |  |
| 2015-07-27 | RJET@2004-05-27 | RJET | -0.00386 | -55.6% | 0.2150% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.28 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **18,426**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
