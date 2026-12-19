# dx_acq_vs_organic_growth

Minus acquired growth: change in goodwill + intangibles over `lag` sessions over total assets `lag` sessions ago (the acquisition leg of the asset-growth split) [lag=252, rank].

Family D, catalogue idea EV4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.02 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.26 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 12% / -63% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.14 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 17% |
| event IC (scored names only), mean / t-stat | -0.0017 / -2.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / -0.66% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.25 | **-0.02** | -0.10 | -0.04 | 0.15 |
| unsmoothed (h0) | -0.25 | -0.02 | -0.10 | -0.04 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.01 | -0.19 | -0.02 | 0.02 | -0.13 | -0.35 | 0.11 | -0.52 | 0.05 | 0.29 | 0.28 | 0.26 | 0.27 | -0.38 | 0.40 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.25 | -0.92% | 0.36% | 2.9% |
| 2 | -0.75 | -0.30 | -0.94% | 0.31% | 2.5% |
| 5 | -0.77 | -0.34 | -0.97% | 0.30% | 2.4% |
| 10 | -0.80 | -0.38 | -1.03% | 0.29% | 2.3% |
| 20 | -0.82 | -0.41 | -1.06% | 0.28% | 2.2% |
| 40 | -0.75 | -0.36 | -1.00% | 0.27% | 2.1% |
| 60 | -0.67 | -0.30 | -0.93% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.15 | -0.16 | -0.17 | -0.17 | -0.17 | -0.17 | -0.17 | -0.17 | -0.18 | -0.17 | -0.17 | -0.18 | -0.18 | -0.18 | -0.18 | -0.18 | -0.18 | -0.19 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.76 | -1.33 | -0.76 | -1.33 | -0.93 | -1.40 |
| 2013 | 0.03 | 1.28 | 0.61 | 1.28 | 0.61 | 1.59 | 1.07 |
| 2014 | -0.00 | 0.03 | -0.59 | 0.03 | -0.59 | 0.09 | -0.39 |
| 2015 | -0.28 | -0.70 | -1.20 | -0.70 | -1.20 | -0.67 | -1.06 |
| 2016 | 0.29 | 1.40 | 0.91 | 1.40 | 0.91 | 1.37 | 1.00 |
| 2017 | -0.26 | -1.97 | -2.58 | -1.97 | -2.58 | -2.48 | -2.93 |
| 2018 | -0.04 | 0.85 | 0.27 | 0.85 | 0.27 | 0.90 | 0.45 |
| 2019 | -0.50 | -1.59 | -2.09 | -1.59 | -2.09 | -1.72 | -2.14 |
| 2020 | -0.43 | -1.45 | -1.81 | -1.45 | -1.81 | -1.62 | -1.90 |
| 2021 | -0.04 | 0.95 | 0.54 | 0.95 | 0.54 | 0.93 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.25

- Top 1% of name-days: -39% of the gross P&L (12% of the absolute contributions); top 10 names: -63%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.32% against -0.31%).
- Against the market: long side 0.37% a year (Sharpe 0.45), short side -0.67% (Sharpe -0.68; positive = its names lagged the market); long share -119%. Raw: long 8.25%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.16% | -0.25 | 0.32 |
| mid | 77% | -0.24% | -0.31 | 0.33 |
| high | -28% | 0.09% | 0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.040% | 12.9% | 1272 |
| SGMS@2004-01-02 | SGMS | 0.037% | -11.9% | 2517 |
| ERTS@2004-01-02 | EA | 0.035% | -11.3% | 2517 |
| WFR@2004-01-02 | SUNE | 0.035% | -11.3% | 671 |
| GME@2004-01-02 | GME | 0.033% | -10.5% | 2285 |
| UCO@2004-01-02 | AROC | 0.032% | -10.4% | 2011 |
| ARWR@2004-09-03 | ARWR | 0.032% | -10.3% | 1429 |
| AMHC@2004-01-02 | TVTY | 0.031% | -10.2% | 2365 |
| ADPT@2014-06-25 | ADPT | -0.031% | 10.1% | 414 |
| VECO@2004-01-02 | VECO | 0.030% | -9.8% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00093 | 114.4% | -0.1067% | 3.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00126 | 83.0% | 0.1047% | -3.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00073 | 130.0% | 0.0950% | -3.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00104 | 87.7% | 0.0910% | -2.9% |  |
| 2012-06-06 | TPX@2004-01-02 | TPX | 0.00174 | -48.7% | -0.0849% | 2.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00086 | 95.2% | 0.0823% | -2.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00106 | 76.3% | -0.0807% | 2.6% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00116 | -69.6% | -0.0806% | 2.6% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00094 | 85.2% | -0.0802% | 2.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00114 | -68.0% | -0.0773% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.11 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **88,573**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
