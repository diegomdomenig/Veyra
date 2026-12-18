# r2_xs51_insider_vs_short__bear_flow_k3

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; flow agree-bearish leg -1[IABS >= k, M_w(a) > 0] (1 + max(rk(PSI), 0)) on every name; k = 3, w = 21.

Family XS, catalogue idea XS51; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -454% / 46% / -110% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.55 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 0.93% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.33 |
| best-gross half-life | 0 | 10 |
| Sharpe, gross, unsmoothed | 0.33 | 0.30 |
| residual Sharpe after momentum and reversal | 0.50 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.35 |
| rank IC x 100 | 0.44 | 0.35 |
| IC t-stat | 2.55 | 2.42 |
| P&L t-stat, gross, unsmoothed | 1.14 | 1.03 |
| Sharpe, gross, best-net half-life | 0.28 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.22 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.50** | -0.28 | 0.01 | 0.14 |
| unsmoothed (h0) | 0.33 | 0.50 | -0.28 | 0.01 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.06 | -0.09 | -0.02 | 0.05 | -0.02 | -0.42 | -0.02 | -0.22 | -0.13 | 0.23 | 0.22 | 0.13 | 0.12 | -0.16 | 0.22 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.33 | -2.00% | 2.91% | 23.1% |
| 2 | -0.33 | 0.21 | -1.07% | 1.49% | 11.8% |
| 5 | -0.15 | 0.27 | -0.46% | 1.02% | 8.1% |
| 10 | -0.08 | 0.28 | -0.22% | 0.75% | 5.9% |
| 20 | -0.13 | 0.18 | -0.32% | 0.54% | 4.3% |
| 40 | -0.25 | 0.03 | -0.58% | 0.40% | 3.2% |
| 60 | -0.32 | -0.04 | -0.69% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.40 | 0.40 | 0.45 | 0.37 | 0.20 | 0.26 | 0.21 | 0.12 | 0.21 | 0.24 | 0.26 | 0.31 | 0.33 | 0.29 | 0.32 | 0.21 | 0.15 | 0.18 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 0.05 | -1.25 | 0.05 | -1.25 | 0.36 | -0.12 |
| 2013 | 0.68 | 0.79 | -0.72 | 0.79 | -0.72 | 0.49 | -0.04 |
| 2014 | 1.07 | 0.95 | -0.38 | 0.95 | -0.38 | -0.09 | -0.57 |
| 2015 | 1.39 | -0.66 | -1.65 | -0.66 | -1.65 | -0.45 | -0.79 |
| 2016 | 0.26 | 1.11 | 0.21 | 1.11 | 0.21 | 1.72 | 1.33 |
| 2017 | -0.35 | 1.14 | 0.23 | 1.14 | 0.23 | 1.20 | 0.81 |
| 2018 | 0.01 | 0.07 | -0.87 | 0.07 | -0.87 | -0.00 | -0.37 |
| 2019 | 1.06 | 3.20 | 2.23 | 3.20 | 2.23 | 1.86 | 1.51 |
| 2020 | 0.89 | -0.54 | -1.12 | -0.54 | -1.12 | -0.49 | -0.73 |
| 2021 | -0.37 | -1.25 | -1.97 | -1.25 | -1.97 | -0.85 | -1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: -454% of the gross P&L (46% of the absolute contributions); top 10 names: -110%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.27% against 1.16%).
- Against the market: long side 0.16% a year (Sharpe 0.10), short side 1.00% (Sharpe 0.25; positive = its names lagged the market); long share 14%. Raw: long 8.02%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.50% | 0.24 | 0.30 |
| mid | 122% | 1.42% | 0.60 | 0.33 |
| high | -65% | -0.75% | -0.35 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVTA@2015-02-12 | NVTA | -0.403% | -34.7% | 819 |
| MUR@2004-01-02 | MUR | 0.270% | 23.2% | 2517 |
| AMC@2013-12-18 | AMC | -0.225% | -19.3% | 1491 |
| RUBI@2014-04-02 | MGNI | -0.209% | -18.0% | 944 |
| JELD@2017-01-27 | JELD | 0.209% | 18.0% | 986 |
| NVDA@2004-01-02 | NVDA | -0.207% | -17.8% | 2517 |
| FMI@2013-09-25 |  | -0.207% | -17.8% | 862 |
| GME@2004-01-02 | GME | -0.196% | -16.9% | 2285 |
| TRUP@2014-07-18 | TRUP | -0.155% | -13.3% | 946 |
| Z@2011-07-20 | Z | -0.151% | -13.0% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MUR@2004-01-02 | MUR | -0.03218 | -42.5% | 1.3676% | 11.8% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.02031 | 58.7% | -1.1913% | -10.3% |  |
| 2020-03-16 | RDUS@2014-06-06 | RDUS | -0.03350 | -34.6% | 1.1576% | 10.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00992 | 103.9% | -1.0315% | -8.9% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.01618 | 61.9% | -1.0008% | -8.6% |  |
| 2020-03-19 | NVTA@2015-02-12 | NVTA | -0.03466 | 28.1% | -0.9753% | -8.4% |  |
| 2020-03-18 | ITRI@2004-01-02 | ITRI | -0.03985 | -23.7% | 0.9447% | 8.1% |  |
| 2020-03-16 | FWONK@2017-01-25 | FWONK | -0.03315 | -25.4% | 0.8416% | 7.2% |  |
| 2020-03-24 | NVTA@2015-02-12 | NVTA | -0.04053 | 20.5% | -0.8323% | -7.2% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | -0.02161 | 38.0% | -0.8210% | -7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.34 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **67,559**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
