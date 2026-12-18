# r2_in10_buy_dip__nofall

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); diagnostic, the complement: 1 per purchase with Z > -2 (no sharp fall before it), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 643% / 31% / 108% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / -0.08% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.39 |
| residual Sharpe after momentum and reversal | 0.40 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.37 |
| rank IC x 100 | 0.18 | 0.09 |
| IC t-stat | 1.15 | 0.72 |
| P&L t-stat, gross, unsmoothed | 0.85 | 1.17 |
| Sharpe, gross, best-net half-life | -0.00 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.40** | -0.13 | 0.01 | 0.07 |
| unsmoothed (h0) | 0.29 | 0.40 | -0.13 | 0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.18 | -0.17 | -0.08 | 0.04 | -0.02 | -0.43 | -0.07 | -0.28 | -0.07 | 0.31 | 0.34 | 0.24 | 0.38 | -0.20 | 0.35 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.29 | -1.64% | 2.04% | 16.2% |
| 2 | -0.73 | 0.04 | -1.54% | 1.38% | 10.9% |
| 5 | -0.62 | -0.00 | -1.25% | 0.99% | 7.8% |
| 10 | -0.53 | -0.03 | -1.01% | 0.70% | 5.6% |
| 20 | -0.46 | -0.04 | -0.85% | 0.53% | 4.2% |
| 40 | -0.36 | -0.00 | -0.66% | 0.41% | 3.2% |
| 60 | -0.34 | -0.00 | -0.62% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.23 | 0.24 | 0.27 | 0.24 | 0.33 | 0.32 | 0.32 | 0.39 | 0.30 | 0.42 | 0.40 | 0.37 | 0.36 | 0.36 | 0.34 | 0.29 | 0.24 | 0.10 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.84 | 0.03 | 0.84 | 0.03 | 0.42 | 0.16 |
| 2013 | -0.04 | 3.41 | 2.01 | 3.41 | 2.01 | 1.02 | 0.57 |
| 2014 | 0.08 | -2.23 | -3.51 | -2.23 | -3.51 | -1.62 | -2.05 |
| 2015 | -0.19 | -1.63 | -2.56 | -1.63 | -2.56 | -1.29 | -1.60 |
| 2016 | 0.04 | 1.07 | 0.11 | 1.07 | 0.11 | 2.00 | 1.64 |
| 2017 | -0.10 | 0.91 | -0.22 | 0.91 | -0.22 | 0.36 | -0.10 |
| 2018 | 0.36 | 0.75 | -0.43 | 0.75 | -0.43 | -0.75 | -1.13 |
| 2019 | 0.90 | 1.37 | -0.01 | 1.37 | -0.01 | 2.26 | 1.94 |
| 2020 | 0.69 | -0.97 | -1.86 | -0.97 | -1.86 | -1.29 | -1.55 |
| 2021 | -0.12 | 0.35 | -0.73 | 0.35 | -0.73 | -0.51 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 643% of the gross P&L (31% of the absolute contributions); top 10 names: 108%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.58% against 0.63%).
- Against the market: long side 0.30% a year (Sharpe 0.10), short side 0.32% (Sharpe 0.19; positive = its names lagged the market); long share 48%. Raw: long 8.45%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | 0.82% | 0.62 | 0.31 |
| mid | -35% | -0.22% | -0.14 | 0.30 |
| high | 5% | 0.03% | 0.03 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.188% | 29.8% | 2187 |
| AXK@2004-01-02 | AXDX | 0.119% | 18.9% | 1215 |
| ARVN@2018-09-27 | ARVN | 0.111% | 17.6% | 466 |
| CADE@2017-04-13 | CADE | 0.104% | 16.5% | 720 |
| KOD@2018-10-04 | KOD | 0.096% | 15.2% | 445 |
| SM@2004-01-02 | SM | -0.093% | -14.8% | 2173 |
| OFG@2004-01-02 | OFG | 0.085% | 13.5% | 2374 |
| FCBP@2004-01-02 | PACW | -0.083% | -13.1% | 2374 |
| VBTX@2014-10-09 | VBTX | 0.078% | 12.4% | 685 |
| ATU@2004-01-02 | EPAC | 0.075% | 11.9% | 2374 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01123 | 199.7% | 2.2436% | 35.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00761 | 95.1% | 0.7236% | 11.5% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.01667 | 35.5% | 0.5918% | 9.4% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.01221 | -34.4% | -0.4202% | -6.7% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.01062 | 39.3% | 0.4173% | 6.6% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.02206 | 18.1% | 0.3999% | 6.3% |  |
| 2015-10-28 | SLCA@2012-02-01 | SLCA | 0.01767 | 22.3% | 0.3946% | 6.3% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00573 | 67.6% | 0.3874% | 6.2% |  |
| 2015-11-02 | CONN@2004-01-02 | CONN | 0.01883 | 19.3% | 0.3633% | 5.8% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | 0.01116 | -32.3% | -0.3610% | -5.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.28 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **40,126**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
