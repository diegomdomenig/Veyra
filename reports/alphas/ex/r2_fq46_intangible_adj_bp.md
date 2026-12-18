# r2_fq46_intangible_adj_bp

Intangible-adjusted book-to-price within industry: ind((equity - goodwill + R&D capital + 0.3 x SG&A capital) / previous close market cap); capital stocks by perpetual inventory at 20% a year over at most 16 quarters; financials included.

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 121% / 12% / -26% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.90 |
| IC t-stat (Newey-West, 10 lags) | -2.69 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0031 / -2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.38 |
| residual Sharpe after momentum and reversal | 0.80 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.33 |
| rank IC x 100 | -0.31 | -0.49 |
| IC t-stat | -2.69 | -3.01 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.14 |
| Sharpe, gross, best-net half-life | 0.37 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.66 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.80** | -0.31 | 0.04 | 0.48 |
| unsmoothed (h0) | 0.37 | 0.80 | -0.31 | 0.04 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.19 | -0.16 | -0.02 | 0.09 | -0.05 | -0.64 | -0.06 | -0.44 | -0.10 | 0.35 | 0.57 | 0.29 | 0.21 | -0.30 | 0.66 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.37 | 0.09% | 0.41% | 3.3% |
| 2 | 0.02 | 0.28 | 0.04% | 0.29% | 2.3% |
| 5 | -0.03 | 0.23 | -0.06% | 0.27% | 2.1% |
| 10 | -0.06 | 0.19 | -0.12% | 0.25% | 2.0% |
| 20 | -0.09 | 0.16 | -0.18% | 0.25% | 2.0% |
| 40 | -0.10 | 0.14 | -0.21% | 0.24% | 1.9% |
| 60 | -0.11 | 0.14 | -0.22% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.31 | -0.32 | -0.33 | -0.34 | -0.34 | -0.34 | -0.35 | -0.35 | -0.34 | -0.34 | -0.35 | -0.36 | -0.36 | -0.35 | -0.36 | -0.37 | -0.37 | -0.37 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.56 | 0.21 | 0.56 | 0.21 | 0.56 | 0.21 |
| 2013 | -0.21 | 0.33 | -0.10 | 0.33 | -0.10 | 0.33 | -0.10 |
| 2014 | -0.09 | 0.21 | -0.20 | 0.21 | -0.20 | 0.21 | -0.20 |
| 2015 | -1.01 | -0.75 | -1.01 | -0.75 | -1.01 | -0.75 | -1.01 |
| 2016 | 0.46 | 1.86 | 1.52 | 1.86 | 1.52 | 1.86 | 1.52 |
| 2017 | -0.70 | -1.64 | -2.09 | -1.64 | -2.09 | -1.64 | -2.09 |
| 2018 | -0.34 | 0.12 | -0.27 | 0.12 | -0.27 | 0.12 | -0.27 |
| 2019 | -0.70 | -0.07 | -0.37 | -0.07 | -0.37 | -0.07 | -0.37 |
| 2020 | -0.56 | 0.39 | 0.13 | 0.39 | 0.13 | 0.39 | 0.13 |
| 2021 | 0.24 | 2.18 | 1.87 | 2.18 | 1.87 | 2.18 | 1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 121% of the gross P&L (12% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.73% against 0.75%).
- Against the market: long side 0.75% a year (Sharpe 0.44), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.64%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 158% | 1.19% | 1.11 | 0.34 |
| mid | -65% | -0.49% | -0.37 | 0.33 |
| high | 7% | 0.05% | 0.05 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.069% | -9.1% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.046% | -6.1% | 1471 |
| MU@2004-01-02 | MU | 0.042% | 5.6% | 2517 |
| MOH@2004-01-02 | MOH | -0.040% | -5.4% | 2517 |
| LNG@2004-01-02 | LNG | -0.040% | -5.3% | 2517 |
| NAV@2004-01-02 |  | -0.040% | -5.3% | 2391 |
| UBNT@2011-10-14 | UI | -0.038% | -5.0% | 2307 |
| RH@2012-11-02 | RH | -0.037% | -4.9% | 2055 |
| BAC@2004-01-02 | BAC | 0.036% | 4.8% | 2517 |
| PCS@2007-04-19 | TMUS | 0.036% | 4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00082 | 281.1% | -0.2312% | -3.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00123 | 140.1% | -0.1724% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1655% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00079 | 193.5% | 0.1537% | 2.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00128 | 114.4% | -0.1459% | -1.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00162 | -87.3% | 0.1418% | 1.9% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00091 | 151.2% | -0.1376% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00094 | 145.0% | -0.1367% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1266% | -1.7% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00158 | 76.6% | -0.1213% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.26 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **46,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
