# r2_ow1_skill_trade_follow__conc

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); only CONC filers (10-60 positions).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 20% / -6% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.31 |
| residual Sharpe after momentum and reversal | 0.59 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.24 |
| rank IC x 100 | 0.09 | 0.03 |
| IC t-stat | 1.77 | 0.56 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.00 |
| Sharpe, gross, best-net half-life | 0.45 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.22 |
| best-net half-life | 2 | 5 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.49 | **0.59** | 0.00 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.49 | 0.59 | 0.00 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.02 | 0.03 | 0.01 | -0.02 | -0.02 | 0.12 | -0.04 | 0.01 | 0.00 | -0.04 | -0.02 | -0.04 | -0.03 | 0.02 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.49 | -0.21% | 0.79% | 6.3% |
| 2 | -0.07 | 0.45 | -0.12% | 0.63% | 5.0% |
| 5 | -0.09 | 0.39 | -0.15% | 0.56% | 4.4% |
| 10 | -0.16 | 0.29 | -0.27% | 0.51% | 4.0% |
| 20 | -0.26 | 0.16 | -0.44% | 0.46% | 3.6% |
| 40 | -0.38 | 0.02 | -0.63% | 0.41% | 3.3% |
| 60 | -0.38 | -0.01 | -0.66% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.06 | 0.05 | 0.05 | 0.04 | 0.04 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -1.53 | -2.31 | -1.53 | -2.31 | -1.44 | -2.09 |
| 2013 | 0.12 | 0.77 | 0.03 | 0.77 | 0.03 | 0.65 | 0.04 |
| 2014 | 0.28 | 2.07 | 1.31 | 2.07 | 1.31 | 1.87 | 1.22 |
| 2015 | 0.03 | -1.10 | -1.69 | -1.10 | -1.69 | -1.04 | -1.55 |
| 2016 | 0.15 | 0.63 | -0.01 | 0.63 | -0.01 | 0.62 | 0.06 |
| 2017 | -0.43 | -1.40 | -2.05 | -1.40 | -2.05 | -1.43 | -1.98 |
| 2018 | -0.03 | 1.00 | 0.28 | 1.00 | 0.28 | 1.15 | 0.53 |
| 2019 | 0.23 | 0.23 | -0.34 | 0.23 | -0.34 | 0.26 | -0.23 |
| 2020 | 0.38 | 2.38 | 1.89 | 2.38 | 1.89 | 2.20 | 1.79 |
| 2021 | 0.42 | 1.02 | 0.49 | 1.02 | 0.49 | 0.87 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.49

- Top 1% of name-days: 41% of the gross P&L (20% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.69% against 0.83%).
- Against the market: long side 0.76% a year (Sharpe 0.42), short side 0.06% (Sharpe 0.03; positive = its names lagged the market); long share 93%. Raw: long 8.61%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.05% | -0.04 | 0.33 |
| mid | 77% | 0.64% | 0.57 | 0.38 |
| high | 29% | 0.24% | 0.29 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.108% | 12.9% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.091% | 11.0% | 985 |
| CSIQ@2006-11-09 | CSIQ | -0.080% | -9.6% | 2142 |
| ZGNX@2010-11-23 | ZGNX | -0.066% | -7.9% | 1574 |
| CD@2004-01-02 | CAR | 0.065% | 7.9% | 2517 |
| GPAC@2015-10-29 | PRPL | -0.062% | -7.5% | 442 |
| PRTA@2012-12-21 | PRTA | -0.052% | -6.2% | 1911 |
| HOME@2016-08-04 |  | -0.052% | -6.2% | 670 |
| ACTY@2004-02-05 | ALTO | -0.051% | -6.2% | 630 |
| WLL@2004-01-02 | WLL | 0.051% | 6.1% | 2077 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00282 | 172.2% | -0.4850% | -5.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00181 | 230.9% | 0.4173% | 5.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00270 | 130.4% | -0.3521% | -4.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00303 | 110.5% | 0.3352% | 4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00161 | 199.7% | -0.3221% | -3.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00280 | 109.7% | 0.3069% | 3.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00270 | 103.9% | 0.2801% | 3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00186 | 146.0% | -0.2719% | -3.3% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00289 | 92.8% | 0.2679% | 3.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00243 | 108.0% | 0.2626% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.12 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **16,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
