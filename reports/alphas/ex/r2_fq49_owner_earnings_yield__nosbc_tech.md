# r2_fq49_owner_earnings_yield__nosbc_tech

The yield without the stock-pay charge (__nosbc) within technology and drugs (names outside at 0).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -324% / 12% / -96% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / -1.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.08 | 0.03 |
| residual Sharpe after momentum and reversal | 0.29 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.15 |
| rank IC x 100 | 0.08 | 0.29 |
| IC t-stat | 0.55 | 1.70 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.09 |
| Sharpe, gross, best-net half-life | 0.08 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.65 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.08 | **0.29** | -0.54 | 0.05 | 0.28 |
| unsmoothed (h0) | 0.08 | 0.29 | -0.54 | 0.05 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.04 | -0.41 | 0.01 | 0.06 | -0.14 | -0.49 | -0.04 | -0.44 | 0.08 | 0.39 | 0.40 | 0.62 | 0.40 | -0.37 | 0.65 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.08 | -0.39% | 0.52% | 4.1% |
| 2 | -0.16 | -0.02 | -0.72% | 0.37% | 2.9% |
| 5 | -0.20 | -0.08 | -0.95% | 0.34% | 2.7% |
| 10 | -0.24 | -0.12 | -1.10% | 0.32% | 2.5% |
| 20 | -0.27 | -0.15 | -1.24% | 0.31% | 2.4% |
| 40 | -0.30 | -0.18 | -1.35% | 0.30% | 2.4% |
| 60 | -0.30 | -0.18 | -1.38% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.04 | 0.01 | 0.01 | 0.02 | 0.00 | -0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.40 | 0.07 | 0.40 | 0.07 | 0.40 | 0.07 |
| 2013 | 0.63 | 1.34 | 1.03 | 1.34 | 1.03 | 1.34 | 1.03 |
| 2014 | 0.75 | 1.23 | 0.97 | 1.23 | 0.97 | 1.23 | 0.97 |
| 2015 | -0.28 | -0.29 | -0.48 | -0.29 | -0.48 | -0.29 | -0.48 |
| 2016 | 1.01 | 2.13 | 1.94 | 2.13 | 1.94 | 2.13 | 1.94 |
| 2017 | -0.22 | -1.64 | -1.84 | -1.64 | -1.84 | -1.64 | -1.84 |
| 2018 | -0.33 | -0.45 | -0.64 | -0.45 | -0.64 | -0.45 | -0.64 |
| 2019 | -0.46 | -0.46 | -0.62 | -0.46 | -0.62 | -0.46 | -0.62 |
| 2020 | -1.22 | -1.36 | -1.46 | -1.36 | -1.46 | -1.36 | -1.46 |
| 2021 | 0.72 | 1.73 | 1.59 | 1.73 | 1.59 | 1.73 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.08

- Top 1% of name-days: -324% of the gross P&L (12% of the absolute contributions); top 10 names: -96%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.79% against 0.37%).
- Against the market: long side 1.55% a year (Sharpe 0.66), short side -1.18% (Sharpe -0.26; positive = its names lagged the market); long share 414%. Raw: long 9.44%, short -9.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 268% | 1.00% | 0.44 | 0.39 |
| mid | -169% | -0.63% | -0.29 | 0.32 |
| high | 1% | 0.00% | 0.00 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.121% | -32.6% | 2327 |
| HEES@2006-01-31 | HEES | 0.111% | 29.8% | 2412 |
| MNK@2013-07-01 | MNK | -0.101% | -27.0% | 1302 |
| AMD@2004-01-02 | AMD | -0.095% | -25.6% | 1532 |
| USNA@2004-01-02 | USNA | 0.094% | 25.3% | 2466 |
| MOV@2004-01-02 | MOV | 0.092% | 24.8% | 2454 |
| ITCI@2014-01-31 | ITCI | -0.092% | -24.6% | 1595 |
| ALNY@2004-05-28 | ALNY | -0.086% | -23.1% | 2517 |
| AEGR@2010-10-22 | AEGR | -0.082% | -22.0% | 817 |
| NKTR@2004-01-02 | NKTR | -0.078% | -21.0% | 2474 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00328 | 168.1% | -0.5512% | -14.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00209 | 230.9% | -0.4826% | -13.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00516 | 87.7% | 0.4528% | 12.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00248 | 171.6% | -0.4260% | -11.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00206 | 193.5% | -0.3980% | -10.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00136 | 281.1% | -0.3817% | -10.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00168 | 199.7% | -0.3359% | -9.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00327 | 91.1% | 0.2974% | 8.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00164 | 172.2% | -0.2824% | -7.6% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00409 | -60.4% | -0.2469% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.03 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **58,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
