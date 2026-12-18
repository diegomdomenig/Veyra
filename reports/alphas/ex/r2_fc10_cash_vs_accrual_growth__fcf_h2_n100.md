# r2_fc10_cash_vs_accrual_growth__fcf_h2_n100

__fcf_h2_n50 with the count rule at 100 names.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.20** |
| Sharpe, gross, unsmoothed | 2.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.21 / 2.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.25 / 2.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0313 |
| IC information ratio, annualised | 7.36 |
| IC t-stat (Newey-West, 10 lags) | 7.02 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0313 / 7.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.38 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / -0.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 2% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.20 | 2.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.20 | 2.10 |
| residual Sharpe after momentum and reversal | 2.21 | 2.11 |
| Sharpe, gross, returns clipped at ±30% | 2.25 | 2.16 |
| rank IC x 100 | 3.13 | 3.06 |
| IC t-stat | 7.02 | 6.61 |
| P&L t-stat, gross, unsmoothed | 5.38 | 5.29 |
| Sharpe, gross, best-net half-life | 0.80 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.33 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.20 | **2.21** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 2.20 | 2.21 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.01 | 0.05 | -0.04 | 0.05 | 0.03 | 0.09 | -0.03 | -0.01 | -0.01 | 0.01 | -0.05 | 0.02 | 0.07 | 0.03 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 2.20 | -0.07% | 2.54% | 20.2% |
| 2 | 0.14 | 1.94 | 0.14% | 1.76% | 14.0% |
| 5 | 0.07 | 1.73 | 0.08% | 1.78% | 14.1% |
| 10 | -0.32 | 1.28 | -0.38% | 1.81% | 14.4% |
| 20 | -0.20 | 1.17 | -0.27% | 1.74% | 13.8% |
| 40 | 0.33 | 0.80 | 0.53% | 0.51% | 4.1% |
| 60 | 0.22 | 0.67 | 0.33% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 3.13 | 2.01 | 1.26 | 0.90 | 1.02 | 0.59 | 1.11 | 0.73 | 0.66 | 1.07 | 0.72 | -0.38 | -0.14 | 0.04 | 0.48 | 0.44 | 0.72 | 0.40 | 0.32 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.95 | 1.27 | -1.60 | 1.27 | -1.60 | 1.03 | 0.50 |
| 2013 | 4.73 | 3.16 | 0.75 | 3.16 | 0.75 | 0.35 | -0.26 |
| 2014 | 1.34 | 1.27 | -1.47 | 1.27 | -1.47 | 1.12 | 0.55 |
| 2015 | 2.54 | 1.84 | -0.54 | 1.84 | -0.54 | 2.60 | 1.99 |
| 2016 | 5.25 | 3.45 | 1.04 | 3.45 | 1.04 | 0.68 | 0.19 |
| 2017 | 7.34 | 4.86 | 3.13 | 4.86 | 3.13 | 1.47 | 1.02 |
| 2018 | 3.66 | 2.39 | 0.07 | 2.39 | 0.07 | 1.50 | 0.98 |
| 2019 | 2.71 | 2.83 | 0.39 | 2.83 | 0.39 | 1.23 | 0.76 |
| 2020 | 0.46 | 0.88 | -0.87 | 0.88 | -0.87 | -2.70 | -3.09 |
| 2021 | 0.46 | 0.08 | -2.16 | 0.08 | -2.16 | 2.61 | 2.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.20

- Top 1% of name-days: 21% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 2.25 (return a year 2.54% against 2.51%).
- Against the market: long side 1.54% a year (Sharpe 1.72), short side 0.97% (Sharpe 1.01; positive = its names lagged the market); long share 61%. Raw: long 2.10%, short 0.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.38% | 1.76 | 0.05 |
| mid | 22% | 0.56% | 0.84 | 0.05 |
| high | 23% | 0.57% | 0.87 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.068% | 2.7% | 50 |
| FOE@2004-01-02 | FOE | 0.055% | 2.2% | 56 |
| NOI@2004-01-02 | NOV | -0.053% | -2.1% | 61 |
| VNDA@2006-04-12 | VNDA | -0.048% | -1.9% | 46 |
| SPWRA@2008-09-30 | SPWR | 0.045% | 1.8% | 62 |
| ISIS@2004-01-02 | IONS | 0.045% | 1.8% | 76 |
| UNTD@2004-01-02 | UNTD | 0.042% | 1.7% | 21 |
| CRAY@2004-01-02 | CRAY | 0.038% | 1.5% | 36 |
| GOGO@2013-06-21 | GOGO | 0.038% | 1.5% | 34 |
| EPZM@2013-05-31 | EPZM | 0.038% | 1.5% | 44 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00500 | 95.9% | -0.4793% | -1.9% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.01865 | 16.5% | 0.3081% | 1.2% |  |
| 2021-08-12 | GEB@2004-01-02 | INO | -0.02186 | 13.3% | -0.2915% | -1.2% |  |
| 2018-10-30 | HEES@2006-01-31 | HEES | -0.02546 | 10.3% | -0.2629% | -1.0% |  |
| 2020-11-12 | ATRA@2014-10-16 | ATRA | 0.01648 | 15.1% | 0.2492% | 1.0% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | -0.00670 | -35.7% | 0.2390% | 1.0% |  |
| 2017-08-09 | STS@2004-01-02 | STS | 0.00674 | 35.4% | 0.2388% | 1.0% |  |
| 2020-11-09 | EB@2018-09-20 | EB | -0.00732 | 32.2% | -0.2357% | -0.9% |  |
| 2014-11-13 | KNDI@2008-03-18 | KNDI | -0.02043 | -10.7% | 0.2188% | 0.9% |  |
| 2018-02-12 | OLG@2004-01-02 | BRS | 0.02029 | 10.4% | 0.2111% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 5.27 | 2.54 | 2.66 |

## Trials

Trials in this window, every evaluation counted: **51,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
