# r2_ma63_subindustry_etf_momentum__ridge1

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: ridge penalty 1.0 x the mean diagonal (ten times the standard).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.02 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | -0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.20 |
| residual Sharpe after momentum and reversal | 0.02 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | -0.16 |
| rank IC x 100 | 0.10 | 0.18 |
| IC t-stat | 0.84 | 0.95 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.61 |
| Sharpe, gross, best-net half-life | 0.16 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.16 | **0.02** | 0.31 | -0.07 | 0.44 |
| unsmoothed (h0) | -0.10 | -0.13 | 0.24 | -0.14 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | -0.02 | -0.05 | 0.06 | -0.12 | 0.59 | 0.14 | 0.06 | 0.15 | -0.18 | -0.24 | -0.18 | -0.15 | 0.07 | 0.45 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.10 | -2.26% | 1.79% | 14.2% |
| 2 | -0.58 | -0.08 | -1.26% | 0.83% | 6.6% |
| 5 | -0.47 | -0.09 | -1.02% | 0.58% | 4.6% |
| 10 | -0.42 | -0.08 | -0.89% | 0.46% | 3.7% |
| 20 | -0.32 | -0.02 | -0.68% | 0.38% | 3.0% |
| 40 | -0.18 | 0.09 | -0.39% | 0.33% | 2.6% |
| 60 | -0.09 | 0.16 | -0.20% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.11 | 0.13 | 0.14 | 0.14 | 0.13 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.14 | 0.12 | 0.13 | 0.12 | 0.12 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.23 | -0.52 | -1.29 | -2.47 | -0.23 | -0.52 |
| 2013 | -0.30 | 0.40 | -0.08 | -1.36 | -3.07 | 0.40 | -0.08 |
| 2014 | 0.40 | 0.32 | -0.16 | 1.44 | -0.58 | 0.32 | -0.16 |
| 2015 | 1.00 | 1.65 | 1.47 | 1.53 | 0.80 | 1.65 | 1.47 |
| 2016 | -0.18 | -1.23 | -1.46 | -1.43 | -2.45 | -1.23 | -1.46 |
| 2017 | 0.02 | -0.38 | -0.73 | -0.37 | -1.64 | -0.38 | -0.73 |
| 2018 | 0.22 | 0.97 | 0.69 | 0.28 | -0.81 | 0.97 | 0.69 |
| 2019 | -0.27 | -0.90 | -1.17 | -0.99 | -1.94 | -0.90 | -1.17 |
| 2020 | 0.22 | 0.19 | -0.04 | -0.44 | -1.02 | 0.19 | -0.04 |
| 2021 | 0.15 | 0.42 | 0.21 | 0.59 | 0.01 | 0.42 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.16

- Top 1% of name-days: -57% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.32% against 0.36%).
- Against the market: long side 0.59% a year (Sharpe 0.45), short side -0.24% (Sharpe -0.16; positive = its names lagged the market); long share 170%. Raw: long 8.46%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 0.32% | 0.32 | 0.29 |
| mid | -39% | -0.14% | -0.13 | 0.33 |
| high | 49% | 0.18% | 0.15 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BYD@2004-01-02 | BYD | 0.034% | 9.6% | 2517 |
| CLR@2007-05-15 | CLR | 0.033% | 9.3% | 2517 |
| COWN@2006-07-13 | COWN | -0.033% | -9.2% | 442 |
| AVYA@2018-01-17 | AVYA | 0.031% | 8.6% | 438 |
| ARIA@2004-01-02 |  | 0.031% | 8.6% | 1173 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 8.6% | 2331 |
| AIR@2004-01-02 | AIR | -0.030% | -8.5% | 2517 |
| FNF@2006-10-25 | FNF | -0.030% | -8.3% | 2517 |
| TSRO@2012-06-28 |  | 0.030% | 8.3% | 1089 |
| SPLK@2012-04-19 | SPLK | -0.029% | -8.0% | 1866 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1861% | -5.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00123 | 112.2% | 0.1382% | 3.9% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00183 | 72.9% | 0.1336% | 3.7% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00151 | 74.6% | 0.1129% | 3.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00131 | 83.0% | -0.1091% | -3.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00106 | 95.2% | 0.1011% | 2.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00077 | 124.5% | 0.0965% | 2.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00089 | 108.0% | 0.0958% | 2.7% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00119 | 78.7% | -0.0936% | -2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00098 | -92.8% | 0.0910% | 2.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 161% of the gross P&L (12% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.29% against -0.22%).
- Against the market: long side 0.12% a year (Sharpe 0.08), short side -0.35% (Sharpe -0.24; positive = its names lagged the market); long share -48%. Raw: long 7.99%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | 0.04% | 0.05 | 0.29 |
| mid | 81% | -0.18% | -0.18 | 0.33 |
| high | 38% | -0.08% | -0.07 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.039% | -17.4% | 2517 |
| BYD@2004-01-02 | BYD | 0.032% | -14.5% | 2517 |
| KRA@2009-12-17 | KRA | 0.032% | -14.4% | 2475 |
| AMHC@2004-01-02 | TVTY | -0.032% | 14.4% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.031% | -13.9% | 2223 |
| KLAC@2004-01-02 | KLAC | 0.030% | -13.7% | 2517 |
| LE@2014-04-07 | LE | 0.030% | -13.6% | 1383 |
| FNF@2006-10-25 | FNF | -0.030% | 13.5% | 2517 |
| HAL@2004-01-02 | HAL | -0.029% | 13.2% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.029% | 13.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1868% | 8.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00146 | 112.2% | 0.1635% | -7.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00082 | 146.0% | 0.1194% | -5.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00140 | 83.0% | -0.1164% | 5.3% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00151 | 72.9% | 0.1097% | -5.0% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.00196 | -52.9% | 0.1037% | -4.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00109 | -92.8% | 0.1015% | -4.6% | yes |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00211 | 47.9% | 0.1012% | -4.6% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00194 | -51.9% | 0.1004% | -4.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00105 | 95.2% | 0.0996% | -4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.09 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **84,730**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
