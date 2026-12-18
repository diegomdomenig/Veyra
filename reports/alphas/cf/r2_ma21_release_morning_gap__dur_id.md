# r2_ma21_release_morning_gap__dur_id

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: Bw(DUR) x TLT's purged move from the open to 15:30 (the bond market's intraday revision of the release), orthogonal to the stock's residual move to 15:30, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.83** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.83 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.93 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 14% / 30% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 0.37% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.51 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.18 | 0.19 |
| residual Sharpe after momentum and reversal | 0.83 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.56 |
| rank IC x 100 | -0.05 | 0.27 |
| IC t-stat | -0.11 | 0.44 |
| P&L t-stat, gross, unsmoothed | -0.25 | 0.29 |
| Sharpe, gross, best-net half-life | 0.83 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.19 |
| best-net half-life | 60 | 20 |
| style R² | 0.09 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.83 | **0.83** | -0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.18 | -0.20 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.09 | 0.12 | -0.02 | 0.04 | 0.01 | -0.05 | 0.03 | 0.14 | -0.03 | -0.08 | -0.10 | -0.16 | -0.11 | 0.13 | 0.09 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.20 | -0.18 | -4.34% | 4.06% | 32.2% |
| 2 | -1.57 | -0.25 | -3.68% | 2.95% | 23.4% |
| 5 | -0.38 | 0.49 | -0.98% | 2.00% | 15.8% |
| 10 | 0.04 | 0.53 | 0.10% | 0.99% | 7.8% |
| 20 | 0.34 | 0.78 | 0.82% | 0.84% | 6.7% |
| 40 | 0.28 | 0.75 | 0.64% | 0.83% | 6.6% |
| 60 | 0.37 | 0.83 | 0.81% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.51 | 0.24 | -0.39 | 0.79 | 0.42 | -0.45 | 0.65 | 0.94 | 0.42 | -0.43 | -0.89 | 0.21 | -0.60 | -0.27 | -0.31 | -0.12 | -1.71 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.13 | -0.22 | -0.70 | 0.30 | -2.45 | -0.22 | -0.70 |
| 2023 | -0.25 | 2.36 | 1.90 | -0.92 | -4.38 | 2.36 | 1.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.83

- Top 1% of name-days: 71% of the gross P&L (14% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.02% against 1.84%).
- Against the market: long side 1.46% a year (Sharpe 1.13), short side 0.37% (Sharpe 0.22; positive = its names lagged the market); long share 80%. Raw: long 2.38%, short -0.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.01 | 0.33 |
| mid | 37% | 0.68% | 0.53 | 0.32 |
| high | 64% | 1.18% | 1.07 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMPH@2014-06-25 | AMPH | 0.365% | 19.9% | 395 |
| PRVB@2018-07-24 |  | -0.213% | -11.6% | 78 |
| MPET@2004-01-02 | TELL | 0.181% | 9.9% | 20 |
| SFIX@2017-11-17 | SFIX | 0.175% | 9.5% | 184 |
| SIGA@2004-01-02 | SIGA | 0.164% | 8.9% | 270 |
| CRK@2004-01-02 | CRK | 0.163% | 8.9% | 501 |
| RES@2004-01-02 | RES | -0.149% | -8.1% | 414 |
| IPI@2008-04-22 | IPI | -0.139% | -7.6% | 414 |
| TDW@2004-01-02 | TDW | 0.135% | 7.4% | 269 |
| CPRX@2006-11-08 | CPRX | -0.133% | -7.3% | 308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-09 | AMPH@2014-06-25 | AMPH | -0.02821 | -21.2% | 0.5968% | 16.3% |  |
| 2022-05-09 | RES@2004-01-02 | RES | 0.02146 | -14.0% | -0.3014% | -8.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00116 | 259.7% | -0.3003% | -8.2% |  |
| 2022-06-07 | AMPH@2014-06-25 | AMPH | -0.02816 | 10.5% | -0.2961% | -8.1% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00714 | -35.0% | 0.2500% | 6.8% |  |
| 2022-02-15 | MGI@2004-07-01 | MGI | 0.01229 | 19.6% | 0.2402% | 6.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00173 | 135.8% | 0.2354% | 6.4% |  |
| 2022-06-08 | AMPH@2014-06-25 | AMPH | -0.02824 | -7.5% | 0.2128% | 5.8% |  |
| 2023-02-10 | LGF@2004-01-02 | LGF.A | 0.00796 | 25.3% | 0.2016% | 5.5% |  |
| 2022-03-02 | DSW@2005-06-29 | DBI | -0.01989 | 9.3% | -0.1859% | -5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 114% of the gross P&L (9% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.11% against -0.23%).
- Against the market: long side 0.31% a year (Sharpe 0.34), short side -0.54% (Sharpe -0.53; positive = its names lagged the market); long share -134%. Raw: long -3.97%, short 3.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | -0.08% | -0.12 | 0.06 |
| mid | -4% | 0.01% | 0.01 | 0.06 |
| high | 70% | -0.16% | -0.25 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | -0.107% | 46.1% | 15 |
| NSTG@2013-06-26 | NSTG | 0.057% | -24.7% | 76 |
| IPOA@2017-09-29 | SPCE | 0.051% | -21.8% | 46 |
| RUN@2015-08-05 | RUN | 0.049% | -21.1% | 100 |
| TWOU@2014-03-28 | TWOU | 0.046% | -19.9% | 72 |
| LVS@2004-12-15 | LVS | -0.044% | 18.9% | 100 |
| NOVA@2019-07-25 | NOVA | 0.042% | -18.3% | 100 |
| GKOS@2015-06-25 | GKOS | -0.041% | 17.9% | 100 |
| RDFN@2017-07-28 | RDFN | 0.041% | -17.7% | 85 |
| SNAP@2017-03-02 | SNAP | -0.037% | 15.8% | 100 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00080 | 259.7% | -0.2090% | 45.4% |  |
| 2022-07-15 | CDXS@2010-04-22 | CDXS | 0.00110 | -44.7% | -0.0491% | 10.7% |  |
| 2022-04-13 | NSTG@2013-06-26 | NSTG | -0.00106 | -33.6% | 0.0358% | -7.8% |  |
| 2023-08-14 | X@2004-01-02 | X | -0.00087 | 36.8% | -0.0320% | 6.9% |  |
| 2023-08-14 | HE@2004-01-02 | HE | 0.00092 | -33.8% | -0.0311% | 6.8% |  |
| 2023-07-19 | CVNA@2017-04-28 | CVNA | -0.00074 | 40.2% | -0.0296% | 6.4% |  |
| 2022-02-11 | GT@2004-01-02 | GT | 0.00107 | -27.4% | -0.0294% | 6.4% |  |
| 2022-08-08 | BBBY@2004-01-02 | BBBY | -0.00072 | 39.8% | -0.0287% | 6.2% |  |
| 2023-02-15 | TTD@2016-09-21 | TTD | 0.00087 | 32.8% | 0.0286% | -6.2% |  |
| 2023-03-13 | QTWO@2014-03-20 | QTWO | 0.00112 | -23.5% | -0.0263% | 5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | 0.28 | -0.49 |

## Trials

Trials in this window, every evaluation counted: **3,410**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
