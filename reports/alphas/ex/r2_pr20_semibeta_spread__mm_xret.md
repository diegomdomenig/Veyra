# r2_pr20_semibeta_spread__mm_xret

Minus βM⁻ ⟂ [β, 252- and 21-session returns]: the hedge leg, no momentum.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 13% / -27% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.14 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 0.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.04 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | -0.04 |
| residual Sharpe after momentum and reversal | 0.23 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.15 |
| rank IC x 100 | 0.26 | 0.74 |
| IC t-stat | 2.14 | 4.45 |
| P&L t-stat, gross, unsmoothed | 0.77 | -0.12 |
| Sharpe, gross, best-net half-life | 0.21 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.09 |
| best-net half-life | 10 | 60 |
| style R² | 0.40 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.23** | -0.06 | 0.06 | 0.02 |
| unsmoothed (h0) | 0.26 | 0.23 | -0.06 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.08 | -0.43 | 0.02 | -0.02 | -0.32 | -0.14 | 0.03 | -0.14 | 0.26 | 0.20 | 0.22 | 0.41 | 0.29 | -0.20 | 0.40 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.26 | -1.02% | 1.40% | 11.1% |
| 2 | -0.15 | 0.24 | -0.37% | 0.69% | 5.4% |
| 5 | -0.09 | 0.22 | -0.22% | 0.50% | 3.9% |
| 10 | -0.06 | 0.21 | -0.15% | 0.41% | 3.2% |
| 20 | -0.07 | 0.18 | -0.17% | 0.36% | 2.8% |
| 40 | -0.11 | 0.14 | -0.26% | 0.34% | 2.7% |
| 60 | -0.15 | 0.10 | -0.34% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.26 | 0.25 | 0.26 | 0.28 | 0.29 | 0.30 | 0.28 | 0.27 | 0.27 | 0.27 | 0.28 | 0.29 | 0.32 | 0.32 | 0.33 | 0.32 | 0.31 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 1.22 | 0.25 | 1.22 | 0.25 | 1.29 | 0.88 |
| 2013 | 0.38 | -1.08 | -2.14 | -1.08 | -2.14 | -1.13 | -1.59 |
| 2014 | 0.19 | 0.19 | -0.61 | 0.19 | -0.61 | 0.10 | -0.24 |
| 2015 | -0.12 | 0.42 | -0.21 | 0.42 | -0.21 | 0.21 | -0.05 |
| 2016 | 0.85 | 2.23 | 1.59 | 2.23 | 1.59 | 2.33 | 2.06 |
| 2017 | 0.08 | -0.73 | -1.60 | -0.73 | -1.60 | 0.03 | -0.30 |
| 2018 | -0.30 | -0.52 | -1.36 | -0.52 | -1.36 | -0.66 | -1.03 |
| 2019 | 0.24 | 0.75 | 0.18 | 0.75 | 0.18 | 0.48 | 0.23 |
| 2020 | -0.18 | -0.72 | -1.30 | -0.72 | -1.30 | -1.51 | -1.75 |
| 2021 | 0.82 | 0.59 | -0.03 | 0.59 | -0.03 | 0.83 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: -35% of the gross P&L (13% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.66% against 0.63%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side 0.63% (Sharpe 0.42; positive = its names lagged the market); long share -3%. Raw: long 7.85%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 0.66% | 0.64 | 0.34 |
| mid | 61% | 0.39% | 0.34 | 0.34 |
| high | -67% | -0.42% | -0.40 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.055% | -8.7% | 2517 |
| AMD@2004-01-02 | AMD | -0.046% | -7.2% | 1532 |
| MSTR@2004-01-02 | MSTR | 0.035% | 5.5% | 2517 |
| NAV@2004-01-02 |  | -0.034% | -5.4% | 2398 |
| SHOP@2015-05-21 | SHOP | -0.034% | -5.4% | 1407 |
| NVAX@2004-01-02 | NVAX | 0.034% | 5.3% | 985 |
| CD@2004-01-02 | CAR | -0.033% | -5.3% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.031% | -5.0% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.031% | -4.9% | 2517 |
| MNDL@2013-06-12 | APPS | 0.028% | 4.4% | 482 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00078 | 199.7% | 0.1558% | 2.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00193 | 74.6% | 0.1439% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1401% | -2.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00164 | 83.0% | 0.1361% | 2.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00180 | 69.2% | 0.1247% | 2.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00141 | 85.3% | -0.1200% | -1.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00165 | 72.0% | 0.1190% | 1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00122 | 95.2% | 0.1158% | 1.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00130 | 85.2% | 0.1108% | 1.8% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00204 | -52.4% | -0.1069% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.25 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **6,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
