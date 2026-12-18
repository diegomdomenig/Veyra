# r2_sh1_svr_level_structural__large

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; traded in the more liquid half only (mirror of __small).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.79 |
| residual Sharpe after momentum and reversal | 0.54 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.84 |
| rank IC x 100 | 0.17 | 0.25 |
| IC t-stat | 2.82 | 3.79 |
| P&L t-stat, gross, unsmoothed | 2.41 | 2.44 |
| Sharpe, gross, best-net half-life | 0.71 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.50 |
| best-net half-life | 20 | 40 |
| style R² | 0.21 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.54** | 0.09 | 0.11 | 0.10 |
| unsmoothed (h0) | 0.78 | 0.54 | 0.09 | 0.11 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | -0.03 | 0.03 | 0.01 | 0.03 | 0.20 | -0.34 | 0.18 | 0.08 | -0.17 | -0.03 | 0.01 | 0.02 | 0.12 | 0.21 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.78 | 0.58% | 0.57% | 4.5% |
| 2 | 0.39 | 0.75 | 0.70% | 0.39% | 3.1% |
| 5 | 0.39 | 0.72 | 0.70% | 0.34% | 2.7% |
| 10 | 0.39 | 0.71 | 0.69% | 0.31% | 2.4% |
| 20 | 0.40 | 0.71 | 0.70% | 0.28% | 2.2% |
| 40 | 0.39 | 0.69 | 0.66% | 0.26% | 2.1% |
| 60 | 0.36 | 0.66 | 0.61% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.17 | 0.16 | 0.16 | 0.15 | 0.16 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.12 | 0.14 | 0.13 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.60 | 1.91 | 2.60 | 1.91 | 1.80 | 1.36 |
| 2013 | 0.05 | 0.59 | -0.11 | 0.59 | -0.11 | 0.55 | 0.11 |
| 2014 | 0.46 | 2.29 | 1.70 | 2.29 | 1.70 | 2.09 | 1.72 |
| 2015 | 0.18 | 1.31 | 0.73 | 1.31 | 0.73 | 1.57 | 1.16 |
| 2016 | 0.16 | 0.36 | -0.08 | 0.36 | -0.08 | 0.19 | -0.12 |
| 2017 | 0.28 | 2.71 | 2.09 | 2.71 | 2.09 | 2.55 | 2.14 |
| 2018 | -0.24 | 0.03 | -0.51 | 0.03 | -0.51 | 0.21 | -0.14 |
| 2019 | 0.21 | 0.62 | 0.01 | 0.62 | 0.01 | 0.69 | 0.30 |
| 2020 | -0.10 | -0.81 | -1.08 | -0.81 | -1.08 | -0.81 | -1.01 |
| 2021 | 0.42 | 1.48 | 1.08 | 1.48 | 1.08 | 1.32 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: -13% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.40% against 1.40%).
- Against the market: long side 0.63% a year (Sharpe 0.33), short side 0.77% (Sharpe 0.42; positive = its names lagged the market); long share 45%. Raw: long 8.51%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.06 | 0.00 |
| mid | 60% | 0.84% | 0.79 | 0.36 |
| high | 40% | 0.55% | 0.43 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | -0.065% | -4.7% | 1573 |
| NXPI@2010-08-06 | NXPI | 0.064% | 4.6% | 2517 |
| AMD@2004-01-02 | AMD | -0.064% | -4.6% | 1531 |
| CLR@2007-05-15 | CLR | -0.064% | -4.6% | 2517 |
| RIG@2004-01-02 | RIG | 0.045% | 3.2% | 1949 |
| Z@2011-07-20 | Z | -0.045% | -3.2% | 2390 |
| RMD@2004-01-02 | RMD | -0.044% | -3.2% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.044% | 3.1% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.044% | -3.1% | 2517 |
| LPLA@2010-11-18 | LPLA | 0.043% | 3.1% | 1961 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00122 | 295.4% | 0.3617% | 2.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00194 | 112.2% | -0.2174% | -1.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00193 | -84.5% | 0.1628% | 1.2% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00114 | 134.8% | 0.1540% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00151 | 95.2% | 0.1440% | 1.0% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.00251 | -57.2% | -0.1433% | -1.0% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | 0.00235 | 59.1% | 0.1388% | 1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00137 | 98.0% | 0.1345% | 1.0% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00180 | 68.7% | 0.1238% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00118 | 97.6% | -0.1149% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.10 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **15,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
