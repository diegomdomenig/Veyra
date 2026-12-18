# r2_fs78_opinc_reclass_shift__w504

As the main score, events of the last 504 sessions (periods first reported within 664 days of the recast, for the look-back cap).

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -81% / 39% / -44% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.03% / 0.94% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.29 |
| residual Sharpe after momentum and reversal | 0.20 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.28 |
| rank IC x 100 | 0.23 | 0.17 |
| IC t-stat | 1.39 | 1.15 |
| P&L t-stat, gross, unsmoothed | 0.91 | 0.89 |
| Sharpe, gross, best-net half-life | 0.31 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.20** | 0.12 | 0.04 | 0.03 |
| unsmoothed (h0) | 0.30 | 0.21 | 0.10 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.04 | 0.12 | -0.07 | -0.01 | 0.06 | 0.16 | -0.07 | 0.14 | -0.00 | -0.09 | -0.11 | -0.08 | -0.08 | 0.13 | 0.06 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.30 | 0.30% | 0.39% | 3.1% |
| 2 | 0.12 | 0.30 | 0.38% | 0.35% | 2.7% |
| 5 | 0.11 | 0.29 | 0.36% | 0.33% | 2.6% |
| 10 | 0.10 | 0.28 | 0.32% | 0.32% | 2.6% |
| 20 | 0.11 | 0.29 | 0.33% | 0.31% | 2.5% |
| 40 | 0.12 | 0.30 | 0.36% | 0.31% | 2.4% |
| 60 | 0.12 | 0.31 | 0.36% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.23 | 0.22 | 0.20 | 0.22 | 0.23 | 0.22 | 0.20 | 0.19 | 0.20 | 0.17 | 0.19 | 0.21 | 0.21 | 0.22 | 0.23 | 0.24 | 0.24 | 0.21 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.15 | -0.37 | -0.05 | -0.30 | -0.15 | -0.37 |
| 2013 | 0.83 | 0.02 | -0.23 | -0.16 | -0.46 | 0.02 | -0.23 |
| 2014 | -0.08 | 1.94 | 1.71 | 1.99 | 1.72 | 1.94 | 1.71 |
| 2015 | 0.08 | 1.38 | 1.16 | 1.40 | 1.15 | 1.38 | 1.16 |
| 2016 | 0.19 | 1.21 | 0.98 | 1.09 | 0.86 | 1.21 | 0.98 |
| 2017 | -0.11 | 1.25 | 1.05 | 2.04 | 1.81 | 1.25 | 1.05 |
| 2018 | -0.25 | 0.30 | 0.08 | -0.16 | -0.41 | 0.30 | 0.08 |
| 2019 | 0.30 | -0.25 | -0.46 | -0.20 | -0.43 | -0.25 | -0.46 |
| 2020 | 0.19 | 0.80 | 0.66 | 0.32 | 0.17 | 0.80 | 0.66 |
| 2021 | 1.24 | -1.89 | -2.02 | -1.49 | -1.63 | -1.89 | -2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: -81% of the gross P&L (39% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.78% against 0.91%).
- Against the market: long side -0.03% a year (Sharpe -0.01), short side 0.94% (Sharpe 0.38; positive = its names lagged the market); long share -3%. Raw: long 7.84%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.15% | 0.08 | 0.32 |
| mid | 133% | 1.22% | 0.69 | 0.33 |
| high | -49% | -0.45% | -0.26 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.342% | 37.4% | 336 |
| MARA@2014-07-28 | MARA | -0.316% | -34.6% | 251 |
| BCEI@2011-12-15 |  | -0.216% | -23.7% | 1397 |
| COHU@2004-01-02 | COHU | -0.205% | -22.5% | 1006 |
| SGMS@2004-01-02 | SGMS | 0.192% | 21.0% | 2517 |
| DAR@2004-01-02 | DAR | -0.188% | -20.5% | 2517 |
| FANG@2012-10-12 | FANG | -0.183% | -20.0% | 2078 |
| FUL@2004-01-02 | FUL | -0.181% | -19.8% | 2517 |
| SAM@2004-01-02 | SAM | 0.176% | 19.2% | 2481 |
| AQUA@2017-11-02 | AQUA | 0.174% | 19.1% | 769 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02264 | 38.3% | -0.8672% | -9.5% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | 0.01499 | 52.4% | 0.7848% | 8.6% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01595 | 48.3% | 0.7705% | 8.4% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | 0.01480 | 47.2% | 0.6990% | 7.7% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01609 | 42.4% | -0.6823% | -7.5% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00903 | 74.6% | -0.6734% | -7.4% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.01395 | 42.6% | -0.5942% | -6.5% |  |
| 2021-09-14 | MWK@2019-06-12 | ATER | 0.01499 | -39.0% | -0.5854% | -6.4% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01064 | 54.5% | -0.5793% | -6.3% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01108 | 47.2% | 0.5224% | 5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -38% of the gross P&L (41% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.87% against 0.94%).
- Against the market: long side 0.14% a year (Sharpe 0.06), short side 0.81% (Sharpe 0.31; positive = its names lagged the market); long share 14%. Raw: long 8.00%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.31% | 0.15 | 0.32 |
| mid | 119% | 1.12% | 0.59 | 0.33 |
| high | -52% | -0.49% | -0.28 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.424% | 45.3% | 336 |
| REGI@2012-01-19 | REGI | -0.276% | -29.5% | 2098 |
| MARA@2014-07-28 | MARA | -0.262% | -27.9% | 251 |
| BCEI@2011-12-15 |  | -0.238% | -25.4% | 1397 |
| DAR@2004-01-02 | DAR | -0.224% | -23.9% | 2517 |
| COHU@2004-01-02 | COHU | -0.205% | -21.9% | 1006 |
| SGMS@2004-01-02 | SGMS | 0.200% | 21.3% | 2517 |
| NBR@2004-01-02 | NBR | 0.199% | 21.3% | 2037 |
| FUL@2004-01-02 | FUL | -0.188% | -20.0% | 2517 |
| EB@2018-09-20 | EB | 0.187% | 20.0% | 568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.01908 | 42.6% | -0.8127% | -8.7% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01629 | 48.3% | 0.7868% | 8.4% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00992 | 74.6% | -0.7396% | -7.9% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | 0.01386 | 52.4% | 0.7259% | 7.8% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01673 | 42.4% | -0.7093% | -7.6% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.01806 | 38.3% | -0.6918% | -7.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01457 | 46.8% | -0.6826% | -7.3% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01474 | -45.8% | -0.6758% | -7.2% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | 0.01371 | 47.2% | 0.6474% | 6.9% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01359 | -44.6% | 0.6066% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.32 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **38,684**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
