# r2_ow46_press_levered_hf

Holder pressure from levered hedge funds: 13F holders' leave-one-out book returns weighted by Own x the percentile of LEV = ADV RAUM / 13F value, ORTH on own and industry returns; HF filers, g = LEV percentile, w = 10, SNAP, ORTH (catalogue).

Family OW, catalogue idea OW46; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 15% / 7% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 1.78 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.61 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 7.1% |
| cost-model cost a year | 2.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.82% / 2.25% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.37 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.74 | 0.11 |
| residual Sharpe after momentum and reversal | 0.85 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.29 |
| rank IC x 100 | 0.26 | 0.02 |
| IC t-stat | 1.78 | 0.13 |
| P&L t-stat, gross, unsmoothed | 0.90 | 0.17 |
| Sharpe, gross, best-net half-life | 0.48 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.29 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.85** | -0.06 | -0.17 | 0.08 |
| unsmoothed (h0) | 0.74 | 0.85 | -0.06 | -0.17 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.25 | -0.16 | -0.06 | -0.08 | -0.06 | 0.18 | 0.20 | -0.22 | 0.25 | 0.27 | 0.32 | 0.23 | 0.28 | -0.18 | 0.29 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | 0.74 | -4.18% | 5.84% | 46.4% |
| 2 | -0.68 | 0.48 | -1.79% | 2.82% | 22.4% |
| 5 | -0.63 | 0.23 | -1.65% | 2.00% | 15.8% |
| 10 | -0.59 | 0.07 | -1.57% | 1.50% | 11.9% |
| 20 | -0.32 | 0.19 | -0.88% | 1.14% | 9.0% |
| 40 | 0.08 | 0.48 | 0.23% | 0.89% | 7.1% |
| 60 | -0.04 | 0.33 | -0.11% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.17 | 0.25 | -0.10 | -0.03 | 0.09 | 0.14 | 0.07 | 0.02 | -0.05 | -0.08 | -0.11 | -0.11 | 0.00 | 0.01 | -0.06 | -0.04 | -0.00 | -0.09 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.30 | 1.12 | -1.09 | 1.12 | -1.09 | 0.89 | 0.54 |
| 2023 | 0.22 | 0.27 | -2.28 | 0.27 | -2.28 | -0.06 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 24% of the gross P&L (15% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.66% against 1.91%).
- Against the market: long side 0.99% a year (Sharpe 0.42), short side 0.92% (Sharpe 0.33; positive = its names lagged the market); long share 52%. Raw: long 1.92%, short -0.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.91% | 0.64 | 0.37 |
| mid | 47% | 0.89% | 0.58 | 0.34 |
| high | 6% | 0.11% | 0.08 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.376% | 19.7% | 501 |
| MRTX@2013-07-15 | MRTX | -0.248% | -13.0% | 501 |
| IMGN@2004-01-02 | IMGN | 0.218% | 11.4% | 210 |
| PRVB@2018-07-24 |  | -0.215% | -11.3% | 80 |
| RXDX@2021-03-12 |  | 0.162% | 8.5% | 173 |
| MAXR@2017-10-10 |  | -0.158% | -8.3% | 336 |
| FREY@2021-07-08 | FREY | -0.155% | -8.1% | 245 |
| FSLY@2019-05-17 | FSLY | 0.149% | 7.8% | 501 |
| KOD@2018-10-04 | KOD | 0.143% | 7.5% | 40 |
| PTIE@2004-01-02 | SAVA | -0.133% | -7.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00240 | 268.1% | 0.6440% | 17.0% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00201 | 259.7% | -0.5232% | -13.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00217 | 165.7% | 0.3588% | 9.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00236 | 124.8% | -0.2950% | -7.8% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00205 | 135.8% | 0.2777% | 7.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00181 | 109.2% | -0.1976% | -5.2% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00243 | -80.4% | 0.1956% | 5.2% | yes |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00251 | -74.6% | 0.1875% | 4.9% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00187 | 97.0% | -0.1811% | -4.8% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00290 | -60.9% | 0.1766% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.10 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **3,354**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
