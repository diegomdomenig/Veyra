# r2_xs110_hf_pressure_in_funding_stress__crowd

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (c) crowding term only: -rk(C) on sessions with S > 1, none elsewhere.

Family XS, catalogue idea XS110; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.29 / 1.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 9% / -1% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.98% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 1.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.20 | 1.08 |
| residual Sharpe after momentum and reversal | 1.29 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 1.11 |
| rank IC x 100 | 0.39 | 0.82 |
| IC t-stat | 0.64 | 1.37 |
| P&L t-stat, gross, unsmoothed | 2.02 | 2.36 |
| Sharpe, gross, best-net half-life | 0.94 | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.68 |
| best-net half-life | 5 | 0 |
| style R² | 0.19 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.20 | **1.29** | -0.04 | -0.02 | 0.04 |
| unsmoothed (h0) | 1.20 | 1.29 | -0.04 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.07 | -0.07 | -0.06 | 0.06 | 0.21 | -0.25 | 0.05 | 0.09 | -0.16 | 0.24 | 0.10 | 0.07 | 0.02 | -0.05 | 0.19 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 1.20 | 0.50% | 0.67% | 5.3% |
| 2 | 0.17 | 0.60 | 0.20% | 0.45% | 3.6% |
| 5 | 0.57 | 0.94 | 0.81% | 0.45% | 3.5% |
| 10 | 0.04 | 0.39 | 0.06% | 0.48% | 3.8% |
| 20 | -0.83 | -0.54 | -1.53% | 0.37% | 3.0% |
| 40 | -0.77 | -0.51 | -1.64% | 0.35% | 2.8% |
| 60 | -1.29 | -1.04 | -2.81% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.15 | 0.07 | 0.06 | 0.15 | -0.20 | -0.20 | 0.41 | 0.09 | -0.21 | -0.72 | -0.61 | 0.02 | -0.38 | -0.79 | -0.53 | -0.35 | 0.06 | -0.46 | -1.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.51 | 1.75 | 0.97 | 1.75 | 0.97 | 1.32 | 0.90 |
| 2023 | -1.62 | -1.08 | -2.58 | -1.08 | -2.58 | 0.23 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.20

- Top 1% of name-days: 65% of the gross P&L (9% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 1.23% against 1.21%).
- Against the market: long side 0.28% a year (Sharpe 0.48), short side 0.93% (Sharpe 1.73; positive = its names lagged the market); long share 23%. Raw: long 4.02%, short -2.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.32% | 0.65 | 0.05 |
| mid | 19% | 0.23% | 0.48 | 0.05 |
| high | 55% | 0.66% | 0.82 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFE@2019-01-31 | NFE | -0.067% | -5.5% | 72 |
| KOD@2018-10-04 | KOD | 0.051% | 4.2% | 21 |
| TMDX@2019-05-02 | TMDX | 0.044% | 3.7% | 72 |
| JWS@2020-07-06 | CANO | 0.042% | 3.5% | 48 |
| TRHC@2016-09-29 | TRHC | -0.041% | -3.4% | 38 |
| RSVA@2021-01-05 | ENVX | -0.039% | -3.2% | 72 |
| MGNX@2013-10-10 | MGNX | 0.039% | 3.2% | 58 |
| VSAT@2004-01-02 | VSAT | -0.039% | -3.2% | 72 |
| TEN@2004-01-02 | TEN | -0.036% | -3.0% | 68 |
| MSTR@2004-01-02 | MSTR | 0.036% | 3.0% | 72 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00102 | -80.4% | 0.0822% | 3.4% | yes |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.00139 | 54.1% | -0.0753% | -3.1% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00125 | -45.7% | -0.0569% | -2.4% |  |
| 2022-05-10 | UPST@2020-12-16 | UPST | 0.00098 | -56.4% | -0.0553% | -2.3% |  |
| 2022-10-17 | JWS@2020-07-06 | CANO | -0.00116 | -42.5% | 0.0492% | 2.1% |  |
| 2022-05-27 | LBIO@2015-02-26 | IOVA | -0.00090 | -53.6% | 0.0481% | 2.0% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00049 | 93.9% | -0.0461% | -1.9% |  |
| 2022-04-28 | TDOC@2015-07-01 | TDOC | 0.00108 | -40.2% | -0.0435% | -1.8% |  |
| 2022-10-03 | VSAT@2004-01-02 | VSAT | -0.00155 | 26.9% | -0.0416% | -1.7% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00059 | 68.4% | -0.0405% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.40 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **5,412**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
