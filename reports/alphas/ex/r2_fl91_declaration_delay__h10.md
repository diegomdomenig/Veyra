# r2_fl91_declaration_delay__h10

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 10 sessions after the flag starts; members only, others 0, sessions with no live name NaN; post hoc.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.63 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.63 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 46% / 15% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0100 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.50 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.33 | 0.21 |
| residual Sharpe after momentum and reversal | 0.63 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.52 |
| rank IC x 100 | 0.47 | -0.16 |
| IC t-stat | 1.82 | -0.75 |
| P&L t-stat, gross, unsmoothed | 1.17 | 0.76 |
| Sharpe, gross, best-net half-life | 0.51 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.14 |
| best-net half-life | 60 | 5 |
| style R² | 0.29 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.64 | **0.63** | 0.12 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.33 | 0.44 | 0.04 | -0.26 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.13 | 0.05 | -0.02 | -0.06 | 0.42 | -0.03 | 0.28 | 0.06 | -0.36 | -0.24 | -0.24 | -0.18 | 0.25 | 0.29 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.33 | -2.52% | 4.51% | 35.8% |
| 2 | 0.12 | 0.62 | 0.61% | 2.34% | 18.6% |
| 5 | 0.21 | 0.64 | 0.80% | 1.43% | 11.4% |
| 10 | 0.15 | 0.52 | 0.44% | 0.92% | 7.3% |
| 20 | 0.17 | 0.50 | 0.41% | 0.59% | 4.7% |
| 40 | 0.19 | 0.49 | 0.39% | 0.41% | 3.2% |
| 60 | 0.23 | 0.51 | 0.44% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.29 | 0.33 | 0.31 | 0.20 | 0.02 | 0.08 | 0.19 | 0.31 | 0.35 | 0.32 | 0.41 | 0.48 | 0.64 | 0.62 | 0.57 | 0.72 | 0.58 | 0.50 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.30 | 0.61 | 0.06 | -0.33 | -1.46 | 1.66 | 1.36 |
| 2015 | 0.87 | 1.90 | 1.26 | 1.87 | 0.48 | 0.94 | 0.53 |
| 2016 | -0.32 | 0.71 | 0.10 | 0.85 | -0.15 | -0.38 | -0.78 |
| 2017 | 1.62 | 0.22 | -0.27 | 0.24 | -0.82 | 0.63 | 0.27 |
| 2018 | 0.02 | 0.24 | -0.25 | 1.42 | 0.67 | -0.04 | -0.41 |
| 2019 | -0.59 | 0.01 | -0.38 | 0.14 | -0.53 | -0.02 | -0.34 |
| 2020 | 0.62 | 1.82 | 1.45 | -0.41 | -0.96 | 1.23 | 1.01 |
| 2021 | 1.31 | 0.39 | -0.20 | -0.03 | -1.22 | -0.19 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.64

