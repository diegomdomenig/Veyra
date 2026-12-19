# r2_fc31_cfo_resid_10q__h3

r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / assets[1]), each session over names whose 10-Q became usable in the last 63 sessions; DECAY(r, 3) from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.88** |
| Sharpe, gross, unsmoothed | 1.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.91 / 1.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.91 / 1.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 17% / 3% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 4.33 |
| IC t-stat (Newey-West, 10 lags) | 5.89 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0219 / 6.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.88 | 1.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.88 | 1.80 |
| residual Sharpe after momentum and reversal | 1.91 | 1.83 |
| Sharpe, gross, returns clipped at ±30% | 1.91 | 1.81 |
| rank IC x 100 | 0.58 | 0.60 |
| IC t-stat | 5.89 | 6.16 |
| P&L t-stat, gross, unsmoothed | 4.70 | 4.69 |
| Sharpe, gross, best-net half-life | 0.59 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.88 | **1.91** | 0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 1.88 | 1.91 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.01 | 0.00 | -0.00 | -0.08 | 0.29 | 0.03 | 0.10 | 0.04 | -0.11 | -0.13 | -0.02 | -0.12 | 0.18 | 0.12 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 1.88 | -0.54% | 3.76% | 29.9% |
| 2 | -0.43 | 1.08 | -0.64% | 2.16% | 17.1% |
| 5 | -0.48 | 0.64 | -0.84% | 1.83% | 14.5% |
| 10 | -0.63 | 0.72 | -0.84% | 1.62% | 12.9% |
| 20 | -0.44 | 0.48 | -0.59% | 1.00% | 7.9% |
| 40 | 0.10 | 0.57 | 0.15% | 0.45% | 3.5% |
| 60 | 0.16 | 0.59 | 0.26% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.25 | 0.22 | 0.22 | 0.22 | 0.07 | 0.07 | 0.06 | 0.23 | 0.25 | 0.16 | 0.10 | 0.09 | 0.05 | 0.15 | 0.07 | 0.02 | 0.02 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 1.37 | -1.32 | 1.37 | -1.32 | 1.62 | 1.18 |
| 2013 | 0.43 | 2.61 | -0.45 | 2.61 | -0.45 | 1.20 | 0.62 |
| 2014 | 0.01 | 1.78 | -0.86 | 1.78 | -0.86 | -0.09 | -0.64 |
| 2015 | 0.92 | 3.46 | 1.22 | 3.46 | 1.22 | 2.14 | 1.68 |
| 2016 | 0.92 | 2.51 | 0.87 | 2.51 | 0.87 | -0.64 | -1.13 |
| 2017 | 1.63 | 4.02 | 1.70 | 4.02 | 1.70 | 0.53 | 0.15 |
| 2018 | 1.22 | 2.76 | 0.65 | 2.76 | 0.65 | 2.41 | 2.00 |
| 2019 | 0.19 | -0.06 | -2.58 | -0.06 | -2.58 | 0.10 | -0.30 |
| 2020 | 0.10 | 0.11 | -1.81 | 0.11 | -1.81 | -2.02 | -2.39 |
| 2021 | 0.04 | 0.82 | -1.21 | 0.82 | -1.21 | 1.60 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.88

- Top 1% of name-days: 26% of the gross P&L (17% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.91 (return a year 3.30% against 3.29%).
- Against the market: long side 1.92% a year (Sharpe 1.23), short side 1.38% (Sharpe 0.80; positive = its names lagged the market); long share 58%. Raw: long 2.74%, short 0.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 2.25% | 1.72 | 0.08 |
| mid | 13% | 0.44% | 0.38 | 0.09 |
| high | 18% | 0.60% | 0.57 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HRIw@2016-06-20 | HRI | -0.113% | -3.4% | 50 |
| AMTX@2014-06-06 | AMTX | -0.113% | -3.4% | 6 |
| SCMP@2007-08-02 | SCMP | 0.099% | 3.0% | 25 |
| HAL@2004-01-02 | HAL | 0.078% | 2.4% | 105 |
| ENTA@2013-03-21 | ENTA | 0.075% | 2.3% | 61 |
| CREE@2004-01-02 | WOLF | -0.073% | -2.2% | 50 |
| BHI@2004-01-02 | BKR | 0.072% | 2.2% | 84 |
| VSAT@2004-01-02 | VSAT | 0.072% | 2.2% | 82 |
| CLSK@2020-01-24 | CLSK | -0.069% | -2.1% | 6 |
| ALLE@2013-12-02 | ALLE | 0.069% | 2.1% | 65 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-18 | AMTX@2014-06-06 | AMTX | -0.06115 | 20.9% | -1.2808% | -3.9% |  |
| 2020-04-29 | HRIw@2016-06-20 | HRI | -0.04855 | 18.9% | -0.9155% | -2.8% |  |
| 2016-03-15 | SCMP@2007-08-02 | SCMP | -0.09077 | -9.2% | 0.8333% | 2.5% |  |
| 2021-02-18 | CLSK@2020-01-24 | CLSK | -0.02552 | 25.9% | -0.6601% | -2.0% |  |
| 2020-04-29 | TCBI@2004-01-02 | TCBI | 0.05661 | 11.0% | 0.6201% | 1.9% |  |
| 2020-04-29 | HAL@2004-01-02 | HAL | 0.03334 | 15.8% | 0.5253% | 1.6% |  |
| 2017-03-13 | ATRA@2014-10-16 | ATRA | -0.06307 | 8.1% | -0.5105% | -1.6% |  |
| 2021-05-18 | URGN@2017-05-04 | URGN | -0.04517 | 10.5% | -0.4755% | -1.4% |  |
| 2016-02-10 | OLG@2004-01-02 | BRS | -0.03256 | -14.2% | 0.4613% | 1.4% |  |
| 2016-02-03 | PLT@2004-01-02 | PLT | 0.08618 | 5.3% | 0.4554% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.00 | 0.38 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **74,405**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
