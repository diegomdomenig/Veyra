# r2_fl18_accountability_cluster__a_nob_box

FL18 complement: minus the accounting warnings with no non-annual-meeting 5.02 in the 63 sessions before them, weighted by distinct warning kinds in the 126 sessions to each, held flat for 126 sessions.

Family FL, catalogue idea FL18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -263% / 31% / -45% |
| rank IC (1 session ahead), mean | -0.0047 |
| IC information ratio, annualised | -0.82 |
| IC t-stat (Newey-West, 10 lags) | -2.57 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0112 / -3.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 1.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.27 |
| residual Sharpe after momentum and reversal | 0.32 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.41 |
| rank IC x 100 | -0.47 | 0.01 |
| IC t-stat | -2.57 | 0.05 |
| P&L t-stat, gross, unsmoothed | 0.71 | 0.85 |
| Sharpe, gross, best-net half-life | 0.36 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.27 |
| best-net half-life | 40 | 60 |
| style R² | 0.06 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.32** | -0.03 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.21 | 0.15 | -0.03 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.02 | -0.11 | 0.01 | 0.05 | -0.15 | -0.07 | -0.11 | -0.09 | 0.03 | 0.04 | 0.08 | 0.06 | 0.09 | -0.06 | 0.06 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.21 | -0.19% | 0.59% | 4.6% |
| 2 | -0.02 | 0.21 | -0.07% | 0.46% | 3.7% |
| 5 | 0.03 | 0.26 | 0.09% | 0.42% | 3.4% |
| 10 | 0.08 | 0.30 | 0.23% | 0.39% | 3.1% |
| 20 | 0.11 | 0.33 | 0.31% | 0.37% | 2.9% |
| 40 | 0.14 | 0.36 | 0.36% | 0.34% | 2.7% |
| 60 | 0.13 | 0.36 | 0.34% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.47 | -0.49 | -0.51 | -0.50 | -0.49 | -0.44 | -0.46 | -0.46 | -0.49 | -0.51 | -0.51 | -0.51 | -0.51 | -0.51 | -0.52 | -0.48 | -0.45 | -0.43 | -0.43 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.96 | -0.47 | -0.81 | -1.01 | -1.41 | -0.83 | -1.16 |
| 2013 | -0.02 | 0.28 | -0.04 | -0.96 | -1.41 | 0.06 | -0.26 |
| 2014 | -1.27 | 1.98 | 1.69 | 1.90 | 1.57 | 2.16 | 1.89 |
| 2015 | -0.48 | -1.01 | -1.32 | -0.36 | -0.73 | -0.92 | -1.24 |
| 2016 | 0.45 | 1.09 | 0.86 | 0.06 | -0.20 | 0.87 | 0.65 |
| 2017 | -0.35 | -0.45 | -0.69 | 0.38 | 0.11 | -0.24 | -0.47 |
| 2018 | -0.06 | 1.57 | 1.32 | 0.64 | 0.33 | 1.48 | 1.23 |
| 2019 | 0.03 | -0.31 | -0.58 | 0.40 | 0.07 | -0.32 | -0.58 |
| 2020 | 0.17 | -0.49 | -0.68 | -0.38 | -0.59 | -0.25 | -0.44 |
| 2021 | -2.21 | 1.03 | 0.87 | 0.79 | 0.58 | 0.93 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: -263% of the gross P&L (31% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.66% against 0.92%).
- Against the market: long side -0.13% a year (Sharpe -0.09), short side 1.03% (Sharpe 0.34; positive = its names lagged the market); long share -14%. Raw: long 7.74%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 0.98% | 0.54 | 0.42 |
| mid | 0% | 0.00% | 0.00 | 0.33 |
| high | -7% | -0.06% | -0.05 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.241% | -26.2% | 547 |
| CVM@2004-01-02 | CVM | -0.160% | -17.4% | 588 |
| TRNE@2019-05-03 | DM | 0.154% | 16.7% | 232 |
| CWEI@2004-01-02 |  | -0.136% | -14.8% | 1340 |
| IPOA@2017-09-29 | SPCE | -0.127% | -13.8% | 545 |
| SUPN@2012-05-01 | SUPN | -0.125% | -13.6% | 1638 |
| AAOI@2013-09-26 | AAOI | -0.121% | -13.2% | 1553 |
| ADPT@2014-06-25 | ADPT | 0.121% | 13.1% | 442 |
| MDXG@2013-04-25 | MDXG | 0.113% | 12.3% | 964 |
| SOLR@2008-07-24 |  | 0.112% | 12.2% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.01116 | 85.8% | -0.9580% | -10.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01314 | 72.5% | -0.9531% | -10.4% |  |
| 2021-08-09 | LCA@2019-06-06 | GNOG | -0.01078 | 50.8% | -0.5473% | -6.0% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.01265 | -41.2% | 0.5205% | 5.7% |  |
| 2021-06-28 | CVM@2004-01-02 | CVM | -0.01127 | -45.4% | 0.5120% | 5.6% |  |
| 2021-02-24 | SPAQ@2018-10-02 | FSR | -0.01320 | 38.6% | -0.5095% | -5.6% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.01088 | 46.2% | -0.5023% | -5.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00536 | -92.8% | 0.4975% | 5.4% | yes |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01013 | 47.2% | -0.4774% | -5.2% |  |
| 2020-08-04 | SRNE@2013-10-25 | SRNE | -0.01518 | 31.4% | -0.4770% | -5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -613% of the gross P&L (39% of the absolute contributions); top 10 names: -154%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.46% against 0.65%).
- Against the market: long side -0.21% a year (Sharpe -0.13), short side 0.84% (Sharpe 0.24; positive = its names lagged the market); long share -34%. Raw: long 7.65%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 134% | 0.87% | 0.39 | 0.42 |
| mid | 20% | 0.13% | 0.07 | 0.33 |
| high | -54% | -0.35% | -0.24 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | -0.276% | -42.6% | 547 |
| CVM@2004-01-02 | CVM | -0.190% | -29.3% | 588 |
| CWEI@2004-01-02 |  | -0.183% | -28.2% | 1340 |
| SOLR@2008-07-24 |  | 0.181% | 27.9% | 506 |
| TNDM@2013-11-14 | TNDM | -0.171% | -26.3% | 903 |
| SUPN@2012-05-01 | SUPN | -0.132% | -20.4% | 1638 |
| DXPE@2004-01-02 | DXPE | -0.124% | -19.1% | 2161 |
| XSPL@2018-05-03 | BBIG | 0.121% | 18.7% | 63 |
| MMYT@2010-08-12 | MMYT | -0.114% | -17.6% | 1258 |
| HIBB@2004-01-02 | HIBB | -0.114% | -17.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01564 | 72.5% | -1.1342% | -17.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00999 | 85.8% | -0.8577% | -13.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00806 | -92.8% | 0.7472% | 11.5% | yes |
| 2021-02-24 | SPAQ@2018-10-02 | FSR | -0.01783 | 38.6% | -0.6885% | -10.6% |  |
| 2020-06-25 | TPNL@2018-08-10 | PAYS | -0.01793 | 37.1% | -0.6657% | -10.3% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00906 | 70.5% | -0.6385% | -9.9% |  |
| 2019-02-27 | TNDM@2013-11-14 | TNDM | -0.02509 | 25.2% | -0.6321% | -9.8% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00906 | -68.0% | 0.6162% | 9.5% |  |
| 2020-03-09 | APYw@2018-04-27 | APY | -0.01391 | -44.2% | 0.6147% | 9.5% |  |
| 2020-02-26 | CVM@2004-01-02 | CVM | -0.01755 | -33.8% | 0.5925% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.40 | -0.45 |

## Trials

Trials in this window, every evaluation counted: **13,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
