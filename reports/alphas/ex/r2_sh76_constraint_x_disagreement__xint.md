# r2_sh76_constraint_x_disagreement__xint

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the pure interaction: the product's cross-sectional residual (OLS among members, inputs winsorised) on xr(CI), DIS and their two hinges (doubt test).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.63** |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.74 / -0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.64 / -0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 12% / 33% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.49 |
| Sharpe, net, traded one session later | -1.22 |
| Sharpe, net of the cost model ($100M) | -1.73 |
| annual return, net of 5 bps | -1.71% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.45% / -0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.63 | -0.57 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.63 | -0.63 |
| residual Sharpe after momentum and reversal | -0.74 | -0.57 |
| Sharpe, gross, returns clipped at ±30% | -0.64 | -0.45 |
| rank IC x 100 | -0.07 | -0.04 |
| IC t-stat | -1.37 | -0.84 |
| P&L t-stat, gross, unsmoothed | -1.84 | -1.86 |
| Sharpe, gross, best-net half-life | -0.75 | -0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.21 | -0.98 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.63 | **-0.74** | 0.02 | 0.03 | 0.02 |
| unsmoothed (h0) | -0.63 | -0.74 | 0.02 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.01 | -0.00 | 0.09 | -0.08 | -0.08 | 0.04 | -0.05 | 0.17 | -0.02 | -0.13 | -0.08 | -0.10 | -0.04 | 0.10 | 0.09 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.49 | -0.63 | -2.73% | 1.79% | 14.2% |
| 2 | -1.91 | -0.73 | -2.12% | 1.05% | 8.3% |
| 5 | -1.76 | -0.83 | -2.00% | 0.81% | 6.4% |
| 10 | -1.63 | -0.86 | -1.92% | 0.66% | 5.2% |
| 20 | -1.46 | -0.83 | -1.83% | 0.54% | 4.3% |
| 40 | -1.29 | -0.78 | -1.74% | 0.44% | 3.5% |
| 60 | -1.21 | -0.75 | -1.71% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.07 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.08 | -0.07 | -0.07 | -0.07 | -0.08 | -0.07 | -0.07 | -0.07 | -0.07 | -0.07 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.42 | -1.56 | 0.42 | -1.56 | -1.40 | -1.93 |
| 2013 | -0.27 | -0.73 | -3.11 | -0.73 | -3.11 | -1.59 | -2.12 |
| 2014 | -0.07 | -0.29 | -2.40 | -0.29 | -2.40 | 1.06 | 0.57 |
| 2015 | -0.12 | 0.18 | -1.76 | 0.18 | -1.76 | 1.08 | 0.55 |
| 2016 | -0.49 | -3.15 | -5.12 | -3.15 | -5.12 | -3.02 | -3.49 |
| 2017 | -0.03 | -0.72 | -2.64 | -0.72 | -2.64 | -0.67 | -1.17 |
| 2018 | -0.11 | -1.57 | -3.69 | -1.57 | -3.69 | -1.86 | -2.40 |
| 2019 | -0.20 | -0.78 | -2.64 | -0.78 | -2.64 | -1.30 | -1.80 |
| 2020 | 0.30 | 0.57 | -0.98 | 0.57 | -0.98 | -0.41 | -0.83 |
| 2021 | 0.17 | -0.63 | -2.08 | -0.63 | -2.08 | -0.05 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.63

- Top 1% of name-days: 117% of the gross P&L (12% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe -0.64 (return a year -0.67% against -0.69%).
- Against the market: long side -0.09% a year (Sharpe -0.11), short side -0.60% (Sharpe -0.68; positive = its names lagged the market); long share 14%. Raw: long 7.77%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | -0.00% | -0.00 | 0.32 |
| mid | 74% | -0.51% | -0.70 | 0.35 |
| high | 26% | -0.18% | -0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | -0.059% | 8.5% | 1340 |
| STRP@2013-08-01 |  | -0.052% | 7.6% | 565 |
| ESPR@2013-06-26 | ESPR | 0.044% | -6.5% | 1762 |
| GME@2004-01-02 | GME | -0.034% | 4.9% | 2245 |
| GTT@2013-06-17 | GTT | -0.033% | 4.8% | 819 |
| OIS@2004-01-02 | OIS | -0.032% | 4.7% | 2075 |
| ALLK@2018-07-19 | ALLK | 0.032% | -4.6% | 610 |
| ZYNE@2015-08-05 | ZYNE | -0.032% | 4.6% | 632 |
| SAVE@2011-05-26 | SAVE | -0.032% | 4.6% | 2412 |
| RUBI@2014-04-02 | MGNI | -0.032% | 4.6% | 944 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00102 | 199.7% | -0.2033% | 3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00100 | 193.5% | 0.1940% | -2.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1895% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00107 | 171.6% | -0.1834% | 2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00109 | 151.2% | -0.1644% | 2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00101 | 146.0% | 0.1477% | -2.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00111 | 130.0% | -0.1446% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00085 | 145.0% | -0.1234% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1139% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00038 | 295.4% | -0.1122% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.08 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **79,039**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
