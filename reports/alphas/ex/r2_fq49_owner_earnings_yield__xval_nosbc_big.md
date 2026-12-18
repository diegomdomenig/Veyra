# r2_fq49_owner_earnings_yield__xval_nosbc_big

__xval_nosbc in the more liquid half only.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.61 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 12% / -19% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.29 |
| residual Sharpe after momentum and reversal | 0.61 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.33 |
| rank IC x 100 | 0.06 | 0.12 |
| IC t-stat | 0.65 | 1.18 |
| P&L t-stat, gross, unsmoothed | 1.09 | 0.85 |
| Sharpe, gross, best-net half-life | 0.32 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.05 |
| best-net half-life | 2 | 2 |
| style R² | 0.44 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.61** | -0.22 | -0.03 | 0.17 |
| unsmoothed (h0) | 0.37 | 0.61 | -0.22 | -0.03 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.33 | -0.02 | 0.08 | -0.11 | -0.43 | 0.06 | -0.46 | 0.06 | 0.31 | 0.25 | 0.45 | 0.31 | -0.28 | 0.44 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.37 | 0.03% | 0.63% | 5.0% |
| 2 | 0.05 | 0.32 | 0.12% | 0.41% | 3.2% |
| 5 | 0.04 | 0.28 | 0.09% | 0.35% | 2.8% |
| 10 | 0.02 | 0.25 | 0.04% | 0.32% | 2.5% |
| 20 | -0.00 | 0.23 | -0.00% | 0.29% | 2.3% |
| 40 | -0.01 | 0.21 | -0.03% | 0.27% | 2.2% |
| 60 | -0.02 | 0.19 | -0.06% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.04 | 0.04 | 0.03 | 0.04 | 0.03 | 0.03 | 0.01 | 0.01 | -0.00 | -0.00 | -0.00 | -0.00 | -0.00 | -0.02 | -0.00 | -0.01 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.26 | -0.72 | -0.26 | -0.72 | -0.31 | -0.65 |
| 2013 | 0.42 | 1.65 | 1.14 | 1.65 | 1.14 | 1.41 | 1.04 |
| 2014 | 0.63 | 1.95 | 1.45 | 1.95 | 1.45 | 1.91 | 1.54 |
| 2015 | -0.11 | 0.43 | 0.01 | 0.43 | 0.01 | 0.43 | 0.11 |
| 2016 | 0.63 | 2.59 | 2.19 | 2.59 | 2.19 | 2.45 | 2.15 |
| 2017 | 0.13 | -0.81 | -1.27 | -0.81 | -1.27 | -1.10 | -1.44 |
| 2018 | 0.01 | 0.73 | 0.32 | 0.73 | 0.32 | 0.54 | 0.24 |
| 2019 | -0.64 | -1.45 | -1.85 | -1.45 | -1.85 | -1.42 | -1.72 |
| 2020 | -1.04 | -1.97 | -2.25 | -1.97 | -2.25 | -1.97 | -2.18 |
| 2021 | 0.56 | 1.92 | 1.68 | 1.92 | 1.68 | 2.02 | 1.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.90% against 0.91%).
- Against the market: long side 0.28% a year (Sharpe 0.14), short side 0.64% (Sharpe 0.26; positive = its names lagged the market); long share 31%. Raw: long 8.16%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -9% | -0.08% | -0.06 | 0.33 |
| high | 109% | 0.99% | 0.60 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.114% | -12.5% | 2224 |
| AMD@2004-01-02 | AMD | -0.098% | -10.8% | 1531 |
| ESV@2004-01-02 |  | 0.092% | 10.0% | 1654 |
| TRGP@2010-12-07 | TRGP | 0.081% | 8.8% | 1912 |
| WHR@2004-01-02 | WHR | -0.076% | -8.3% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.075% | 8.2% | 2456 |
| MNK@2013-07-01 | MNK | -0.070% | -7.6% | 1284 |
| URI@2004-01-02 | URI | 0.067% | 7.4% | 2491 |
| TDG@2006-03-15 | TDG | -0.065% | -7.1% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.065% | -7.1% | 1783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00177 | 199.7% | -0.3536% | -3.9% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00392 | 66.3% | 0.2600% | 2.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00313 | 74.6% | -0.2332% | -2.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00253 | 87.0% | 0.2202% | 2.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00302 | 68.7% | 0.2074% | 2.3% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00412 | -49.1% | -0.2027% | -2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00203 | 95.2% | 0.1935% | 2.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00196 | 97.6% | -0.1913% | -2.1% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00259 | -64.9% | 0.1683% | 1.8% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00349 | -46.9% | 0.1633% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.00 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **60,230**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
