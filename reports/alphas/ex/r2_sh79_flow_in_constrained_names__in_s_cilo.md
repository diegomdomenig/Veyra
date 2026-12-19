# r2_sh79_flow_in_constrained_names__in_s_cilo

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside the less liquid half's bottom third of CI (ranked within the half; gated; doubt test net of size).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 11% / -0% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.74% / -0.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.76 |
| residual Sharpe after momentum and reversal | 0.68 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.84 |
| rank IC x 100 | 0.02 | 0.04 |
| IC t-stat | 0.48 | 0.93 |
| P&L t-stat, gross, unsmoothed | 2.77 | 2.51 |
| Sharpe, gross, best-net half-life | 0.55 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.68** | 0.04 | 0.09 | 0.04 |
| unsmoothed (h0) | 0.83 | 0.68 | 0.04 | 0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | -0.08 | 0.00 | -0.00 | -0.03 | -0.05 | -0.08 | -0.04 | 0.09 | 0.04 | 0.01 | 0.05 | 0.01 | -0.03 | 0.04 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.83 | -2.08% | 3.44% | 27.3% |
| 2 | -0.52 | 0.77 | -0.94% | 2.08% | 16.5% |
| 5 | -0.32 | 0.72 | -0.56% | 1.57% | 12.5% |
| 10 | -0.20 | 0.67 | -0.35% | 1.24% | 9.8% |
| 20 | -0.11 | 0.62 | -0.19% | 0.97% | 7.7% |
| 40 | -0.06 | 0.58 | -0.09% | 0.77% | 6.1% |
| 60 | -0.03 | 0.55 | -0.06% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.04 | 0.03 | 0.05 | 0.08 | 0.07 | 0.06 | 0.04 | 0.06 | 0.03 | 0.02 | 0.05 | 0.03 | 0.04 | 0.05 | 0.02 | -0.00 | 0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.33 | -1.71 | 0.33 | -1.71 | 0.33 | -0.21 |
| 2013 | 0.02 | -0.87 | -3.39 | -0.87 | -3.39 | 0.44 | -0.21 |
| 2014 | 0.17 | 2.29 | -0.22 | 2.29 | -0.22 | 2.37 | 1.69 |
| 2015 | 0.01 | -0.08 | -2.06 | -0.08 | -2.06 | -0.36 | -0.98 |
| 2016 | -0.01 | 1.94 | -0.10 | 1.94 | -0.10 | 0.46 | -0.12 |
| 2017 | 0.09 | 2.88 | 0.69 | 2.88 | 0.69 | -0.78 | -1.41 |
| 2018 | -0.13 | -0.13 | -2.35 | -0.13 | -2.35 | 0.40 | -0.18 |
| 2019 | 0.13 | -0.06 | -1.81 | -0.06 | -1.81 | 0.99 | 0.38 |
| 2020 | -0.01 | 1.04 | -0.16 | 1.04 | -0.16 | -0.24 | -0.68 |
| 2021 | 0.03 | 1.27 | -0.69 | 1.27 | -0.69 | 2.62 | 1.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 54% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.67% against 1.61%).
- Against the market: long side 2.30% a year (Sharpe 0.72), short side -0.72% (Sharpe -0.22; positive = its names lagged the market); long share 145%. Raw: long 10.20%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 1.52% | 0.85 | 0.71 |
| mid | 5% | 0.09% | 0.08 | 0.29 |
| high | 0% | 0.00% | 0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | -0.097% | -6.0% | 762 |
| VRTU@2007-08-03 |  | 0.092% | 5.7% | 968 |
| MSA@2004-01-02 | MSA | 0.078% | 4.8% | 1944 |
| MLI@2004-01-02 | MLI | -0.076% | -4.7% | 2270 |
| ADTN@2004-01-02 | ADTN | 0.076% | 4.7% | 1289 |
| DXPE@2004-01-02 | DXPE | -0.076% | -4.7% | 890 |
| WOR@2004-01-02 | WOR | 0.074% | 4.6% | 1395 |
| CASA@2017-12-15 | CASA | -0.074% | -4.6% | 203 |
| MMS@2004-01-02 | MMS | -0.073% | -4.5% | 2217 |
| PRTA@2012-12-21 | PRTA | 0.073% | 4.5% | 142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00595 | 92.6% | -0.5511% | -3.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00543 | 84.2% | -0.4575% | -2.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00706 | 62.9% | 0.4447% | 2.8% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00534 | 69.6% | -0.3719% | -2.3% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00553 | 66.0% | 0.3651% | 2.3% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00642 | -54.7% | -0.3515% | -2.2% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | 0.00564 | 62.1% | 0.3503% | 2.2% |  |
| 2012-01-18 | UEPS@2005-08-03 | UEPS | 0.01050 | 32.7% | 0.3436% | 2.1% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.00722 | 45.5% | 0.3288% | 2.0% |  |
| 2019-11-27 | AVX@2004-01-02 | AVX | 0.00799 | 36.4% | 0.2907% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.01 | -1.24 |

## Trials

Trials in this window, every evaluation counted: **82,021**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