- Top 1% of name-days: -27% of the gross P&L (46% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 2.35% against 2.42%).
- Against the market: long side 0.42% a year (Sharpe 0.17), short side 1.73% (Sharpe 0.37; positive = its names lagged the market); long share 19%. Raw: long 5.96%, short -3.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.06% | 0.47 | 0.22 |
| mid | 11% | 0.26% | 0.10 | 0.24 |
| high | 45% | 1.10% | 0.47 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GPRE@2006-03-15 | GPRE | -0.518% | -21.4% | 1621 |
| CHGO@2004-01-02 | BJRI | 0.395% | 16.3% | 1889 |
| BYD@2004-01-02 | BYD | -0.299% | -12.3% | 1889 |
| PLCE@2004-01-02 | PLCE | 0.289% | 11.9% | 1889 |
| CRK@2004-01-02 | CRK | 0.277% | 11.4% | 224 |
| GVA@2004-01-02 | GVA | 0.250% | 10.3% | 1889 |
| BBBY@2004-01-02 | BBBY | -0.234% | -9.7% | 1868 |
| IFSIA@2004-01-02 | TILE | 0.224% | 9.2% | 1889 |
| XEC@2004-01-02 |  | -0.223% | -9.2% | 1847 |
| PRGS@2004-01-02 | PRGS | 0.211% | 8.7% | 1889 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.08231 | 43.0% | -3.5380% | -14.6% |  |
| 2020-03-24 | BYD@2004-01-02 | BYD | -0.11730 | 23.3% | -2.7373% | -11.3% |  |
| 2020-03-18 | BYD@2004-01-02 | BYD | -0.06870 | -29.6% | 2.0309% | 8.4% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.05058 | -36.5% | 1.8474% | 7.6% |  |
| 2019-01-10 | BBBY@2004-01-02 | BBBY | -0.10726 | 16.6% | -1.7760% | -7.3% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.04631 | -38.2% | 1.7685% | 7.3% |  |
| 2021-01-15 | PRGS@2004-01-02 | PRGS | -0.16916 | -9.6% | 1.6185% | 6.7% |  |
| 2019-11-07 | EXPE@2005-08-09 | EXPE | -0.05861 | -27.4% | 1.6052% | 6.6% |  |
| 2018-08-02 | RRD@2004-03-01 | RRD | -0.08949 | -17.1% | 1.5323% | 6.3% |  |
| 2019-09-09 | GPRE@2006-03-15 | GPRE | -0.15727 | 8.6% | -1.3572% | -5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 3% of the gross P&L (53% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 2.50% against 2.15%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 2.07% (Sharpe 0.27; positive = its names lagged the market); long share -1%. Raw: long 4.72%, short -2.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.30% | 0.32 | 0.20 |
| mid | -53% | -1.13% | -0.18 | 0.21 |
| high | 92% | 1.99% | 0.50 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BYD@2004-01-02 | BYD | -1.078% | -50.0% | 1694 |
| PLCE@2004-01-02 | PLCE | 0.819% | 38.0% | 1694 |
| KFY@2004-01-02 | KFY | 0.462% | 21.5% | 1694 |
| WGO@2004-01-02 | WGO | 0.457% | 21.2% | 1694 |
| GPRE@2006-03-15 | GPRE | -0.418% | -19.4% | 1438 |
| CHGO@2004-01-02 | BJRI | 0.364% | 16.9% | 1694 |
| SIG@2004-11-16 | SIG | -0.324% | -15.0% | 1694 |
| TK@2004-01-02 | TK | 0.323% | 15.0% | 1017 |
| APA@2004-01-02 | APA | 0.310% | 14.4% | 1673 |
| NAT@2004-01-02 | NAT | 0.294% | 13.6% | 743 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.33212 | 43.0% | -14.2760% | -66.3% |  |
| 2020-03-24 | BYD@2004-01-02 | BYD | -0.27466 | 23.3% | -6.4094% | -29.8% |  |
| 2019-06-21 | KFY@2004-01-02 | KFY | -0.35867 | -17.5% | 6.2612% | 29.1% |  |
| 2018-12-06 | PLCE@2004-01-02 | PLCE | -0.43343 | -13.4% | 5.8002% | 27.0% |  |
| 2020-03-18 | BYD@2004-01-02 | BYD | -0.17248 | -29.6% | 5.0986% | 23.7% |  |
| 2020-03-18 | WGO@2004-01-02 | WGO | -0.17844 | -27.6% | 4.9242% | 22.9% |  |
| 2020-03-16 | BYD@2004-01-02 | BYD | -0.14929 | -29.3% | 4.3794% | 20.3% |  |
| 2020-12-15 | CWH@2016-10-07 | CWH | -0.27831 | 12.2% | -3.4048% | -15.8% |  |
| 2020-03-12 | BYD@2004-01-02 | BYD | -0.14384 | -21.7% | 3.1156% | 14.5% |  |
| 2017-01-23 | NAT@2004-01-02 | NAT | -0.36724 | -8.4% | 3.0996% | 14.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.21 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **75,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
