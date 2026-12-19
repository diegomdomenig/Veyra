# r2_an14_rc_valuation_vs_fundamental__muted_vrev0

As muted_vrev with the stricter cut a * z1530[k] < 0.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.57 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.95 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -2.78 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 30.2% |
| cost-model cost a year | 18.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.90% / 1.57% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.95 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.95 |
| residual Sharpe after momentum and reversal | 0.76 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.97 |
| rank IC x 100 | 0.11 | 0.14 |
| IC t-stat | 2.57 | 3.06 |
| P&L t-stat, gross, unsmoothed | 2.95 | 3.27 |
| Sharpe, gross, best-net half-life | 0.86 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.30 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.76** | 0.06 | 0.15 | 0.01 |
| unsmoothed (h0) | 0.86 | 0.76 | 0.06 | 0.15 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.07 | 0.07 | -0.01 | 0.01 | -0.02 | 0.05 | -0.11 | -0.01 | -0.04 | -0.04 | 0.01 | -0.04 | -0.00 | 0.01 | 0.03 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.86 | 0.41% | 3.81% | 30.2% |
| 2 | -0.07 | 0.47 | -0.32% | 2.25% | 17.8% |
| 5 | -0.18 | 0.28 | -0.70% | 1.58% | 12.6% |
| 10 | -0.20 | 0.22 | -0.67% | 1.13% | 9.0% |
| 20 | -0.19 | 0.19 | -0.52% | 0.78% | 6.2% |
| 40 | -0.14 | 0.21 | -0.32% | 0.55% | 4.4% |
| 60 | -0.08 | 0.26 | -0.18% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.06 | 0.03 | 0.01 | 0.01 | 0.04 | 0.05 | 0.04 | -0.01 | 0.03 | 0.02 | 0.03 | 0.04 | -0.01 | -0.02 | -0.02 | -0.02 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.07 | -0.87 | -0.07 | -0.87 | -0.07 | -0.87 |
| 2013 | 0.23 | 1.44 | 0.46 | 1.44 | 0.46 | 1.44 | 0.46 |
| 2014 | 0.08 | 0.34 | -0.51 | 0.34 | -0.51 | 0.34 | -0.51 |
| 2015 | 0.29 | 1.92 | 1.14 | 1.92 | 1.14 | 1.92 | 1.14 |
| 2016 | -0.02 | 0.35 | -0.50 | 0.35 | -0.50 | 0.35 | -0.50 |
| 2017 | 0.17 | 0.59 | -0.11 | 0.59 | -0.11 | 0.59 | -0.11 |
| 2018 | 0.24 | 0.89 | 0.11 | 0.89 | 0.11 | 0.89 | 0.11 |
| 2019 | 0.17 | 0.92 | 0.07 | 0.92 | 0.07 | 0.92 | 0.07 |
| 2020 | 0.07 | 1.24 | 0.58 | 1.24 | 0.58 | 1.24 | 0.58 |
| 2021 | 0.02 | 1.03 | 0.33 | 1.03 | 0.33 | 1.03 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 4.47% against 4.47%).
- Against the market: long side 2.90% a year (Sharpe 0.63), short side 1.57% (Sharpe 0.36; positive = its names lagged the market); long share 65%. Raw: long 10.80%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.53% | 0.26 | 0.09 |
| mid | 19% | 0.86% | 0.26 | 0.27 |
| high | 69% | 3.08% | 0.76 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | 0.266% | 6.0% | 343 |
| TRGP@2010-12-07 | TRGP | 0.254% | 5.7% | 243 |
| OIS@2004-01-02 | OIS | -0.252% | -5.6% | 220 |
| EV@2004-01-02 | EV | 0.232% | 5.2% | 126 |
| SWN@2004-01-02 | SWN | 0.230% | 5.1% | 300 |
| APC@2004-01-02 | APC | -0.213% | -4.8% | 383 |
| HUN@2005-02-11 | HUN | 0.206% | 4.6% | 135 |
| OXY@2004-01-02 | OXY | -0.205% | -4.6% | 533 |
| NE@2004-01-02 | NE | -0.204% | -4.6% | 277 |
| GOOS@2017-03-16 | GOOS | -0.199% | -4.5% | 64 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.03662 | -46.1% | -1.6898% | -3.8% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.03265 | 48.1% | 1.5718% | 3.5% |  |
| 2017-09-07 | BCRX@2004-01-02 | BCRX | 0.06608 | 20.4% | 1.3455% | 3.0% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.02731 | 48.9% | 1.3353% | 3.0% |  |
| 2012-09-24 | QSC@2004-01-02 | QCOR | -0.03581 | -36.7% | 1.3135% | 2.9% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.02148 | 59.8% | -1.2841% | -2.9% |  |
| 2019-08-30 | ULTA@2007-10-25 | ULTA | -0.03997 | -29.6% | 1.1812% | 2.6% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | 0.02408 | -48.8% | -1.1751% | -2.6% |  |
| 2017-04-25 | WIX@2013-11-06 | WIX | -0.09798 | 11.8% | -1.1515% | -2.6% |  |
| 2020-09-28 | WPXw@2011-12-12 | WPX | 0.06514 | 16.4% | 1.0710% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.09 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **90,365**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
