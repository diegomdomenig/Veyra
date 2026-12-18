# r2_xs11_uncovered_filing__negspread

Negative reactions only: uncovered filings follow z0 (short), covered ones fade it (long); decayed over 15 sessions from t0+2.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 15% / 216% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.22 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.83% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.10 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.06 | 0.08 |
| residual Sharpe after momentum and reversal | 0.07 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.19 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.90 | -0.66 |
| P&L t-stat, gross, unsmoothed | 0.18 | 0.26 |
| Sharpe, gross, best-net half-life | -0.20 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.07** | -0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.06 | 0.07 | -0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | 0.02 | -0.01 | 0.06 | 0.07 | 0.00 | 0.07 | -0.06 | 0.04 | -0.06 | -0.07 | -0.06 | -0.06 | 0.05 | 0.04 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 0.06 | -4.29% | 4.25% | 33.8% |
| 2 | -0.81 | 0.02 | -2.80% | 2.62% | 20.8% |
| 5 | -0.74 | -0.02 | -2.15% | 1.83% | 14.5% |
| 10 | -0.69 | -0.06 | -1.68% | 1.27% | 10.1% |
| 20 | -0.65 | -0.10 | -1.32% | 0.86% | 6.8% |
| 40 | -0.65 | -0.18 | -1.17% | 0.60% | 4.8% |
| 60 | -0.64 | -0.20 | -1.11% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.00 | -0.02 | -0.04 | -0.05 | -0.03 | -0.02 | -0.03 | -0.02 | -0.02 | -0.02 | -0.00 | -0.02 | 0.00 | -0.07 | -0.07 | -0.01 | -0.05 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -0.46 | -1.84 | -0.46 | -1.84 | -0.43 | -0.94 |
| 2013 | 0.01 | 0.76 | -0.88 | 0.76 | -0.88 | 1.29 | 0.72 |
| 2014 | -0.31 | -1.33 | -2.61 | -1.33 | -2.61 | -0.60 | -1.14 |
| 2015 | -0.19 | 0.05 | -1.20 | 0.05 | -1.20 | -0.46 | -0.89 |
| 2016 | 0.07 | 0.08 | -1.07 | 0.08 | -1.07 | -2.49 | -2.94 |
| 2017 | 0.08 | -0.59 | -1.69 | -0.59 | -1.69 | -2.18 | -2.67 |
| 2018 | 0.03 | 0.38 | -0.75 | 0.38 | -0.75 | -0.48 | -0.97 |
| 2019 | 0.02 | 0.50 | -0.61 | 0.50 | -0.61 | 0.32 | -0.12 |
| 2020 | 0.14 | 0.54 | -0.35 | 0.54 | -0.35 | 1.70 | 1.35 |
| 2021 | 0.02 | 0.49 | -0.64 | 0.49 | -0.64 | 0.22 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: 85% of the gross P&L (15% of the absolute contributions); top 10 names: 216%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.72% against 0.22%).
- Against the market: long side -0.63% a year (Sharpe -0.20), short side 0.82% (Sharpe 0.26; positive = its names lagged the market); long share -345%. Raw: long 7.21%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 0.27% | 0.10 | 0.30 |
| mid | -134% | -0.29% | -0.12 | 0.33 |
| high | 112% | 0.24% | 0.11 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.256% | -117.4% | 148 |
| PBYI@2012-10-19 | PBYI | 0.209% | 95.8% | 379 |
| SRNE@2013-10-25 | SRNE | -0.183% | -83.6% | 255 |
| SAVE@2011-05-26 | SAVE | 0.172% | 79.0% | 262 |
| CDIS@2004-01-02 | HLX | 0.159% | 72.6% | 372 |
| AIR@2004-01-02 | AIR | -0.147% | -67.3% | 292 |
| PENN@2004-01-02 | PENN | 0.133% | 61.0% | 357 |
| RIG@2004-01-02 | RIG | 0.133% | 60.8% | 342 |
| URI@2004-01-02 | URI | 0.127% | 58.1% | 399 |
| ERI@2014-09-22 | CZR | 0.124% | 56.6% | 193 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01412 | 172.2% | -2.4326% | -111.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01523 | 87.7% | -1.3360% | -61.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01157 | 74.6% | 0.8628% | 39.5% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.01976 | 43.3% | 0.8561% | 39.2% |  |
| 2014-04-10 | IMPV@2011-11-09 | IMPV | 0.01933 | -43.7% | -0.8447% | -38.7% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01366 | 58.4% | -0.7977% | -36.6% |  |
| 2014-02-13 | OWW@2007-07-20 | OWW | 0.02559 | 28.8% | 0.7371% | 33.8% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.01341 | -52.4% | -0.7023% | -32.2% |  |
| 2017-11-08 | IVC@2004-01-02 | IVC | 0.03190 | 21.1% | 0.6746% | 30.9% |  |
| 2020-11-09 | CMA@2004-01-02 | CMA | 0.03329 | 20.0% | 0.6650% | 30.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.04 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **17,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
