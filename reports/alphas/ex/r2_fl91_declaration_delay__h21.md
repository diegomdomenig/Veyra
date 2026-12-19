# r2_fl91_declaration_delay__h21

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 21 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.55 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 49% / -34% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0090 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.35.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.42 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.42 |
| residual Sharpe after momentum and reversal | 0.56 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.41 |
| rank IC x 100 | 0.54 | 0.03 |
| IC t-stat | 2.18 | 0.15 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.45 |
| Sharpe, gross, best-net half-life | 0.48 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.01 |
| best-net half-life | 60 | 2 |
| style R² | 0.24 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.56 | **0.56** | 0.11 | -0.06 | 0.02 |
| unsmoothed (h0) | 0.54 | 0.56 | 0.07 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.09 | 0.02 | 0.01 | -0.10 | 0.40 | -0.02 | 0.24 | 0.05 | -0.29 | -0.21 | -0.19 | -0.15 | 0.21 | 0.24 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.54 | -0.95% | 3.65% | 29.0% |
| 2 | 0.09 | 0.56 | 0.39% | 1.88% | 14.9% |
| 5 | 0.17 | 0.54 | 0.63% | 1.19% | 9.5% |
| 10 | 0.16 | 0.47 | 0.50% | 0.81% | 6.4% |
| 20 | 0.15 | 0.43 | 0.38% | 0.55% | 4.4% |
| 40 | 0.18 | 0.44 | 0.42% | 0.40% | 3.1% |
| 60 | 0.23 | 0.48 | 0.50% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.32 | 0.35 | 0.31 | 0.41 | 0.17 | 0.29 | 0.31 | 0.54 | 0.53 | 0.36 | 0.39 | 0.41 | 0.49 | 0.44 | 0.59 | 0.72 | 0.61 | 0.51 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.66 | 0.55 | 0.02 | 0.29 | -0.54 | 2.02 | 1.76 |
| 2015 | 1.27 | 1.31 | 0.65 | 1.09 | 0.00 | 0.70 | 0.35 |
| 2016 | 0.37 | 0.73 | 0.05 | 0.36 | -0.69 | -0.15 | -0.52 |
| 2017 | 0.88 | 0.24 | -0.31 | 0.05 | -0.88 | 0.83 | 0.54 |
| 2018 | 0.62 | 0.74 | 0.19 | 1.20 | 0.54 | -0.50 | -0.85 |
| 2019 | -1.02 | -0.73 | -1.21 | -0.31 | -1.07 | -0.10 | -0.40 |
| 2020 | 0.63 | 2.10 | 1.68 | 1.09 | 0.43 | 0.89 | 0.70 |
| 2021 | 0.90 | 0.18 | -0.36 | 0.99 | 0.06 | 0.04 | -0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.56

- Top 1% of name-days: -28% of the gross P&L (49% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 2.40% against 2.45%).
- Against the market: long side 0.43% a year (Sharpe 0.16), short side 1.74% (Sharpe 0.33; positive = its names lagged the market); long share 20%. Raw: long 6.16%, short -3.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.17% | 0.43 | 0.22 |
| mid | 6% | 0.15% | 0.05 | 0.24 |
| high | 46% | 1.13% | 0.44 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWH@2016-10-07 | CWH | -0.513% | -20.9% | 1058 |
| GVA@2004-01-02 | GVA | 0.483% | 19.7% | 1894 |
| GPRE@2006-03-15 | GPRE | -0.456% | -18.6% | 1621 |
| XEC@2004-01-02 |  | -0.337% | -13.7% | 1852 |
| CVI@2007-10-23 | CVI | -0.302% | -12.3% | 1894 |
| NAT@2004-01-02 | NAT | 0.259% | 10.6% | 816 |
| PLCE@2004-01-02 | PLCE | 0.256% | 10.5% | 1894 |
| CHGO@2004-01-02 | BJRI | 0.239% | 9.8% | 1894 |
| WTI@2005-01-28 | WTI | -0.231% | -9.4% | 538 |
| BBBY@2004-01-02 | BBBY | -0.226% | -9.2% | 1873 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.05902 | 43.0% | -2.5370% | -10.4% |  |
| 2021-01-12 | CWH@2016-10-07 | CWH | -0.27046 | 9.3% | -2.5046% | -10.2% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.06935 | 35.3% | -2.4469% | -10.0% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.06243 | -38.2% | 2.3839% | 9.7% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.05850 | -36.5% | 2.1363% | 8.7% |  |
| 2021-09-27 | XEC@2004-01-02 | XEC | -0.24436 | 8.4% | -2.0596% | -8.4% |  |
| 2018-08-02 | RRD@2004-03-01 | RRD | -0.10682 | -17.1% | 1.8292% | 7.5% |  |
| 2019-01-10 | BBBY@2004-01-02 | BBBY | -0.10641 | 16.6% | -1.7620% | -7.2% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.05891 | -29.7% | 1.7522% | 7.2% |  |
| 2017-01-23 | NAT@2004-01-02 | NAT | -0.20757 | -8.4% | 1.7519% | 7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: -7% of the gross P&L (51% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.90% against 2.88%).
- Against the market: long side 1.14% a year (Sharpe 0.39), short side 1.50% (Sharpe 0.24; positive = its names lagged the market); long share 43%. Raw: long 6.84%, short -3.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.01% | 0.31 | 0.21 |
| mid | 16% | 0.46% | 0.13 | 0.23 |
| high | 49% | 1.41% | 0.40 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLCE@2004-01-02 | PLCE | 0.729% | 25.3% | 1833 |
| XEC@2004-01-02 |  | -0.609% | -21.1% | 1791 |
| GVA@2004-01-02 | GVA | 0.550% | 19.1% | 1833 |
| GPRE@2006-03-15 | GPRE | -0.462% | -16.0% | 1565 |
| CAH@2004-01-02 | CAH | -0.272% | -9.4% | 1833 |
| NAT@2004-01-02 | NAT | 0.254% | 8.8% | 796 |
| SIG@2004-11-16 | SIG | -0.251% | -8.7% | 1833 |
| CVI@2007-10-23 | CVI | -0.248% | -8.6% | 1833 |
| MOV@2004-01-02 | MOV | -0.246% | -8.5% | 1833 |
| GMRK@2004-01-02 | GLF | -0.230% | -8.0% | 392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-12-06 | PLCE@2004-01-02 | PLCE | -0.43343 | -13.4% | 5.8002% | 20.1% |  |
| 2021-09-27 | XEC@2004-01-02 | XEC | -0.39169 | 8.4% | -3.3014% | -11.5% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.07242 | 43.0% | -3.1130% | -10.8% |  |
| 2017-01-23 | NAT@2004-01-02 | NAT | -0.36724 | -8.4% | 3.0996% | 10.8% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.08429 | 35.3% | -2.9741% | -10.3% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.06338 | -38.2% | 2.4203% | 8.4% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.07741 | -29.7% | 2.3024% | 8.0% |  |
| 2020-12-15 | CWH@2016-10-07 | CWH | -0.18253 | 12.2% | -2.2330% | -7.8% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.06054 | -36.5% | 2.2108% | 7.7% |  |
| 2019-06-21 | KFY@2004-01-02 | KFY | -0.12226 | -17.5% | 2.1343% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.31 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **75,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
