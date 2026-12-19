# r2_fq88_qmj_legs__sp

SAFE + PAY without profitability (the two legs the thesis asks about).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -104% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | -0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | -0.10 |
| residual Sharpe after momentum and reversal | 0.43 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.01 |
| rank IC x 100 | 0.29 | 0.62 |
| IC t-stat | 2.88 | 3.63 |
| P&L t-stat, gross, unsmoothed | 0.41 | -0.27 |
| Sharpe, gross, best-net half-life | 0.15 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.57 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.43** | -0.20 | -0.04 | 0.21 |
| unsmoothed (h0) | 0.15 | 0.43 | -0.20 | -0.04 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.01 | -0.36 | 0.00 | 0.09 | -0.30 | -0.43 | 0.09 | -0.31 | 0.09 | 0.39 | 0.27 | 0.50 | 0.01 | -0.37 | 0.57 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.15 | -0.35% | 0.39% | 3.1% |
| 2 | -0.18 | 0.11 | -0.35% | 0.31% | 2.5% |
| 5 | -0.19 | 0.08 | -0.37% | 0.29% | 2.3% |
| 10 | -0.19 | 0.07 | -0.38% | 0.27% | 2.2% |
| 20 | -0.21 | 0.05 | -0.41% | 0.26% | 2.1% |
| 40 | -0.22 | 0.04 | -0.43% | 0.26% | 2.0% |
| 60 | -0.22 | 0.04 | -0.42% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.27 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.25 | 0.24 | 0.25 | 0.25 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | -1.45 | -1.97 | -1.45 | -1.97 | -1.45 | -1.97 |
| 2013 | -0.17 | -2.80 | -3.33 | -2.80 | -3.33 | -2.80 | -3.33 |
| 2014 | 0.57 | 0.69 | 0.24 | 0.69 | 0.24 | 0.69 | 0.24 |
| 2015 | 0.22 | 0.39 | 0.05 | 0.39 | 0.05 | 0.39 | 0.05 |
| 2016 | 0.76 | 2.04 | 1.75 | 2.04 | 1.75 | 2.04 | 1.75 |
| 2017 | 0.03 | -1.13 | -1.52 | -1.13 | -1.52 | -1.13 | -1.52 |
| 2018 | 0.57 | 1.38 | 0.98 | 1.38 | 0.98 | 1.38 | 0.98 |
| 2019 | -0.17 | -0.43 | -0.82 | -0.43 | -0.82 | -0.43 | -0.82 |
| 2020 | -0.34 | -0.74 | -0.96 | -0.74 | -0.96 | -0.74 | -0.96 |
| 2021 | 1.12 | 2.23 | 1.93 | 2.23 | 1.93 | 2.23 | 1.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: -104% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.40% against 0.30%).
- Against the market: long side 0.51% a year (Sharpe 0.45), short side -0.21% (Sharpe -0.15; positive = its names lagged the market); long share 172%. Raw: long 8.39%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 328% | 0.97% | 0.98 | 0.32 |
| mid | -159% | -0.47% | -0.43 | 0.33 |
| high | -70% | -0.21% | -0.24 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.085% | -28.8% | 2478 |
| DXCM@2005-04-14 | DXCM | -0.061% | -20.6% | 2479 |
| HEES@2006-01-31 | HEES | 0.053% | 17.9% | 2307 |
| AMBA@2012-10-10 | AMBA | 0.051% | 17.2% | 2078 |
| TWP@2004-01-02 | TREX | 0.049% | 16.4% | 2471 |
| MANH@2004-01-02 | MANH | 0.047% | 16.0% | 2480 |
| PODD@2007-05-15 | PODD | -0.044% | -14.8% | 2477 |
| SWKS@2004-01-02 | SWKS | 0.042% | 14.2% | 2517 |
| MED@2004-01-02 | MED | 0.040% | 13.7% | 2465 |
| DPZ@2004-07-13 | DPZ | -0.040% | -13.7% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00082 | 281.1% | -0.2315% | -7.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00141 | 114.4% | -0.1613% | -5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1458% | -4.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00082 | 168.1% | -0.1371% | -4.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00189 | 71.9% | 0.1359% | 4.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00162 | 75.0% | 0.1211% | 4.1% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00180 | 66.2% | 0.1191% | 4.0% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00160 | 73.1% | 0.1169% | 4.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00119 | 97.6% | -0.1163% | -3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00068 | 171.6% | -0.1162% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.22 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **85,605**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
