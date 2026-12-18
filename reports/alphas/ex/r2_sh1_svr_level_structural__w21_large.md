# r2_sh1_svr_level_structural__w21_large

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 21; traded in the more liquid half only.

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 11% / -8% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 3.68 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.22 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 1.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 1.01 |
| residual Sharpe after momentum and reversal | 0.81 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 1.08 |
| rank IC x 100 | 0.23 | 0.27 |
| IC t-stat | 3.68 | 4.07 |
| P&L t-stat, gross, unsmoothed | 3.22 | 3.10 |
| Sharpe, gross, best-net half-life | 0.81 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.55 |
| best-net half-life | 40 | 40 |
| style R² | 0.23 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **0.81** | 0.08 | 0.12 | 0.11 |
| unsmoothed (h0) | 1.05 | 0.81 | 0.08 | 0.12 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | -0.05 | 0.03 | 0.01 | -0.01 | 0.21 | -0.36 | 0.16 | 0.09 | -0.16 | -0.02 | 0.02 | 0.02 | 0.10 | 0.23 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 1.05 | 0.12% | 1.42% | 11.3% |
| 2 | 0.29 | 0.95 | 0.51% | 0.88% | 7.0% |
| 5 | 0.37 | 0.90 | 0.64% | 0.69% | 5.5% |
| 10 | 0.42 | 0.86 | 0.75% | 0.54% | 4.3% |
| 20 | 0.47 | 0.84 | 0.85% | 0.42% | 3.3% |
| 40 | 0.49 | 0.81 | 0.90% | 0.33% | 2.7% |
| 60 | 0.49 | 0.79 | 0.89% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.22 | 0.20 | 0.20 | 0.21 | 0.21 | 0.20 | 0.19 | 0.19 | 0.16 | 0.17 | 0.15 | 0.15 | 0.14 | 0.15 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 3.27 | 1.89 | 3.27 | 1.89 | 2.20 | 1.77 |
| 2013 | 0.48 | 2.30 | 0.56 | 2.30 | 0.56 | 0.36 | -0.13 |
| 2014 | 0.58 | 3.15 | 1.79 | 3.15 | 1.79 | 2.58 | 2.16 |
| 2015 | 0.31 | 2.45 | 1.14 | 2.45 | 1.14 | 2.01 | 1.56 |
| 2016 | 0.28 | 0.33 | -0.62 | 0.33 | -0.62 | 0.42 | 0.10 |
| 2017 | 0.21 | 2.69 | 1.39 | 2.69 | 1.39 | 2.62 | 2.19 |
| 2018 | -0.23 | -0.18 | -1.22 | -0.18 | -1.22 | 0.18 | -0.19 |
| 2019 | 0.09 | 0.42 | -0.74 | 0.42 | -0.74 | 0.75 | 0.34 |
| 2020 | -0.10 | -0.46 | -0.98 | -0.46 | -0.98 | -0.94 | -1.15 |
| 2021 | 0.19 | 0.72 | -0.09 | 0.72 | -0.09 | 1.40 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: -7% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 1.84% against 1.79%).
- Against the market: long side 0.96% a year (Sharpe 0.51), short side 0.83% (Sharpe 0.45; positive = its names lagged the market); long share 54%. Raw: long 8.85%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.09 | 0.00 |
| mid | 37% | 0.67% | 0.65 | 0.36 |
| high | 63% | 1.12% | 0.87 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.078% | -4.4% | 2517 |
| AMD@2004-01-02 | AMD | -0.062% | -3.4% | 1531 |
| NXPI@2010-08-06 | NXPI | 0.057% | 3.2% | 2517 |
| W@2014-10-02 | W | -0.052% | -2.9% | 1573 |
| NVDA@2004-01-02 | NVDA | -0.047% | -2.6% | 2517 |
| CD@2004-01-02 | CAR | -0.046% | -2.5% | 2230 |
| SLCA@2012-02-01 | SLCA | 0.043% | 2.4% | 1477 |
| GME@2004-01-02 | GME | 0.040% | 2.2% | 2255 |
| AVGO@2009-08-06 | AVGO | 0.040% | 2.2% | 2517 |
| PCG@2004-01-02 | PCG | -0.038% | -2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00122 | 199.7% | 0.2427% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00141 | 134.8% | 0.1899% | 1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00163 | 112.2% | -0.1823% | -1.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00172 | 87.0% | 0.1495% | 0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00137 | 97.6% | -0.1341% | -0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00140 | 92.7% | 0.1298% | 0.7% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00189 | 68.7% | 0.1295% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00122 | 99.8% | 0.1221% | 0.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00142 | 85.8% | -0.1218% | -0.7% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.00213 | 56.7% | -0.1210% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.89 | 0.08 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **16,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
