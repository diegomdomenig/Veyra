# r2_nw39_channel_reaction_drift__g_rum

Single group RUM (rumors): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.80 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.69 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 49% / 47% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0116 / 2.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | 3.65% |
| daily turnover | 29.2% |
| cost-model cost a year | 16.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 5.98% / 1.58% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.22 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.39 | 0.21 |
| residual Sharpe after momentum and reversal | 0.80 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.21 |
| rank IC x 100 | 0.12 | 0.03 |
| IC t-stat | 2.50 | 0.64 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.62 |
| Sharpe, gross, best-net half-life | 0.69 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | -0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.69 | **0.80** | -0.05 | -0.36 | 0.02 |
| unsmoothed (h0) | 0.39 | 0.52 | -0.12 | -0.41 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | -0.04 | -0.02 | 0.04 | -0.04 | -0.02 | 0.10 | -0.01 | 0.02 | 0.02 | 0.01 | 0.01 | -0.03 | -0.05 | 0.02 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.39 | -1.97% | 6.23% | 49.4% |
| 2 | 0.33 | 0.69 | 3.65% | 3.68% | 29.2% |
| 5 | 0.02 | 0.30 | 0.18% | 2.31% | 18.3% |
| 10 | -0.50 | -0.26 | -3.74% | 1.55% | 12.3% |
| 20 | -0.75 | -0.53 | -4.48% | 1.04% | 8.2% |
| 40 | -0.87 | -0.67 | -4.34% | 0.74% | 5.9% |
| 60 | -0.90 | -0.71 | -4.18% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.08 | 0.00 | -0.02 | 0.02 | -0.01 | -0.01 | -0.07 | -0.10 | -0.01 | -0.02 | -0.02 | -0.02 | -0.06 | -0.06 | -0.08 | -0.09 | -0.13 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.07 | -0.17 | -0.10 | -0.36 | 0.07 | -0.17 |
| 2013 | 0.26 | -0.39 | -0.98 | 0.28 | -0.50 | -0.39 | -0.98 |
| 2014 | 0.13 | 2.56 | 2.07 | 1.44 | 0.67 | 2.56 | 2.07 |
| 2015 | 0.01 | -0.35 | -0.90 | 0.29 | -0.52 | -0.35 | -0.90 |
| 2016 | 0.01 | 1.00 | 0.69 | 1.14 | 0.65 | 1.00 | 0.69 |
| 2017 | 0.04 | 1.01 | 0.52 | 1.41 | 0.61 | 1.01 | 0.52 |
| 2018 | 0.36 | 1.96 | 1.57 | 2.36 | 1.70 | 1.96 | 1.57 |
| 2019 | -0.00 | -1.03 | -1.45 | -0.81 | -1.43 | -1.03 | -1.45 |
| 2020 | -0.00 | -0.09 | -0.39 | -1.53 | -1.94 | -0.09 | -0.39 |
| 2021 | 0.28 | 1.69 | 1.48 | 0.68 | 0.22 | 1.69 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.69

- Top 1% of name-days: 88% of the gross P&L (49% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 6.94% against 7.56%).
- Against the market: long side 5.98% a year (Sharpe 0.71), short side 1.58% (Sharpe 0.18; positive = its names lagged the market); long share 79%. Raw: long 13.48%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.05% | 0.02 | 0.05 |
| mid | 41% | 3.09% | 0.47 | 0.16 |
| high | 58% | 4.42% | 0.51 | 0.72 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 1.313% | 17.4% | 1662 |
| TWTR@2013-11-07 | TWTR | 1.144% | 15.1% | 1690 |
| BCRX@2004-01-02 | BCRX | 0.859% | 11.4% | 202 |
| BA@2004-01-02 | BA | -0.852% | -11.3% | 2163 |
| MU@2004-01-02 | MU | -0.728% | -9.6% | 1847 |
| PENN@2004-01-02 | PENN | 0.627% | 8.3% | 388 |
| MRNA@2018-12-07 | MRNA | 0.592% | 7.8% | 305 |
| AAPL@2004-01-02 | AAPL | 0.590% | 7.8% | 2267 |
| SNAP@2017-03-02 | SNAP | 0.578% | 7.6% | 776 |
| FB@2012-05-18 | FB | -0.533% | -7.0% | 2105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-19 | LBIO@2015-02-26 | IOVA | -0.26161 | -39.5% | 10.3209% | 13.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.13627 | 73.9% | 10.0640% | 13.3% |  |
| 2021-05-17 | BCRX@2004-01-02 | BCRX | 0.43962 | 12.0% | 5.2727% | 7.0% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.29271 | 14.8% | -4.3378% | -5.7% |  |
| 2021-07-07 | BHVN@2017-05-04 | BHVN | 0.30604 | 13.6% | 4.1486% | 5.5% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.09560 | 43.3% | 4.1416% | 5.5% |  |
| 2020-06-12 | LCC@2005-09-27 | AAL | 0.23178 | 16.4% | 3.8039% | 5.0% |  |
| 2019-06-03 | CY@2004-01-02 | CY | 0.14946 | 23.8% | 3.5646% | 4.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.04594 | 77.5% | -3.5617% | -4.7% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.06550 | 51.9% | 3.3971% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -25% of the gross P&L (15% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 4.42% against 4.44%).
- Against the market: long side 5.41% a year (Sharpe 0.66), short side -0.99% (Sharpe -0.11; positive = its names lagged the market); long share 122%. Raw: long 10.33%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.89% | -0.31 | 0.04 |
| mid | 41% | 1.82% | 0.29 | 0.12 |
| high | 79% | 3.50% | 0.37 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 1.175% | 26.5% | 93 |
| BA@2004-01-02 | BA | -1.036% | -23.4% | 843 |
| VVUS@2004-01-02 | VVUS | -0.886% | -20.0% | 11 |
| SNAP@2017-03-02 | SNAP | 0.839% | 18.9% | 116 |
| BIIB@2004-01-02 | BIIB | -0.755% | -17.0% | 158 |
| TSLA@2010-06-29 | TSLA | 0.587% | 13.2% | 1123 |
| MU@2004-01-02 | MU | -0.504% | -11.4% | 214 |
| ANAC@2010-11-24 | ANAC | 0.493% | 11.1% | 10 |
| DB@2004-01-02 | DB | 0.477% | 10.8% | 409 |
| ABX@2004-01-02 | ABX | 0.460% | 10.4% | 23 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.13822 | 73.9% | 10.2082% | 23.0% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.20470 | 44.0% | -9.0016% | -20.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.11328 | 77.5% | -8.7834% | -19.8% |  |
| 2020-06-11 | LCC@2005-09-27 | AAL | 0.29293 | -15.5% | -4.5436% | -10.3% |  |
| 2020-03-10 | CY@2004-01-02 | CY | -0.09144 | 48.9% | -4.4702% | -10.1% |  |
| 2019-06-03 | CY@2004-01-02 | CY | 0.18099 | 23.8% | 4.3166% | 9.7% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.07821 | 51.9% | 4.0567% | 9.2% |  |
| 2016-03-01 | PTCT@2013-06-20 | PTCT | -0.13200 | -30.5% | 4.0197% | 9.1% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.07140 | 55.9% | 3.9934% | 9.0% |  |
| 2017-05-09 | VRX@2004-01-02 | VRX | 0.14553 | 24.1% | 3.5072% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.01 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **75,924**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
