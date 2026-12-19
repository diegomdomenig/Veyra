# r2_an1_rc_quiet_signed__dn

Down leg: quiet downgrades only, DECAY 21, every other universe name at 0 (ungated rank).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.31 / -0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.16 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1002% / 26% / -66% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.15 | -0.07 |
| residual Sharpe after momentum and reversal | -0.31 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.08 |
| rank IC x 100 | 0.03 | -0.08 |
| IC t-stat | 0.22 | -0.66 |
| P&L t-stat, gross, unsmoothed | -0.48 | -0.22 |
| Sharpe, gross, best-net half-life | -0.25 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.15 | **-0.31** | 0.11 | 0.04 | 0.07 |
| unsmoothed (h0) | -0.15 | -0.31 | 0.11 | 0.04 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.02 | 0.18 | -0.15 | 0.19 | -0.11 | 0.36 | -0.16 | 0.30 | -0.08 | -0.23 | -0.23 | -0.20 | -0.24 | 0.22 | 0.29 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | -0.15 | -2.11% | 1.59% | 12.6% |
| 2 | -1.09 | -0.35 | -2.01% | 1.12% | 8.9% |
| 5 | -1.10 | -0.44 | -1.94% | 0.92% | 7.3% |
| 10 | -1.08 | -0.47 | -1.77% | 0.74% | 5.9% |
| 20 | -0.97 | -0.43 | -1.48% | 0.57% | 4.5% |
| 40 | -0.80 | -0.34 | -1.19% | 0.44% | 3.5% |
| 60 | -0.67 | -0.25 | -1.02% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.03 | 0.07 | 0.03 | 0.07 | 0.10 | 0.10 | 0.12 | 0.10 | 0.12 | 0.11 | 0.08 | 0.09 | 0.11 | 0.11 | 0.12 | 0.17 | 0.12 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 0.26 | -0.77 | 0.26 | -0.77 | -1.35 | -1.72 |
| 2013 | -0.38 | 2.09 | 0.58 | 2.09 | 0.58 | 1.31 | 0.69 |
| 2014 | 0.51 | -0.19 | -1.36 | -0.19 | -1.36 | 0.87 | 0.38 |
| 2015 | -0.69 | 0.16 | -0.82 | 0.16 | -0.82 | 0.93 | 0.51 |
| 2016 | -0.18 | -0.91 | -1.87 | -0.91 | -1.87 | -1.78 | -2.11 |
| 2017 | 0.27 | 0.12 | -0.98 | 0.12 | -0.98 | 1.12 | 0.64 |
| 2018 | 0.38 | -0.68 | -1.70 | -0.68 | -1.70 | -2.60 | -3.09 |
| 2019 | 0.27 | 0.06 | -0.92 | 0.06 | -0.92 | -0.30 | -0.81 |
| 2020 | 0.21 | -1.34 | -1.99 | -1.34 | -1.99 | 0.10 | -0.24 |
| 2021 | 0.12 | 0.53 | -0.46 | 0.53 | -0.46 | 0.31 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.15

- Top 1% of name-days: 1002% of the gross P&L (26% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.29% against -0.28%).
- Against the market: long side -0.37% a year (Sharpe -0.28), short side 0.11% (Sharpe 0.05; positive = its names lagged the market); long share 144%. Raw: long 7.49%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | 0.01% | 0.01 | 0.21 |
| mid | 35% | -0.10% | -0.07 | 0.32 |
| high | 69% | -0.19% | -0.13 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADS@2004-01-02 | ADS | 0.107% | -38.6% | 2517 |
| RUN@2015-08-05 | RUN | 0.085% | -30.5% | 1300 |
| AEOS@2004-01-02 | AEO | 0.082% | -29.3% | 2517 |
| RRC@2004-01-02 | RRC | -0.075% | 26.9% | 2330 |
| URI@2004-01-02 | URI | -0.072% | 25.9% | 2517 |
| SAVE@2011-05-26 | SAVE | -0.063% | 22.7% | 2412 |
| CSOD@2011-03-17 |  | 0.060% | -21.5% | 2392 |
| SGRY@2015-10-01 | SGRY | 0.059% | -21.2% | 464 |
| JWN@2004-01-02 | JWN | 0.058% | -20.8% | 2517 |
| ALB@2004-01-02 | ALB | -0.057% | 20.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00272 | 199.7% | -0.5433% | 19.5% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00652 | 59.3% | -0.3868% | 13.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00286 | 130.4% | -0.3735% | 13.4% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00611 | 57.4% | -0.3507% | 12.6% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | -0.00441 | 60.5% | -0.2671% | 9.6% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.00642 | -41.1% | 0.2640% | -9.5% |  |
| 2015-08-17 | ZU@2013-11-15 | ZU | -0.00537 | 49.1% | -0.2636% | 9.5% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | -0.00495 | 51.8% | -0.2562% | 9.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00173 | 146.0% | 0.2524% | -9.1% |  |
| 2021-11-30 | TGTX@2013-05-30 | TGTX | -0.00687 | -34.9% | 0.2401% | -8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.06 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **87,985**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
