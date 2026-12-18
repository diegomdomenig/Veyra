# r2_xs21_ea_insider_contra_response__out

Control: the same contra buys outside the post-release window (no release in K-15 .. K), R = sign(Z(K-14, K-1)) where |Z| >= 1 (abnormal move over the 14 sessions before K), x = ln(1 + bps) (1 + |Z| / 3), DEC(x, 40).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1079% / 29% / 373% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0063 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -0.14% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.11 | -0.03 |
| residual Sharpe after momentum and reversal | 0.22 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.24 |
| rank IC x 100 | 0.43 | 0.24 |
| IC t-stat | 1.41 | 1.11 |
| P&L t-stat, gross, unsmoothed | -0.34 | -0.09 |
| Sharpe, gross, best-net half-life | 0.06 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **0.22** | -0.31 | 0.05 | 0.25 |
| unsmoothed (h0) | -0.11 | -0.20 | -0.14 | 0.15 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.19 | -0.11 | -0.05 | -0.01 | 0.01 | -0.44 | -0.07 | -0.26 | -0.03 | 0.26 | 0.36 | 0.26 | 0.33 | -0.19 | 0.32 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.11 | -1.08% | 0.71% | 5.7% |
| 2 | -0.53 | -0.29 | -1.41% | 0.55% | 4.3% |
| 5 | -0.30 | -0.07 | -0.84% | 0.52% | 4.2% |
| 10 | -0.36 | -0.14 | -1.06% | 0.50% | 4.0% |
| 20 | -0.19 | 0.00 | -0.57% | 0.40% | 3.2% |
| 40 | -0.31 | -0.11 | -0.93% | 0.39% | 3.1% |
| 60 | -0.15 | 0.06 | -0.44% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.46 | 0.40 | 0.54 | 0.68 | 0.63 | 0.68 | 0.55 | 0.46 | 0.48 | 0.58 | 0.51 | 0.79 | 0.74 | 0.80 | 0.81 | 0.79 | 0.89 | 0.94 | 0.84 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.09 | 1.34 | 1.06 | -0.35 | -0.87 | 1.34 | 1.06 |
| 2013 | 0.13 | 1.41 | 1.14 | 1.08 | 0.72 | 1.41 | 1.14 |
| 2014 | 0.87 | -1.46 | -1.72 | -0.95 | -1.20 | -1.46 | -1.72 |
| 2015 | -0.34 | -1.54 | -1.69 | -0.60 | -0.91 | -1.54 | -1.69 |
| 2016 | 0.47 | 1.24 | 1.02 | 0.29 | -0.01 | 1.24 | 1.02 |
| 2017 | 0.08 | -0.40 | -0.63 | 0.28 | -0.00 | -0.40 | -0.63 |
| 2018 | 0.80 | 0.16 | -0.09 | -0.55 | -0.85 | 0.16 | -0.09 |
| 2019 | 0.18 | 0.59 | 0.38 | 0.18 | -0.26 | 0.59 | 0.38 |
| 2020 | 0.47 | 0.28 | 0.10 | -0.30 | -0.61 | 0.28 | 0.10 |
| 2021 | 1.50 | 0.17 | -0.03 | 0.13 | -0.14 | 0.17 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: 1079% of the gross P&L (29% of the absolute contributions); top 10 names: 373%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.18% against 0.16%).
- Against the market: long side 0.30% a year (Sharpe 0.08), short side -0.14% (Sharpe -0.08; positive = its names lagged the market); long share 193%. Raw: long 7.34%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.04% | 0.02 | 0.33 |
| mid | 213% | 0.34% | 0.21 | 0.30 |
| high | -137% | -0.22% | -0.16 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VOG@2011-03-01 | EOX | -0.216% | -135.7% | 87 |
| MNK@2013-07-01 | MNK | -0.198% | -124.1% | 1260 |
| AXK@2004-01-02 | AXDX | 0.172% | 108.2% | 1255 |
| DCO@2004-01-02 | DCO | 0.144% | 90.7% | 809 |
| IPOA@2017-09-29 | SPCE | 0.135% | 84.6% | 412 |
| FTAI@2015-05-15 | FTAI | 0.125% | 78.6% | 336 |
| ZONA@2004-01-02 | RPRX | 0.117% | 73.4% | 609 |
| HEES@2006-01-31 | HEES | 0.106% | 66.7% | 2217 |
| SM@2004-01-02 | SM | 0.104% | 65.5% | 2054 |
| INSM@2004-01-02 | INSM | 0.104% | 65.3% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.01064 | 119.6% | 1.2725% | 80.0% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.01364 | 76.3% | 1.0412% | 65.4% |  |
| 2017-03-23 | FLXN@2014-02-12 | FLXN | 0.02250 | 33.4% | 0.7512% | 47.2% |  |
| 2014-11-07 | KMRT@2004-01-02 | SHLD | 0.02027 | 31.0% | 0.6293% | 39.6% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.01225 | -48.6% | -0.5951% | -37.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00654 | 75.0% | 0.4899% | 30.8% |  |
| 2017-04-26 | FLXN@2014-02-12 | FLXN | 0.02199 | -20.6% | -0.4540% | -28.5% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.00769 | 58.3% | 0.4478% | 28.1% |  |
| 2014-10-20 | KMRT@2004-01-02 | SHLD | 0.01925 | 23.1% | 0.4438% | 27.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00467 | 92.5% | 0.4323% | 27.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -824% of the gross P&L (42% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.27% against -0.27%).
- Against the market: long side -0.19% a year (Sharpe -0.06), short side -0.08% (Sharpe -0.05; positive = its names lagged the market); long share 72%. Raw: long 3.08%, short -3.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 328% | -0.89% | -0.62 | 0.13 |
| mid | -160% | 0.44% | 0.29 | 0.12 |
| high | -68% | 0.18% | 0.15 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VOG@2011-03-01 | EOX | -0.183% | 67.4% | 32 |
| RRGB@2004-01-02 | RRGB | -0.174% | 64.2% | 934 |
| ZONA@2004-01-02 | RPRX | 0.173% | -63.9% | 248 |
| SM@2004-01-02 | SM | -0.143% | 52.8% | 868 |
| SLCA@2012-02-01 | SLCA | 0.104% | -38.3% | 659 |
| CRZO@2004-01-02 |  | 0.096% | -35.5% | 791 |
| IPOA@2017-09-29 | SPCE | 0.094% | -34.6% | 157 |
| PTLA@2013-05-22 | PTLA | 0.094% | -34.6% | 596 |
| ZINC@2007-08-10 | ZINC | -0.089% | 33.0% | 357 |
| MNK@2013-07-01 | MNK | -0.086% | 31.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.02375 | 76.3% | 1.8135% | -67.0% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.01771 | 46.6% | 0.8246% | -30.4% |  |
| 2018-10-05 | CUTR@2004-03-31 | CUTR | 0.02082 | -26.1% | -0.5426% | 20.0% |  |
| 2013-10-28 | BTH@2004-01-02 | BTH | 0.02372 | 21.5% | 0.5093% | -18.8% |  |
| 2017-08-02 | AMC@2013-12-18 | AMC | 0.01802 | -26.9% | -0.4852% | 17.9% |  |
| 2015-11-03 | UNT@2004-01-02 | UNT | 0.02244 | 21.3% | 0.4787% | -17.7% |  |
| 2014-10-20 | KMRT@2004-01-02 | SHLD | 0.02043 | 23.1% | 0.4710% | -17.4% |  |
| 2019-08-07 | BECN@2004-09-23 | BECN | 0.02210 | -21.1% | -0.4661% | 17.2% |  |
| 2017-11-02 | NWL@2004-01-02 | NWL | 0.01689 | -26.8% | -0.4527% | 16.7% |  |
| 2012-08-07 | DCO@2004-01-02 | DCO | 0.01525 | 28.4% | 0.4336% | -16.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.52 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **44,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
