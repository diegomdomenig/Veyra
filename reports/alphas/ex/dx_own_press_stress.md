# dx_own_press_stress

Holder pressure (parent formula, 21-session, orthogonalised) traded only when the known VIX is above its trailing 252-session median, zero otherwise [w=21, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 2.31 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | 0.0054 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 52% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.71** | 0.04 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.78 | 0.71 | 0.04 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | 0.14 | 0.06 | -0.08 | 0.05 | 0.38 | -0.00 | 0.29 | 0.10 | -0.28 | -0.23 | -0.21 | -0.19 | 0.26 | 0.25 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.78 | -0.38% | 1.48% | 11.7% |
| 2 | -0.14 | 0.33 | -0.27% | 0.73% | 5.8% |
| 5 | -0.07 | 0.31 | -0.14% | 0.60% | 4.7% |
| 10 | 0.02 | 0.35 | 0.03% | 0.51% | 4.0% |
| 20 | 0.22 | 0.49 | 0.44% | 0.42% | 3.3% |
| 40 | 0.37 | 0.60 | 0.79% | 0.35% | 2.8% |
| 60 | 0.43 | 0.64 | 0.95% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.38 | 0.29 | 0.22 | 0.26 | 0.19 | 0.31 | 0.12 | 0.23 | 0.21 | 0.33 | 0.36 | 0.40 | 0.44 | 0.45 | 0.31 | 0.22 | 0.13 | 0.29 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | 0.15 | 0.46 | -0.89 | 0.46 | -0.89 | 1.33 | 0.92 |
| 2017 | 0.15 | -0.30 | -2.40 | -0.30 | -2.40 | -1.09 | -1.51 |
| 2018 | 0.61 | 1.03 | -1.38 | 1.03 | -1.38 | 1.75 | 1.34 |
| 2019 | 0.18 | 0.32 | -2.22 | 0.32 | -2.22 | 0.99 | 0.63 |
| 2020 | 0.83 | 2.23 | 1.21 | 2.23 | 1.21 | 2.16 | 1.98 |
| 2021 | 0.33 | 0.52 | -0.62 | 0.52 | -0.62 | -0.50 | -0.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 30% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.17% against 1.16%).
- Against the market: long side 0.62% a year (Sharpe 0.67), short side 0.54% (Sharpe 0.63; positive = its names lagged the market); long share 53%. Raw: long 3.49%, short -2.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.40% | 0.53 | 0.09 |
| mid | 34% | 0.39% | 0.54 | 0.08 |
| high | 31% | 0.36% | 0.52 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.043% | -3.7% | 233 |
| LJPC@2004-01-02 | LJPC | 0.026% | 2.2% | 337 |
| AIMT@2015-08-06 |  | -0.024% | -2.1% | 528 |
| GPRE@2006-03-15 | GPRE | 0.022% | 1.9% | 456 |
| CVNA@2017-04-28 | CVNA | 0.021% | 1.8% | 446 |
| DXPE@2004-01-02 | DXPE | 0.019% | 1.6% | 576 |
| OSTK@2004-01-02 | OSTK | 0.019% | 1.6% | 516 |
| UNFI@2004-01-02 | UNFI | -0.019% | -1.6% | 616 |
| SGH@2017-05-24 | SGH | -0.018% | -1.6% | 446 |
| CODX@2017-07-12 | CODX | 0.018% | 1.6% | 159 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00196 | 92.5% | 0.1809% | 1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00147 | 98.0% | -0.1443% | -1.2% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.00217 | 55.2% | 0.1197% | 1.0% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00190 | 62.4% | 0.1184% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00067 | 171.6% | -0.1151% | -1.0% |  |
| 2020-03-18 | CHEF@2011-07-28 | CHEF | 0.00213 | -53.1% | -0.1130% | -1.0% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00177 | 62.5% | -0.1105% | -1.0% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00188 | -57.8% | 0.1085% | 0.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00107 | 101.1% | -0.1081% | -0.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00141 | 76.6% | -0.1077% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.35 | 0.93 |

## Trials

Trials in this window, every evaluation counted: **73,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
