# r2_fq16_loss_firm_rd_driven__share_vs

__share sized by inverse volatility.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.06** |
| Sharpe, gross, unsmoothed | 1.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 13% / 28% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.45 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | 0.0061 / 3.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.87 |
| Sharpe, net, traded one session later | 0.90 |
| Sharpe, net of the cost model ($100M) | 0.31 |
| annual return, net of 5 bps | 3.95% |
| daily turnover | 4.6% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.55% / 1.16% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.06 | 0.88 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 1.06 | 0.88 |
| residual Sharpe after momentum and reversal | 1.02 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 0.97 |
| rank IC x 100 | 0.76 | 0.93 |
| IC t-stat | 4.45 | 4.74 |
| P&L t-stat, gross, unsmoothed | 2.98 | 2.55 |
| Sharpe, gross, best-net half-life | 1.06 | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 | 0.74 |
| best-net half-life | 2 | 5 |
| style R² | 0.20 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.06 | **1.02** | 0.32 | -0.04 | 0.10 |
| unsmoothed (h0) | 1.06 | 1.02 | 0.32 | -0.04 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | 0.09 | -0.00 | 0.01 | -0.04 | 0.27 | 0.05 | 0.28 | 0.03 | -0.24 | -0.29 | -0.14 | -0.25 | 0.26 | 0.20 | 1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.87 | 1.06 | 3.94% | 0.63% | 5.0% |
| 2 | 0.87 | 1.06 | 3.95% | 0.58% | 4.6% |
| 5 | 0.85 | 1.03 | 3.84% | 0.57% | 4.5% |
| 10 | 0.81 | 0.99 | 3.64% | 0.56% | 4.4% |
| 20 | 0.79 | 0.97 | 3.54% | 0.55% | 4.4% |
| 40 | 0.87 | 1.05 | 3.83% | 0.53% | 4.2% |
| 60 | 0.82 | 1.00 | 3.55% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.76 | 0.77 | 0.75 | 0.75 | 0.75 | 0.73 | 0.72 | 0.70 | 0.70 | 0.70 | 0.69 | 0.66 | 0.66 | 0.68 | 0.67 | 0.68 | 0.67 | 0.70 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.23 | 2.55 | 2.37 | 2.55 | 2.37 | 2.49 | 2.32 |
| 2013 | -0.19 | 0.86 | 0.64 | 0.86 | 0.64 | 0.75 | 0.54 |
| 2014 | 0.95 | 0.15 | -0.05 | 0.15 | -0.05 | 0.36 | 0.16 |
| 2015 | 0.45 | 2.25 | 2.04 | 2.25 | 2.04 | 2.25 | 2.05 |
| 2016 | -0.08 | -1.19 | -1.37 | -1.19 | -1.37 | -1.27 | -1.45 |
| 2017 | 0.50 | 0.52 | 0.31 | 0.52 | 0.31 | 0.66 | 0.45 |
| 2018 | 1.88 | 2.31 | 2.13 | 2.31 | 2.13 | 2.27 | 2.09 |
| 2019 | 0.25 | -0.66 | -0.86 | -0.66 | -0.86 | -0.75 | -0.95 |
| 2020 | 1.25 | 2.05 | 1.89 | 2.05 | 1.89 | 2.08 | 1.92 |
| 2021 | 1.41 | 1.11 | 0.91 | 1.11 | 0.91 | 1.11 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.06

- Top 1% of name-days: 18% of the gross P&L (13% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 4.98% against 4.81%).
- Against the market: long side 3.67% a year (Sharpe 0.67), short side 1.06% (Sharpe 0.23; positive = its names lagged the market); long share 78%. Raw: long 11.53%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.79% | 0.64 | 0.42 |
| mid | 21% | 1.02% | 0.39 | 0.33 |
| high | 42% | 2.00% | 0.90 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRM@2004-06-23 | CRM | 0.425% | 8.8% | 1043 |
| BSX@2004-01-02 | BSX | -0.298% | -6.2% | 792 |
| REGN@2004-01-02 | REGN | 0.277% | 5.8% | 137 |
| TQNT@2004-01-02 | TQNT | -0.229% | -4.8% | 496 |
| BMRN@2004-01-02 | BMRN | 0.223% | 4.6% | 2349 |
| ARBA@2004-01-02 | ARBA | 0.208% | 4.3% | 151 |
| SGEN@2004-01-02 | SGEN | 0.195% | 4.1% | 2412 |
| TIVO@2004-01-02 | TIVO | 0.191% | 4.0% | 228 |
| DYAX@2004-01-02 |  | 0.180% | 3.7% | 544 |
| ROKU@2017-09-28 | ROKU | 0.172% | 3.6% | 655 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01268 | 97.6% | -1.2379% | -2.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.01921 | 54.5% | -1.0458% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00752 | 130.4% | 0.9810% | 2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00809 | 120.1% | -0.9713% | -2.0% |  |
| 2013-07-01 | ONXX@2004-01-02 | ONXX | -0.01743 | 51.3% | -0.8937% | -1.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.01011 | 80.4% | -0.8129% | -1.7% |  |
| 2014-10-24 | DRIV@2004-01-02 | DRIV | 0.01647 | 47.6% | 0.7837% | 1.6% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.01946 | 39.7% | 0.7732% | 1.6% |  |
| 2014-02-14 | CRAY@2004-01-02 | CRAY | -0.01957 | 39.0% | -0.7633% | -1.6% |  |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | -0.01457 | -49.3% | 0.7178% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.55 | 1.79 |

## Trials

Trials in this window, every evaluation counted: **29,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
