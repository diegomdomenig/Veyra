# r2_pm64_dividend_month_premium__ctrl_hiyld_post10

Control: top-third yield payers, the post-ex leg alone (-1 for the 10 sessions from the actual ex-date).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 416% / 24% / -439% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0043 / -1.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.63 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.45% / -0.40% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.09 | 0.14 |
| residual Sharpe after momentum and reversal | 0.08 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | 0.14 |
| rank IC x 100 | -0.11 | 0.18 |
| IC t-stat | -1.07 | 2.07 |
| P&L t-stat, gross, unsmoothed | -0.32 | 0.47 |
| Sharpe, gross, best-net half-life | -0.39 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.09 | **0.08** | -0.15 | 0.00 | 0.19 |
| unsmoothed (h0) | -0.09 | 0.08 | -0.15 | 0.00 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.13 | -0.20 | -0.05 | 0.05 | -0.05 | -0.56 | 0.11 | -0.46 | -0.08 | 0.64 | 0.35 | 0.27 | 0.29 | -0.37 | 0.66 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.63 | -0.09 | -2.51% | 2.11% | 16.8% |
| 2 | -1.43 | -0.20 | -2.22% | 1.67% | 13.2% |
| 5 | -1.18 | -0.14 | -1.91% | 1.43% | 11.4% |
| 10 | -0.97 | -0.16 | -1.71% | 1.19% | 9.4% |
| 20 | -0.84 | -0.25 | -1.66% | 0.91% | 7.2% |
| 40 | -0.77 | -0.35 | -1.64% | 0.63% | 5.0% |
| 60 | -0.75 | -0.39 | -1.60% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | -0.14 | -0.09 | -0.01 | 0.03 | -0.00 | -0.03 | -0.04 | 0.02 | -0.00 | -0.04 | -0.04 | -0.11 | -0.18 | -0.14 | -0.13 | -0.14 | -0.12 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 1.08 | -1.03 | 1.08 | -1.03 | -0.52 | -1.15 |
| 2013 | -0.06 | 0.96 | -1.31 | 0.96 | -1.31 | -0.91 | -1.51 |
| 2014 | 0.09 | -0.29 | -2.49 | -0.29 | -2.49 | -0.40 | -1.00 |
| 2015 | 0.07 | -1.10 | -2.71 | -1.10 | -2.71 | -1.79 | -2.27 |
| 2016 | 0.34 | 0.60 | -1.14 | 0.60 | -1.14 | 2.13 | 1.77 |
| 2017 | -0.45 | -2.16 | -3.93 | -2.16 | -3.93 | -1.08 | -1.52 |
| 2018 | 0.26 | -1.07 | -2.73 | -1.07 | -2.73 | -0.63 | -1.04 |
| 2019 | -0.17 | 0.06 | -1.51 | 0.06 | -1.51 | -0.30 | -0.68 |
| 2020 | -0.40 | 0.19 | -0.67 | 0.19 | -0.67 | -0.92 | -1.12 |
| 2021 | -0.52 | 0.86 | -0.77 | 0.86 | -0.77 | -0.23 | -0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.09

- Top 1% of name-days: 416% of the gross P&L (24% of the absolute contributions); top 10 names: -439%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.17% against -0.15%).
- Against the market: long side -0.46% a year (Sharpe -0.14), short side 0.30% (Sharpe 0.12; positive = its names lagged the market); long share 294%. Raw: long 7.42%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | -0.22% | -0.24 | 0.32 |
| mid | 49% | -0.07% | -0.08 | 0.30 |
| high | -98% | 0.14% | 0.16 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAT@2004-01-02 | NAT | 0.094% | -64.4% | 1427 |
| BGS@2007-05-23 | BGS | 0.070% | -48.3% | 2517 |
| SU@2004-01-02 | SU | 0.070% | -48.1% | 2517 |
| HPQ@2004-01-02 | HPQ | 0.065% | -44.6% | 2517 |
| SSW@2005-08-09 | ATCO | 0.063% | -43.2% | 2517 |
| CPA@2005-12-15 | CPA | 0.059% | -40.7% | 2517 |
| RUTH@2005-08-09 | RUTH | 0.057% | -39.3% | 756 |
| SFL@2004-06-17 | SFL | 0.055% | -38.1% | 2517 |
| SIG@2004-11-16 | SIG | 0.053% | -36.8% | 2517 |
| NMRK@2017-12-15 | NMRK | 0.051% | -35.5% | 274 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-04-25 | CNSL@2005-07-22 | CNSL | -0.01003 | -34.2% | 0.3429% | -23.7% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00512 | 46.9% | -0.2398% | 16.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00295 | 73.1% | -0.2153% | 14.9% |  |
| 2013-10-29 | MSB@2004-01-02 | MSB | -0.01123 | 16.4% | -0.1840% | 12.7% |  |
| 2018-10-31 | SSW@2005-08-09 | SSW | -0.00827 | 22.0% | -0.1815% | 12.5% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | -0.00397 | -44.7% | 0.1772% | -12.2% |  |
| 2021-12-30 | VGR@2004-01-02 | VGR | 0.00504 | -34.1% | -0.1722% | 11.9% |  |
| 2020-03-24 | AL@2011-04-19 | AL | -0.00362 | 45.4% | -0.1644% | 11.3% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00189 | 85.2% | 0.1606% | -11.1% |  |
| 2020-03-18 | NMRK@2017-12-15 | NMRK | -0.00351 | -45.4% | 0.1593% | -11.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.19 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **59,054**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
