# r2_pm1_resid_mom_beta__on_w126

T-stat of the overnight-leg residual over 6-1 months.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.17 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -164% / 12% / 49% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.55 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.26 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.21 | 0.23 |
| residual Sharpe after momentum and reversal | -0.17 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.25 |
| rank IC x 100 | 0.35 | 0.37 |
| IC t-stat | 3.55 | 2.91 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.73 |
| Sharpe, gross, best-net half-life | 0.11 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.04 |
| best-net half-life | 20 | 40 |
| style R² | 0.63 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **-0.17** | 0.37 | 0.02 | 0.60 |
| unsmoothed (h0) | 0.21 | -0.17 | 0.37 | 0.02 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.08 | 0.23 | -0.02 | -0.00 | 0.14 | 0.76 | -0.05 | 0.35 | 0.10 | -0.21 | -0.29 | -0.31 | -0.17 | 0.29 | 0.63 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.21 | -0.96% | 1.16% | 9.2% |
| 2 | -0.20 | 0.21 | -0.43% | 0.63% | 5.0% |
| 5 | -0.17 | 0.17 | -0.36% | 0.49% | 3.9% |
| 10 | -0.16 | 0.14 | -0.36% | 0.41% | 3.3% |
| 20 | -0.16 | 0.11 | -0.36% | 0.36% | 2.9% |
| 40 | -0.16 | 0.09 | -0.37% | 0.32% | 2.6% |
| 60 | -0.16 | 0.07 | -0.39% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.34 | 0.34 | 0.32 | 0.32 | 0.31 | 0.31 | 0.31 | 0.30 | 0.30 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.72 | -1.64 | -0.72 | -1.64 | -0.81 | -1.21 |
| 2013 | 0.37 | 0.26 | -0.67 | 0.26 | -0.67 | -0.18 | -0.58 |
| 2014 | 0.33 | -0.19 | -0.96 | -0.19 | -0.96 | -0.78 | -1.14 |
| 2015 | 1.08 | 1.12 | 0.64 | 1.12 | 0.64 | 0.83 | 0.63 |
| 2016 | -0.14 | -1.97 | -2.62 | -1.97 | -2.62 | -2.12 | -2.39 |
| 2017 | 0.61 | 0.70 | -0.04 | 0.70 | -0.04 | 0.37 | 0.07 |
| 2018 | -0.22 | -0.90 | -1.66 | -0.90 | -1.66 | -1.00 | -1.33 |
| 2019 | -0.17 | -1.30 | -1.99 | -1.30 | -1.99 | -0.64 | -0.94 |
| 2020 | 0.71 | 1.53 | 1.02 | 1.53 | 1.02 | 1.54 | 1.30 |
| 2021 | 0.86 | 1.88 | 1.24 | 1.88 | 1.24 | 2.03 | 1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -164% of the gross P&L (12% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.43% against 0.45%).
- Against the market: long side 0.39% a year (Sharpe 0.33), short side 0.08% (Sharpe 0.07; positive = its names lagged the market); long share 84%. Raw: long 8.22%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.12% | -0.14 | 0.35 |
| mid | 31% | 0.14% | 0.12 | 0.33 |
| high | 96% | 0.43% | 0.39 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.054% | -12.0% | 1972 |
| RUBI@2014-04-02 | MGNI | 0.043% | 9.5% | 819 |
| NVDA@2004-01-02 | NVDA | 0.035% | 7.7% | 2517 |
| PENN@2004-01-02 | PENN | 0.031% | 6.9% | 2517 |
| BCEI@2011-12-15 |  | 0.030% | 6.6% | 1590 |
| TDSC@2004-01-02 | DDD | 0.029% | 6.4% | 2434 |
| LCC@2005-09-27 | AAL | 0.028% | 6.3% | 2516 |
| FLGT@2016-09-29 | FLGT | 0.028% | 6.2% | 442 |
| TSLA@2010-06-29 | TSLA | 0.027% | 6.0% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.027% | 5.9% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00103 | 295.4% | -0.3039% | -6.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1702% | -3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00081 | 199.7% | 0.1616% | 3.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1411% | 3.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00165 | -81.2% | -0.1341% | -3.0% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00087 | 146.0% | 0.1271% | 2.8% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00067 | 188.8% | 0.1263% | 2.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1237% | 2.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00086 | 140.1% | 0.1207% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00090 | 130.0% | -0.1175% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.37 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **1,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
