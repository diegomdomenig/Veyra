# r2_ma16_foreign_overnight_gap__c1on

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: close form split: six-country exposures times the overnight shocks of t-1 (the foreign sessions before t-1's US open), orthogonal to the stock's residual return of t-1.

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 11% / 18% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.70 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.21 |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -2.66 |
| annual return, net of 5 bps | -1.88% |
| daily turnover | 14.0% |
| cost-model cost a year | 4.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.66 |
| residual Sharpe after momentum and reversal | 0.69 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.63 |
| rank IC x 100 | 0.22 | 0.27 |
| IC t-stat | 2.70 | 2.36 |
| P&L t-stat, gross, unsmoothed | 2.16 | 2.07 |
| Sharpe, gross, best-net half-life | 0.08 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.10 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.69** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.69 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.15 | 0.11 | 0.03 | -0.01 | 0.02 | 0.22 | 0.13 | 0.13 | 0.04 | -0.14 | -0.18 | -0.23 | -0.17 | 0.10 | 0.12 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.21 | 0.67 | -15.16% | 15.88% | 126.0% |
| 2 | -6.33 | 0.42 | -9.62% | 10.00% | 79.3% |
| 5 | -4.28 | 0.24 | -6.55% | 6.67% | 52.9% |
| 10 | -3.11 | 0.08 | -4.79% | 4.66% | 37.0% |
| 20 | -2.15 | -0.01 | -3.45% | 3.19% | 25.3% |
| 40 | -1.43 | 0.03 | -2.38% | 2.18% | 17.3% |
| 60 | -1.10 | 0.08 | -1.88% | 1.76% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.00 | 0.02 | -0.06 | 0.05 | 0.05 | 0.09 | -0.02 | 0.10 | 0.07 | -0.03 | 0.02 | -0.15 | -0.01 | 0.08 | 0.07 | -0.07 | 0.05 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.04 | -15.59 | 0.04 | -15.59 | -0.70 | -2.37 |
| 2013 | 0.33 | 1.48 | -17.49 | 1.48 | -17.49 | -0.54 | -2.87 |
| 2014 | 0.09 | 0.46 | -15.23 | 0.46 | -15.23 | -0.72 | -2.56 |
| 2015 | 0.03 | 0.01 | -12.48 | 0.01 | -12.48 | 0.21 | -1.19 |
| 2016 | 0.08 | -0.49 | -9.87 | -0.49 | -9.87 | -1.65 | -3.44 |
| 2017 | 0.45 | 1.75 | -10.82 | 1.75 | -10.82 | -2.06 | -3.57 |
| 2018 | 0.06 | 0.30 | -12.46 | 0.30 | -12.46 | 0.92 | -0.29 |
| 2019 | 0.61 | 1.18 | -9.14 | 1.18 | -9.14 | -1.40 | -2.57 |
| 2020 | -0.01 | 0.53 | -6.52 | 0.53 | -6.52 | 2.12 | 1.54 |
| 2021 | 0.35 | 1.80 | -6.54 | 1.80 | -6.54 | 1.20 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 30% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.91% against 0.97%).
- Against the market: long side 1.06% a year (Sharpe 0.93), short side -0.10% (Sharpe -0.08; positive = its names lagged the market); long share 110%. Raw: long 8.94%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.40% | 0.49 | 0.30 |
| mid | 11% | 0.10% | 0.13 | 0.32 |
| high | 48% | 0.47% | 0.57 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVI@2007-10-23 | CVI | 0.037% | 3.8% | 2517 |
| GCO@2004-01-02 | GCO | 0.031% | 3.2% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.031% | 3.2% | 2517 |
| REGI@2012-01-19 | REGI | -0.029% | -3.0% | 1782 |
| MTDR@2012-02-02 | MTDR | 0.029% | 3.0% | 1677 |
| AIMT@2015-08-06 |  | -0.028% | -2.9% | 615 |
| RSC@2004-01-02 | REX | 0.027% | 2.8% | 1298 |
| UNFI@2004-01-02 | UNFI | 0.026% | 2.7% | 2517 |
| AL@2011-04-19 | AL | 0.025% | 2.6% | 2139 |
| AXE@2004-01-02 |  | 0.024% | 2.5% | 2133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1738% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1709% | 1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00115 | 146.0% | 0.1683% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00080 | 172.2% | 0.1382% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1126% | -1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00089 | 119.6% | 0.1065% | 1.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00140 | -64.1% | 0.0898% | 0.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00085 | 92.6% | 0.0789% | 0.8% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00142 | 55.2% | -0.0781% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00040 | 193.5% | -0.0777% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.21 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **34,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
