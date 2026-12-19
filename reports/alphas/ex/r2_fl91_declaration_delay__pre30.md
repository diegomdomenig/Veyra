# r2_fl91_declaration_delay__pre30

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days until E + 30 (before the probable omission), ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN; post hoc.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.63 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.61 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 49% / 14% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0139 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.33.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.52 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.54 | 0.42 |
| residual Sharpe after momentum and reversal | 0.63 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.50 |
| rank IC x 100 | 0.35 | -0.02 |
| IC t-stat | 1.33 | -0.11 |
| P&L t-stat, gross, unsmoothed | 1.81 | 1.51 |
| Sharpe, gross, best-net half-life | 0.50 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.14 |
| best-net half-life | 60 | 2 |
| style R² | 0.25 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.62 | **0.63** | 0.09 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.54 | 0.55 | 0.06 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.10 | 0.04 | -0.01 | -0.09 | 0.41 | -0.02 | 0.26 | 0.06 | -0.32 | -0.22 | -0.21 | -0.16 | 0.23 | 0.25 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.54 | -1.15% | 3.96% | 31.4% |
| 2 | 0.13 | 0.62 | 0.62% | 2.05% | 16.3% |
| 5 | 0.11 | 0.50 | 0.39% | 1.29% | 10.2% |
| 10 | 0.15 | 0.49 | 0.46% | 0.85% | 6.7% |
| 20 | 0.15 | 0.45 | 0.39% | 0.57% | 4.5% |
| 40 | 0.19 | 0.46 | 0.41% | 0.40% | 3.2% |
| 60 | 0.24 | 0.50 | 0.48% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.22 | 0.28 | 0.26 | 0.36 | 0.23 | 0.32 | 0.41 | 0.52 | 0.55 | 0.28 | 0.31 | 0.44 | 0.50 | 0.53 | 0.55 | 0.72 | 0.65 | 0.49 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.25 | 0.65 | 0.08 | 0.50 | -0.39 | 1.84 | 1.57 |
| 2015 | 0.78 | 1.72 | 0.96 | 1.67 | 0.51 | 0.83 | 0.45 |
| 2016 | -0.18 | 0.58 | -0.11 | 0.44 | -0.60 | -0.31 | -0.70 |
| 2017 | 1.00 | 0.22 | -0.31 | 0.35 | -0.66 | 0.79 | 0.47 |
| 2018 | 0.31 | 0.63 | 0.07 | 0.95 | 0.24 | -0.40 | -0.77 |
| 2019 | -0.54 | -0.35 | -0.84 | -0.19 | -0.97 | -0.07 | -0.39 |
| 2020 | 0.58 | 1.81 | 1.39 | 0.86 | 0.24 | 1.06 | 0.86 |
| 2021 | 0.58 | 0.60 | -0.02 | 0.63 | -0.48 | 0.00 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.62

- Top 1% of name-days: -9% of the gross P&L (49% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.79% against 2.86%).
- Against the market: long side 0.13% a year (Sharpe 0.05), short side 2.44% (Sharpe 0.45; positive = its names lagged the market); long share 5%. Raw: long 5.99%, short -3.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.11% | 0.40 | 0.22 |
| mid | 25% | 0.71% | 0.22 | 0.24 |
| high | 36% | 1.04% | 0.37 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRE@2006-03-15 | GPRE | -0.532% | -18.6% | 1603 |
| XEC@2004-01-02 |  | -0.467% | -16.3% | 1829 |
| GVA@2004-01-02 | GVA | 0.421% | 14.7% | 1871 |
| PLCE@2004-01-02 | PLCE | 0.384% | 13.4% | 1871 |
| CHGO@2004-01-02 | BJRI | 0.370% | 13.0% | 1871 |
| CVI@2007-10-23 | CVI | -0.317% | -11.1% | 1871 |
| NAT@2004-01-02 | NAT | 0.304% | 10.6% | 806 |
| CRK@2004-01-02 | CRK | 0.241% | 8.4% | 224 |
| BBBY@2004-01-02 | BBBY | -0.222% | -7.7% | 1850 |
| EQT@2004-01-02 | EQT | 0.208% | 7.3% | 1871 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-23 | NAT@2004-01-02 | NAT | -0.36717 | -8.4% | 3.0990% | 10.8% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.07045 | 43.0% | -3.0282% | -10.6% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.07381 | -38.2% | 2.8186% | 9.9% |  |
| 2021-09-27 | XEC@2004-01-02 | XEC | -0.30036 | 8.4% | -2.5316% | -8.9% |  |
| 2020-03-24 | BYD@2004-01-02 | BYD | -0.10655 | 23.3% | -2.4864% | -8.7% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.06561 | -36.5% | 2.3960% | 8.4% |  |
| 2020-03-19 | CHGO@2004-01-02 | BJRI | -0.07822 | 25.4% | -1.9854% | -6.9% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.05562 | 35.3% | -1.9623% | -6.9% |  |
| 2020-03-18 | BYD@2004-01-02 | BYD | -0.06393 | -29.6% | 1.8898% | 6.6% |  |
| 2018-12-06 | PLCE@2004-01-02 | PLCE | -0.13945 | -13.4% | 1.8661% | 6.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 21% of the gross P&L (52% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 2.90% against 2.98%).
- Against the market: long side 0.49% a year (Sharpe 0.16), short side 2.37% (Sharpe 0.37; positive = its names lagged the market); long share 17%. Raw: long 6.50%, short -3.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.47% | 0.43 | 0.21 |
| mid | 4% | 0.11% | 0.03 | 0.22 |
| high | 47% | 1.41% | 0.39 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | 0.825% | 27.7% | 1776 |
| GPRE@2006-03-15 | GPRE | -0.802% | -26.9% | 1513 |
| CHGO@2004-01-02 | BJRI | 0.757% | 25.4% | 1776 |
| XEC@2004-01-02 |  | -0.685% | -23.0% | 1734 |
| BYD@2004-01-02 | BYD | -0.640% | -21.5% | 1776 |
| GVA@2004-01-02 | GVA | 0.382% | 12.8% | 1776 |
| ALV@2004-01-02 | ALV | 0.328% | 11.0% | 1776 |
| CRK@2004-01-02 | CRK | 0.263% | 8.8% | 217 |
| SIG@2004-11-16 | SIG | -0.261% | -8.7% | 1776 |
| NAT@2004-01-02 | NAT | 0.254% | 8.5% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | BYD@2004-01-02 | BYD | -0.27466 | 23.3% | -6.4094% | -21.5% |  |
| 2018-12-06 | PLCE@2004-01-02 | PLCE | -0.43343 | -13.4% | 5.8002% | 19.5% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.09028 | 43.0% | -3.8806% | -13.0% |  |
| 2020-12-15 | CWH@2016-10-07 | CWH | -0.27831 | 12.2% | -3.4048% | -11.4% |  |
| 2019-06-21 | KFY@2004-01-02 | KFY | -0.19343 | -17.5% | 3.3766% | 11.3% |  |
| 2021-09-27 | XEC@2004-01-02 | XEC | -0.39169 | 8.4% | -3.3014% | -11.1% |  |
| 2017-01-23 | NAT@2004-01-02 | NAT | -0.36724 | -8.4% | 3.0996% | 10.4% |  |
| 2021-09-15 | XEC@2004-01-02 | XEC | -0.40017 | 7.4% | -2.9726% | -10.0% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.07650 | -38.2% | 2.9211% | 9.8% |  |
| 2020-03-26 | BYD@2004-01-02 | BYD | -0.27224 | 10.0% | -2.7259% | -9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.08 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **76,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
