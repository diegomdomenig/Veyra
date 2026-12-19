# r2_nw41_rumor_unconfirmed_fade__k5_w30

Post-hoc: as main, starting at row k+5, 30 rows.

Family NW, catalogue idea NW41; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.44 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.54 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 30% / -117% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 1.18% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.37 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.11 | -0.02 |
| residual Sharpe after momentum and reversal | 0.44 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.46 |
| rank IC x 100 | -0.06 | -0.06 |
| IC t-stat | -0.12 | -0.16 |
| P&L t-stat, gross, unsmoothed | 0.17 | -0.03 |
| Sharpe, gross, best-net half-life | 0.42 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.21 |
| best-net half-life | 20 | 20 |
| style R² | 0.12 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.42 | **0.44** | -0.10 | 0.08 | 0.03 |
| unsmoothed (h0) | 0.11 | 0.12 | -0.13 | 0.16 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.07 | -0.13 | -0.04 | -0.02 | -0.14 | -0.14 | -0.08 | 0.01 | -0.05 | 0.05 | 0.04 | 0.06 | 0.05 | 0.06 | 0.12 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.11 | -1.20% | 1.45% | 11.5% |
| 2 | -0.23 | 0.07 | -0.94% | 0.99% | 7.8% |
| 5 | -0.18 | 0.09 | -0.70% | 0.81% | 6.5% |
| 10 | -0.08 | 0.17 | -0.28% | 0.68% | 5.4% |
| 20 | 0.18 | 0.42 | 0.62% | 0.54% | 4.3% |
| 40 | 0.08 | 0.31 | 0.25% | 0.44% | 3.5% |
| 60 | 0.03 | 0.26 | 0.09% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | 0.02 | 0.00 | 0.03 | 0.01 | -0.07 | -0.04 | 0.03 | 0.02 | 0.09 | 0.11 | 0.22 | 0.13 | 0.06 | 0.13 | 0.21 | 0.22 | 0.17 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -1.07 | 1.61 | 1.34 | 0.30 | -0.06 | 1.61 | 1.34 |
| 2023 | 0.96 | -0.51 | -0.73 | -0.10 | -0.51 | -0.51 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.42

- Top 1% of name-days: -90% of the gross P&L (30% of the absolute contributions); top 10 names: -117%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.66% against 1.40%).
- Against the market: long side 0.21% a year (Sharpe 0.09), short side 1.18% (Sharpe 0.30; positive = its names lagged the market); long share 15%. Raw: long 1.12%, short 0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.33% | 0.19 | 0.20 |
| mid | -0% | -0.00% | -0.00 | 0.30 |
| high | 77% | 1.08% | 0.45 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYTK@2004-04-29 | CYTK | -0.973% | -69.3% | 501 |
| GCT@2022-08-18 | GCT | -0.759% | -54.0% | 40 |
| COIN@2021-04-14 | COIN | -0.655% | -46.6% | 438 |
| JWS@2020-07-06 | CANO | 0.626% | 44.5% | 103 |
| CUTR@2004-03-31 | CUTR | 0.483% | 34.4% | 461 |
| BYND@2019-05-02 | BYND | 0.446% | 31.8% | 501 |
| SMCI@2007-03-29 | SMCI | -0.445% | -31.7% | 376 |
| ACCD@2020-07-02 | ACCD | -0.364% | -25.9% | 501 |
| RAD@2004-01-02 | RAD | 0.356% | 25.3% | 231 |
| ZUO@2018-04-12 | ZUO | -0.355% | -25.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-12-27 | CYTK@2004-04-29 | CYTK | -0.01585 | 82.5% | -1.3079% | -46.8% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.01259 | 66.5% | -0.8372% | -30.0% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | -0.02193 | -34.8% | 0.7637% | 27.3% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.01872 | -35.0% | 0.6559% | 23.5% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.01328 | -42.5% | 0.5647% | 20.2% |  |
| 2023-02-02 | COIN@2021-04-14 | COIN | -0.02159 | 24.0% | -0.5178% | -18.5% |  |
| 2023-12-18 | GCT@2022-08-18 | GCT | -0.02481 | 19.0% | -0.4703% | -16.8% |  |
| 2023-12-21 | CYTK@2004-04-29 | CYTK | -0.01749 | 25.5% | -0.4456% | -16.0% |  |
| 2023-12-01 | GCT@2022-08-18 | GCT | -0.02041 | 21.4% | -0.4368% | -15.6% |  |
| 2023-03-22 | GME@2004-01-02 | GME | -0.01187 | 35.2% | -0.4182% | -15.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -186% of the gross P&L (42% of the absolute contributions); top 10 names: -189%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.36% against 0.49%).
- Against the market: long side 0.66% a year (Sharpe 0.23), short side -0.19% (Sharpe -0.04; positive = its names lagged the market); long share 141%. Raw: long 1.57%, short -1.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 203% | 1.00% | 0.44 | 0.21 |
| mid | 194% | 0.95% | 0.33 | 0.30 |
| high | -297% | -1.46% | -0.44 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JWS@2020-07-06 | CANO | 0.954% | 193.6% | 103 |
| MRTX@2013-07-15 | MRTX | 0.937% | 190.0% | 501 |
| TSLA@2010-06-29 | TSLA | -0.760% | -154.1% | 501 |
| DWAC@2021-09-30 | DWAC | -0.681% | -138.1% | 312 |
| GCT@2022-08-18 | GCT | -0.674% | -136.7% | 40 |
| TGTX@2013-05-30 | TGTX | -0.654% | -132.7% | 416 |
| JWN@2004-01-02 | JWN | -0.518% | -105.0% | 501 |
| BBBY@2004-01-02 | BBBY | 0.458% | 93.0% | 190 |
| AUPH@2014-09-02 | AUPH | 0.448% | 90.9% | 462 |
| NVDA@2004-01-02 | NVDA | -0.442% | -89.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.02664 | 66.5% | -1.7706% | -180.7% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.02458 | -42.5% | 1.0452% | 106.6% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.02806 | -35.0% | 0.9832% | 100.3% |  |
| 2022-12-07 | MRTX@2013-07-15 | MRTX | -0.02901 | -30.7% | 0.8894% | 90.7% |  |
| 2022-08-22 | SGFY@2021-02-11 | SGFY | -0.02688 | 32.1% | -0.8622% | -88.0% |  |
| 2022-12-06 | MRTX@2013-07-15 | MRTX | -0.03294 | -22.9% | 0.7541% | 76.9% |  |
| 2023-11-10 | GRPN@2011-11-04 | GRPN | -0.02163 | -34.8% | 0.7532% | 76.9% |  |
| 2022-12-12 | COUP@2016-10-06 | COUP | -0.02771 | 26.7% | -0.7391% | -75.4% |  |
| 2023-12-01 | GCT@2022-08-18 | GCT | -0.03212 | 21.4% | -0.6874% | -70.1% |  |
| 2023-02-07 | OSH@2020-08-06 | OSH | -0.02193 | 29.7% | -0.6523% | -66.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.39 | -0.41 |

## Trials

Trials in this window, every evaluation counted: **5,888**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
