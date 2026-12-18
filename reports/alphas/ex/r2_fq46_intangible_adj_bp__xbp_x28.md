# r2_fq46_intangible_adj_bp__xbp_x28

__xbp without drugs and chemicals (2-digit SIC 28; names there at 0).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.22** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.32 / 1.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.86 |
| Sharpe, net of the cost model ($100M) | 0.60 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.22 | 0.79 |
| residual Sharpe after momentum and reversal | 1.32 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.71 |
| rank IC x 100 | 0.04 | -0.16 |
| IC t-stat | 0.61 | -1.76 |
| P&L t-stat, gross, unsmoothed | 3.53 | 2.36 |
| Sharpe, gross, best-net half-life | 1.21 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.87 | 0.48 |
| best-net half-life | 60 | 2 |
| style R² | 0.17 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.22 | **1.32** | 0.04 | -0.06 | 0.04 |
| unsmoothed (h0) | 1.22 | 1.32 | 0.04 | -0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.04 | 0.16 | 0.03 | 0.04 | 0.01 | 0.13 | 0.18 | 0.08 | -0.02 | -0.07 | -0.04 | -0.17 | -0.30 | 0.04 | 0.17 | 1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.66 | 1.22 | 0.93% | 0.53% | 4.2% |
| 2 | 0.80 | 1.20 | 1.12% | 0.30% | 2.4% |
| 5 | 0.82 | 1.18 | 1.14% | 0.26% | 2.1% |
| 10 | 0.82 | 1.17 | 1.14% | 0.24% | 1.9% |
| 20 | 0.83 | 1.18 | 1.14% | 0.24% | 1.9% |
| 40 | 0.85 | 1.20 | 1.17% | 0.23% | 1.8% |
| 60 | 0.87 | 1.21 | 1.19% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.11 | -0.82 | -0.11 | -0.82 | -0.03 | -0.45 |
| 2013 | -0.21 | 1.25 | 0.49 | 1.25 | 0.49 | 1.84 | 1.39 |
| 2014 | 0.08 | 1.26 | 0.55 | 1.26 | 0.55 | 1.22 | 0.78 |
| 2015 | -0.19 | 0.86 | 0.16 | 0.86 | 0.16 | 0.50 | 0.08 |
| 2016 | 0.14 | 1.05 | 0.40 | 1.05 | 0.40 | 0.88 | 0.47 |
| 2017 | -0.11 | 0.62 | -0.00 | 0.62 | -0.00 | 0.60 | 0.21 |
| 2018 | 0.48 | 2.71 | 2.12 | 2.71 | 2.12 | 2.70 | 2.33 |
| 2019 | -0.43 | -0.88 | -1.47 | -0.88 | -1.47 | -0.80 | -1.18 |
| 2020 | 0.22 | 1.88 | 1.52 | 1.88 | 1.52 | 1.61 | 1.36 |
| 2021 | 0.50 | 2.98 | 2.45 | 2.98 | 2.45 | 3.34 | 2.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.22

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.61% against 1.71%).
- Against the market: long side 1.35% a year (Sharpe 1.26), short side 0.35% (Sharpe 0.24; positive = its names lagged the market); long share 79%. Raw: long 9.24%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.08% | 1.39 | 0.33 |
| mid | 7% | 0.13% | 0.14 | 0.34 |
| high | 29% | 0.50% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.063% | 3.7% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.048% | -2.8% | 1471 |
| SGMS@2004-01-02 | SGMS | -0.044% | -2.6% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.042% | 2.5% | 2516 |
| URI@2004-01-02 | URI | -0.041% | -2.4% | 2517 |
| RCAP@2013-06-05 | RCAP | 0.040% | 2.3% | 252 |
| MED@2004-01-02 | MED | 0.037% | 2.2% | 2517 |
| STX@2004-01-02 | STX | 0.037% | 2.2% | 2517 |
| RLGY@2012-10-11 | RLGY | 0.036% | 2.1% | 1722 |
| WWE@2004-01-02 | WWE | 0.036% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00100 | 168.1% | 0.1685% | 1.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00180 | -87.3% | 0.1569% | 0.9% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00124 | 114.4% | -0.1418% | -0.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00176 | 76.6% | -0.1351% | -0.8% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00177 | -67.2% | 0.1186% | 0.7% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00196 | -57.2% | 0.1122% | 0.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00117 | 92.6% | 0.1087% | 0.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00151 | 71.6% | -0.1084% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00085 | 124.5% | 0.1063% | 0.6% |  |
| 2012-05-31 | END@2004-06-15 | END | -0.00148 | 70.5% | -0.1044% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.04 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **50,850**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
