# r2_fq2_cbop_true__ev

Cash-based operating profit over enterprise value (previous close market cap + long-term debt - cash, floored at 0.1 x market cap): the price-scaled reading.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 13% / -40% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.12 |
| residual Sharpe after momentum and reversal | 0.38 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.20 |
| rank IC x 100 | 0.11 | 0.30 |
| IC t-stat | 0.65 | 1.52 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.37 |
| Sharpe, gross, best-net half-life | 0.16 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.71 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.38** | -0.41 | 0.07 | 0.32 |
| unsmoothed (h0) | 0.16 | 0.38 | -0.41 | 0.07 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.07 | -0.42 | -0.01 | 0.07 | -0.12 | -0.54 | -0.06 | -0.44 | 0.06 | 0.41 | 0.41 | 0.65 | 0.40 | -0.36 | 0.71 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.16 | -0.23% | 0.49% | 3.9% |
| 2 | -0.12 | 0.07 | -0.38% | 0.36% | 2.8% |
| 5 | -0.17 | 0.00 | -0.56% | 0.32% | 2.6% |
| 10 | -0.22 | -0.05 | -0.71% | 0.31% | 2.4% |
| 20 | -0.24 | -0.07 | -0.77% | 0.29% | 2.3% |
| 40 | -0.22 | -0.05 | -0.71% | 0.29% | 2.3% |
| 60 | -0.19 | -0.03 | -0.63% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.06 | 0.04 | 0.03 | 0.02 | 0.02 | 0.01 | -0.00 | -0.01 | -0.01 | -0.02 | -0.03 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 1.18 | 0.78 | 1.18 | 0.78 | 1.18 | 0.78 |
| 2013 | 0.49 | 0.74 | 0.33 | 0.74 | 0.33 | 0.74 | 0.33 |
| 2014 | 0.97 | 1.12 | 0.76 | 1.12 | 0.76 | 1.12 | 0.76 |
| 2015 | -0.36 | -0.43 | -0.67 | -0.43 | -0.67 | -0.43 | -0.67 |
| 2016 | 1.13 | 2.38 | 2.12 | 2.38 | 2.12 | 2.38 | 2.12 |
| 2017 | -0.17 | -1.36 | -1.65 | -1.36 | -1.65 | -1.36 | -1.65 |
| 2018 | -0.42 | -0.40 | -0.66 | -0.40 | -0.66 | -0.40 | -0.66 |
| 2019 | -0.83 | -0.61 | -0.84 | -0.61 | -0.84 | -0.61 | -0.84 |
| 2020 | -1.41 | -1.29 | -1.44 | -1.29 | -1.44 | -1.29 | -1.44 |
| 2021 | 1.22 | 1.91 | 1.74 | 1.91 | 1.74 | 1.91 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -54% of the gross P&L (13% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.69% against 0.52%).
- Against the market: long side 0.64% a year (Sharpe 0.33), short side -0.12% (Sharpe -0.05; positive = its names lagged the market); long share 123%. Raw: long 8.52%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 163% | 0.84% | 0.60 | 0.35 |
| mid | -20% | -0.10% | -0.07 | 0.33 |
| high | -43% | -0.22% | -0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.064% | 12.4% | 2358 |
| TSLA@2010-06-29 | TSLA | -0.063% | -12.1% | 2456 |
| GME@2004-01-02 | GME | -0.055% | -10.6% | 2262 |
| CVNA@2017-04-28 | CVNA | -0.053% | -10.2% | 903 |
| ALNY@2004-05-28 | ALNY | -0.051% | -9.8% | 2517 |
| STRP@2013-08-01 |  | -0.048% | -9.2% | 565 |
| RUN@2015-08-05 | RUN | -0.046% | -8.9% | 1300 |
| USNA@2004-01-02 | USNA | 0.046% | 8.8% | 2466 |
| ITCI@2014-01-31 | ITCI | -0.045% | -8.8% | 1595 |
| HEES@2006-01-31 | HEES | 0.045% | 8.8% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00183 | 168.1% | -0.3077% | -6.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00224 | 130.4% | 0.2921% | 5.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00210 | 114.4% | -0.2404% | -4.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00137 | 171.6% | -0.2356% | -4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2028% | -3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00131 | 146.0% | 0.1918% | 3.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00218 | 87.7% | 0.1908% | 3.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00121 | 151.2% | -0.1831% | -3.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00181 | 92.8% | 0.1683% | 3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00090 | 172.2% | -0.1549% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.11 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **54,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
