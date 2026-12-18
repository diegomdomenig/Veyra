# r2_al62_tech_peer_momentum__l2_1530_xown_z_nobio

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), all peers, residual on own, winsorised z; names in 2-digit SIC 28, 80 and 87 left out.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 14% / 22% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.56 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.48 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -1.69 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 12.9% |
| cost-model cost a year | 5.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.95% / -0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.94 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.94 |
| residual Sharpe after momentum and reversal | 0.92 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.95 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 1.56 | 1.71 |
| P&L t-stat, gross, unsmoothed | 2.86 | 3.13 |
| Sharpe, gross, best-net half-life | 0.56 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.92** | -0.03 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.88 | 0.92 | -0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.04 | -0.04 | 0.05 | -0.01 | 0.13 | 0.01 | 0.12 | 0.00 | -0.07 | -0.06 | -0.08 | -0.07 | 0.08 | 0.03 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.48 | 0.88 | -10.81% | 12.67% | 100.6% |
| 2 | -2.63 | 0.42 | -6.27% | 7.02% | 55.7% |
| 5 | -1.93 | 0.19 | -4.53% | 4.72% | 37.5% |
| 10 | -1.33 | 0.23 | -3.14% | 3.44% | 27.3% |
| 20 | -0.78 | 0.35 | -1.91% | 2.52% | 20.0% |
| 40 | -0.28 | 0.55 | -0.72% | 1.89% | 15.0% |
| 60 | -0.15 | 0.56 | -0.38% | 1.63% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | -0.01 | -0.13 | 0.12 | 0.08 | -0.08 | -0.03 | -0.03 | 0.07 | 0.13 | 0.03 | -0.00 | -0.07 | 0.01 | 0.09 | 0.05 | 0.18 | 0.13 | 0.03 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.84 | 1.49 | -3.95 | 1.49 | -3.95 | 0.69 | -0.04 |
| 2013 | 0.34 | 1.93 | -4.47 | 1.93 | -4.47 | 2.57 | 1.77 |
| 2014 | 0.41 | 1.52 | -4.06 | 1.52 | -4.06 | 0.15 | -0.74 |
| 2015 | -0.54 | -0.34 | -6.31 | -0.34 | -6.31 | -0.20 | -0.95 |
| 2016 | -0.16 | 1.04 | -5.42 | 1.04 | -5.42 | -0.31 | -1.11 |
| 2017 | 0.85 | 2.41 | -3.30 | 2.41 | -3.30 | -0.19 | -0.89 |
| 2018 | 0.04 | -0.23 | -5.61 | -0.23 | -5.61 | 1.37 | 0.66 |
| 2019 | 0.33 | 2.04 | -3.32 | 2.04 | -3.32 | 1.86 | 1.14 |
| 2020 | 0.25 | 0.93 | -3.21 | 0.93 | -3.21 | 0.00 | -0.58 |
| 2021 | -0.51 | -1.34 | -5.96 | -1.34 | -5.96 | 0.30 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 66% of the gross P&L (14% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.12% against 2.11%).
- Against the market: long side 2.33% a year (Sharpe 0.92), short side -0.22% (Sharpe -0.08; positive = its names lagged the market); long share 110%. Raw: long 10.21%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.59% | 1.24 | 0.25 |
| mid | 4% | 0.08% | 0.06 | 0.30 |
| high | 21% | 0.45% | 0.33 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FARO@2004-01-02 | FARO | 0.137% | 6.5% | 2517 |
| PAMT@2012-03-22 | HEAR | 0.131% | 6.2% | 567 |
| OSTK@2004-01-02 | OSTK | -0.128% | -6.1% | 1804 |
| GEB@2004-01-02 | INO | 0.127% | 6.0% | 1075 |
| SZYM@2011-05-27 | SZYM | 0.110% | 5.2% | 523 |
| WDC@2004-01-02 | WDC | 0.093% | 4.4% | 2517 |
| PLT@2004-01-02 | POLY | -0.091% | -4.3% | 2517 |
| SMTC@2004-01-02 | SMTC | -0.084% | -4.0% | 2517 |
| TNC@2004-01-02 | TNC | 0.082% | 3.9% | 2185 |
| BE@2018-07-25 | BE | 0.079% | 3.7% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00724 | -58.1% | 0.4206% | 2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00477 | 87.7% | -0.4184% | -2.0% |  |
| 2014-07-24 | LOGI@2004-01-02 | LOGI | 0.02824 | 14.6% | 0.4132% | 2.0% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | -0.00828 | 43.1% | -0.3574% | -1.7% |  |
| 2018-02-02 | PI@2016-07-21 | PI | 0.00742 | -46.8% | -0.3472% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00199 | 168.1% | -0.3351% | -1.6% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00679 | 45.9% | 0.3118% | 1.5% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | 0.00642 | 47.6% | 0.3055% | 1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00335 | 91.1% | 0.3048% | 1.4% |  |
| 2013-07-18 | JAKK@2004-01-02 | JAKK | -0.00720 | -39.1% | 0.2812% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.21 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **59,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
