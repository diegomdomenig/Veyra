# r2_ow38_cost_basis_overhang__xr21

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; resid on momentum and the 21-session return only.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.01** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.96 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.08 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 16% / 3% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 4.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.78 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.49 |
| annual return, net of 5 bps | 1.85% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 1.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.59 | 0.25 |
| residual Sharpe after momentum and reversal | 0.96 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.64 |
| rank IC x 100 | 0.47 | 0.77 |
| IC t-stat | 4.31 | 5.07 |
| P&L t-stat, gross, unsmoothed | 1.62 | 0.69 |
| Sharpe, gross, best-net half-life | 1.01 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.01 | **0.96** | 0.23 | -0.01 | 0.20 |
| unsmoothed (h0) | 0.59 | 0.38 | 0.24 | 0.08 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | -0.09 | 0.09 | -0.00 | -0.25 | 0.40 | -0.00 | 0.65 | 0.16 | -0.37 | -0.31 | -0.10 | -0.23 | 0.23 | 0.64 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.59 | -0.10% | 1.36% | 10.8% |
| 2 | 0.32 | 0.68 | 0.79% | 0.67% | 5.3% |
| 5 | 0.44 | 0.74 | 1.11% | 0.49% | 3.9% |
| 10 | 0.56 | 0.82 | 1.39% | 0.41% | 3.2% |
| 20 | 0.66 | 0.90 | 1.62% | 0.36% | 2.8% |
| 40 | 0.74 | 0.98 | 1.78% | 0.33% | 2.6% |
| 60 | 0.78 | 1.01 | 1.85% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.49 | 0.51 | 0.51 | 0.51 | 0.52 | 0.53 | 0.53 | 0.55 | 0.54 | 0.54 | 0.53 | 0.55 | 0.56 | 0.58 | 0.60 | 0.60 | 0.60 | 0.62 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.42 | 0.08 | -1.02 | -2.01 | 0.42 | 0.08 |
| 2013 | 0.41 | 0.39 | 0.06 | 0.62 | -0.21 | 0.39 | 0.06 |
| 2014 | 0.15 | 1.28 | 1.00 | 0.72 | -0.13 | 1.28 | 1.00 |
| 2015 | 0.24 | 2.60 | 2.29 | 1.70 | 0.84 | 2.60 | 2.29 |
| 2016 | 0.01 | -0.29 | -0.53 | 0.06 | -0.53 | -0.29 | -0.53 |
| 2017 | 0.56 | 1.96 | 1.72 | 1.33 | 0.57 | 1.96 | 1.72 |
| 2018 | 0.53 | 1.01 | 0.75 | 0.28 | -0.39 | 1.01 | 0.75 |
| 2019 | 0.77 | 0.76 | 0.46 | 0.60 | -0.21 | 0.76 | 0.46 |
| 2020 | 1.24 | 1.61 | 1.40 | 2.13 | 1.64 | 1.61 | 1.40 |
| 2021 | 0.88 | 0.78 | 0.62 | -0.50 | -0.91 | 0.78 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.01

- Top 1% of name-days: -49% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.50% against 2.41%).
- Against the market: long side 0.97% a year (Sharpe 0.73), short side 1.43% (Sharpe 0.72; positive = its names lagged the market); long share 41%. Raw: long 8.85%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.82% | 0.72 | 0.36 |
| mid | 57% | 1.38% | 1.18 | 0.33 |
| high | 9% | 0.22% | 0.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.057% | -2.4% | 695 |
| SM@2004-01-02 | SM | 0.050% | 2.1% | 2307 |
| ITMN@2004-01-02 |  | -0.050% | -2.1% | 691 |
| TGTX@2013-05-30 | TGTX | -0.047% | -1.9% | 1579 |
| CWEI@2004-01-02 |  | 0.047% | 1.9% | 1340 |
| RCPT@2013-05-09 |  | -0.046% | -1.9% | 330 |
| CPE@2004-01-02 | CPE | 0.045% | 1.9% | 1426 |
| ICPT@2012-10-11 | ICPT | 0.045% | 1.9% | 2014 |
| STMP@2004-01-02 |  | 0.044% | 1.8% | 2475 |
| NFLX@2004-01-02 | NFLX | 0.042% | 1.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00139 | 281.1% | 0.3907% | 1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00188 | 199.7% | 0.3752% | 1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00201 | 145.0% | -0.2921% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00154 | 170.8% | -0.2632% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00127 | 193.5% | -0.2464% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2457% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00156 | 151.2% | 0.2363% | 1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00184 | 112.2% | 0.2065% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00183 | 108.0% | 0.1976% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00163 | 112.4% | -0.1831% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: -131% of the gross P&L (16% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.61% against 1.51%).
- Against the market: long side 0.75% a year (Sharpe 0.45), short side 0.76% (Sharpe 0.33; positive = its names lagged the market); long share 50%. Raw: long 8.64%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.60% | 0.49 | 0.37 |
| mid | 68% | 1.03% | 0.78 | 0.34 |
| high | -8% | -0.12% | -0.09 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.089% | 5.9% | 2011 |
| SAGE@2014-07-18 | SAGE | 0.061% | 4.1% | 1622 |
| AXSM@2015-11-19 | AXSM | -0.053% | -3.5% | 695 |
| CWEI@2004-01-02 |  | 0.048% | 3.2% | 1337 |
| OVAS@2013-04-30 | OVAS | 0.048% | 3.2% | 463 |
| TGTX@2013-05-30 | TGTX | -0.046% | -3.0% | 1579 |
| ATRA@2014-10-16 | ATRA | -0.043% | -2.8% | 1562 |
| SIG@2004-11-16 | SIG | 0.043% | 2.8% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.042% | 2.8% | 1948 |
| WLT@2004-01-02 | WLT | -0.042% | -2.8% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00226 | 146.0% | 0.3307% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00216 | 151.2% | 0.3271% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00160 | 199.7% | 0.3196% | 2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00112 | 281.1% | 0.3152% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00167 | 145.0% | -0.2416% | -1.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00217 | 109.7% | -0.2382% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00168 | 130.4% | -0.2187% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00184 | 112.2% | 0.2058% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00120 | 170.8% | -0.2045% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1981% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.47 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **35,114**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
