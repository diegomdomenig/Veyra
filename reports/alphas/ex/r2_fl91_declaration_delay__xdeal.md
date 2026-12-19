# r2_fl91_declaration_delay__xdeal

FL91 dividend declaration delay: for regular payers (>= 6 dated regular declarations in the last 630 sessions, SD of year-over-year date shifts under 6 days), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN; 0 in open target deal spells.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.46 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 36% / 83% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0034 / -0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.30 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | 0.46 | 0.29 |
| residual Sharpe after momentum and reversal | 0.46 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.26 |
| rank IC x 100 | 0.37 | -0.16 |
| IC t-stat | 1.50 | -0.82 |
| P&L t-stat, gross, unsmoothed | 1.57 | 1.01 |
| Sharpe, gross, best-net half-life | 0.56 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.46** | 0.26 | -0.01 | 0.16 |
| unsmoothed (h0) | 0.46 | 0.48 | 0.11 | -0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.09 | -0.01 | 0.03 | -0.07 | 0.37 | 0.01 | 0.22 | 0.03 | -0.24 | -0.20 | -0.17 | -0.16 | 0.19 | 0.18 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.46 | -0.69% | 2.69% | 21.4% |
| 2 | 0.13 | 0.49 | 0.60% | 1.41% | 11.2% |
| 5 | 0.16 | 0.42 | 0.68% | 0.96% | 7.6% |
| 10 | 0.14 | 0.37 | 0.57% | 0.69% | 5.5% |
| 20 | 0.20 | 0.40 | 0.70% | 0.50% | 4.0% |
| 40 | 0.32 | 0.50 | 0.97% | 0.38% | 3.0% |
| 60 | 0.38 | 0.56 | 1.11% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.23 | 0.19 | 0.27 | 0.42 | 0.39 | 0.40 | 0.48 | 0.54 | 0.55 | 0.45 | 0.35 | 0.47 | 0.49 | 0.47 | 0.35 | 0.45 | 0.35 | 0.27 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.22 | 2.29 | 2.14 | 0.60 | -0.12 | 2.29 | 2.14 |
| 2015 | 0.42 | 0.25 | -0.01 | 1.54 | 0.81 | 0.25 | -0.01 |
| 2016 | 0.70 | -0.00 | -0.32 | 0.89 | 0.05 | -0.00 | -0.32 |
| 2017 | 1.35 | 0.60 | 0.41 | 0.27 | -0.39 | 0.60 | 0.41 |
| 2018 | 0.14 | 0.18 | -0.06 | 0.46 | -0.31 | 0.18 | -0.06 |
| 2019 | -1.70 | -0.57 | -0.78 | -0.26 | -0.86 | -0.57 | -0.78 |
| 2020 | 0.43 | 0.99 | 0.83 | 1.15 | 0.66 | 0.99 | 0.83 |
| 2021 | 1.34 | 0.52 | 0.23 | -0.22 | -1.09 | 0.52 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: -77% of the gross P&L (36% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.47% against 1.63%).
- Against the market: long side 1.19% a year (Sharpe 0.60), short side 0.40% (Sharpe 0.11; positive = its names lagged the market); long share 75%. Raw: long 6.46%, short -4.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.22% | 0.63 | 0.22 |
| mid | 41% | 0.67% | 0.39 | 0.25 |
| high | -16% | -0.26% | -0.18 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTLS@2006-02-09 | NTLS | 0.704% | 43.3% | 153 |
| RLGY@2012-10-11 | RLGY | 0.393% | 24.2% | 1559 |
| CHGO@2004-01-02 | BJRI | -0.185% | -11.4% | 1915 |
| RES@2004-01-02 | RES | 0.174% | 10.7% | 1391 |
| CVEw@2009-11-17 | CVE | 0.160% | 9.8% | 1705 |
| BYD@2004-01-02 | BYD | -0.151% | -9.3% | 1915 |
| GMRK@2004-01-02 | GLF | 0.131% | 8.0% | 405 |
| UVE@2007-04-30 | UVE | 0.123% | 7.6% | 1552 |
| BNS@2004-01-02 | BNS | 0.123% | 7.6% | 1915 |
| TSN@2004-01-02 | TSN | -0.116% | -7.2% | 1915 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-02 | NTLS@2006-02-09 | NTLS | -0.05986 | -45.1% | 2.6979% | 16.6% |  |
| 2020-03-18 | RLGY@2012-10-11 | RLGY | -0.03718 | -35.3% | 1.3128% | 8.1% |  |
| 2020-03-19 | RLGY@2012-10-11 | RLGY | -0.03681 | 32.3% | -1.1894% | -7.3% |  |
| 2020-03-16 | RLGY@2012-10-11 | RLGY | -0.03826 | -28.1% | 1.0763% | 6.6% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | -0.02438 | -43.2% | 1.0521% | 6.5% |  |
| 2014-08-06 | WAG@2004-01-02 | WAG | -0.07123 | -14.3% | 1.0212% | 6.3% |  |
| 2017-11-07 | KIND@2004-01-02 | KND | -0.02491 | 40.0% | -0.9965% | -6.1% |  |
| 2014-10-09 | NTLS@2006-02-09 | NTLS | -0.11888 | -7.2% | 0.8546% | 5.3% |  |
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.03344 | 24.7% | -0.8267% | -5.1% |  |
| 2017-11-13 | MAT@2004-01-02 | MAT | -0.03823 | 20.7% | -0.7897% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -45% of the gross P&L (52% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.07% against 2.20%).
- Against the market: long side 0.47% a year (Sharpe 0.16), short side 1.44% (Sharpe 0.24; positive = its names lagged the market); long share 25%. Raw: long 5.83%, short -3.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.28% | 0.41 | 0.23 |
| mid | 33% | 0.73% | 0.20 | 0.24 |
| high | 9% | 0.19% | 0.07 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GVA@2004-01-02 | GVA | 0.599% | 27.3% | 1912 |
| GPRE@2006-03-15 | GPRE | -0.539% | -24.5% | 1639 |
| CHGO@2004-01-02 | BJRI | 0.410% | 18.7% | 1912 |
| CWH@2016-10-07 | CWH | -0.332% | -15.1% | 1070 |
| RES@2004-01-02 | RES | 0.331% | 15.1% | 1388 |
| DK@2006-05-04 | DK | -0.315% | -14.4% | 1912 |
| TRN@2004-01-02 | TRN | -0.259% | -11.8% | 1912 |
| PLCE@2004-01-02 | PLCE | 0.231% | 10.5% | 1912 |
| SSW@2005-08-09 | ATCO | -0.223% | -10.2% | 1912 |
| WDR@2004-01-02 |  | 0.218% | 9.9% | 1763 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.10267 | -36.5% | 3.7495% | 17.1% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.07542 | 43.0% | -3.2419% | -14.8% |  |
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.12335 | 24.7% | -3.0497% | -13.9% |  |
| 2020-03-16 | BYD@2004-01-02 | BYD | -0.10101 | -29.3% | 2.9630% | 13.5% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.07561 | 35.3% | -2.6678% | -12.2% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.06580 | -38.2% | 2.5127% | 11.4% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.07741 | -29.7% | 2.3024% | 10.5% |  |
| 2020-03-12 | BYD@2004-01-02 | BYD | -0.10255 | -21.7% | 2.2212% | 10.1% |  |
| 2020-03-12 | GVA@2004-01-02 | GVA | -0.09620 | -21.8% | 2.0991% | 9.6% |  |
| 2020-03-19 | CHGO@2004-01-02 | BJRI | -0.07670 | 25.4% | -1.9469% | -8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.17 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **75,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
