# r2_pa27_pci_pairs__ctrl_eg5

Control: __ctrl_eg with 5 pairs per stock (like-for-like with the main).

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.04 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.04 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / -0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.91 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.91 |
| residual Sharpe after momentum and reversal | 0.86 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.94 |
| rank IC x 100 | -0.03 | -0.07 |
| IC t-stat | -0.26 | -0.62 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.48 |
| Sharpe, gross, best-net half-life | 0.32 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.86** | -0.12 | 0.26 | 0.34 |
| unsmoothed (h0) | 0.99 | 0.86 | -0.12 | 0.26 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.18 | -0.13 | -0.05 | 0.04 | 0.05 | -0.67 | -0.06 | -0.27 | -0.23 | 0.29 | 0.29 | 0.24 | 0.23 | -0.24 | 0.53 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | 0.99 | -1.98% | 3.62% | 28.7% |
| 2 | -0.26 | 0.89 | -0.48% | 1.84% | 14.6% |
| 5 | -0.17 | 0.75 | -0.30% | 1.39% | 11.1% |
| 10 | -0.19 | 0.57 | -0.35% | 1.15% | 9.1% |
| 20 | -0.09 | 0.49 | -0.16% | 0.85% | 6.8% |
| 40 | -0.09 | 0.34 | -0.18% | 0.63% | 5.0% |
| 60 | -0.05 | 0.32 | -0.11% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.05 | -0.09 | -0.07 | -0.07 | -0.09 | -0.07 | -0.07 | -0.04 | 0.00 | -0.04 | -0.04 | -0.09 | -0.07 | -0.05 | -0.11 | -0.13 | -0.18 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.91 | 0.35 | 2.91 | 0.35 | 1.53 | 1.16 |
| 2013 | 0.17 | 1.78 | -1.56 | 1.78 | -1.56 | 0.71 | 0.09 |
| 2014 | -0.08 | -0.99 | -4.03 | -0.99 | -4.03 | -0.01 | -0.59 |
| 2015 | -0.45 | 0.05 | -2.78 | 0.05 | -2.78 | -2.13 | -2.62 |
| 2016 | 0.14 | 0.43 | -2.03 | 0.43 | -2.03 | 0.86 | 0.38 |
| 2017 | 0.06 | 1.08 | -1.51 | 1.08 | -1.51 | 0.99 | 0.46 |
| 2018 | -0.66 | -1.31 | -4.31 | -1.31 | -4.31 | -0.60 | -1.10 |
| 2019 | -0.20 | -0.39 | -3.00 | -0.39 | -3.00 | 0.43 | 0.03 |
| 2020 | 0.10 | 2.64 | 1.60 | 2.64 | 1.60 | 0.86 | 0.65 |
| 2021 | 0.12 | 1.59 | -0.25 | 1.59 | -0.25 | 0.10 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 1.88% against 1.88%).
- Against the market: long side 1.27% a year (Sharpe 0.69), short side 0.61% (Sharpe 0.35; positive = its names lagged the market); long share 68%. Raw: long 9.16%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.47% | 0.48 | 0.29 |
| mid | 12% | 0.23% | 0.23 | 0.33 |
| high | 63% | 1.18% | 1.01 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.075% | 4.0% | 648 |
| TEX@2004-01-02 | TEX | 0.075% | 4.0% | 2220 |
| WGO@2004-01-02 | WGO | 0.060% | 3.2% | 889 |
| PBYI@2012-10-19 | PBYI | -0.059% | -3.1% | 659 |
| PVAC@2016-12-28 | PVAC | 0.057% | 3.0% | 153 |
| CNK@2007-04-24 | CNK | 0.051% | 2.7% | 559 |
| DIOD@2004-01-02 | DIOD | -0.051% | -2.7% | 1821 |
| RRC@2004-01-02 | RRC | -0.049% | -2.6% | 1461 |
| BC@2004-01-02 | BC | 0.047% | 2.5% | 1727 |
| DVN@2004-01-02 | DVN | -0.047% | -2.5% | 2271 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00621 | 124.5% | 0.7737% | 4.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00405 | 146.0% | 0.5911% | 3.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00364 | 119.6% | 0.4351% | 2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00102 | 295.4% | -0.3016% | -1.6% |  |
| 2020-03-24 | WHR@2004-01-02 | WHR | 0.00951 | 29.6% | 0.2811% | 1.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00230 | 106.0% | 0.2441% | 1.3% |  |
| 2020-03-24 | GPS@2004-01-02 | GPS | 0.00827 | 29.5% | 0.2436% | 1.3% |  |
| 2020-04-06 | PRLB@2012-02-24 | PRLB | 0.01526 | 15.2% | 0.2325% | 1.2% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | -0.00618 | 37.3% | -0.2307% | -1.2% |  |
| 2020-04-06 | IBP@2014-02-13 | IBP | 0.01073 | 21.2% | 0.2272% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.11 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **68,133**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
