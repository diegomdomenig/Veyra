# r2_pr20_semibeta_spread__mc_corr_blend

Rank of ρN ⟂ ρ plus rank of −ρM⁻ ⟂ ρ (exact centring, monthly).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 10% / 37% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.80 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.12 |
| residual Sharpe after momentum and reversal | 0.53 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.01 |
| rank IC x 100 | 0.32 | 0.16 |
| IC t-stat | 1.53 | 0.68 |
| P&L t-stat, gross, unsmoothed | 0.80 | 0.17 |
| Sharpe, gross, best-net half-life | 0.60 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | -0.20 |
| best-net half-life | 0 | 2 |
| style R² | 0.33 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.53** | 0.16 | 0.10 | 0.21 |
| unsmoothed (h0) | 0.60 | 0.53 | 0.16 | 0.10 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.03 | 0.09 | -0.14 | -0.02 | 0.43 | -0.12 | 0.29 | 0.04 | -0.03 | 0.01 | 0.19 | 0.10 | 0.11 | 0.33 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.60 | 0.34% | 0.54% | 4.3% |
| 2 | 0.15 | 0.54 | 0.28% | 0.48% | 3.8% |
| 5 | 0.07 | 0.44 | 0.12% | 0.43% | 3.4% |
| 10 | -0.02 | 0.33 | -0.04% | 0.40% | 3.1% |
| 20 | -0.18 | 0.14 | -0.34% | 0.36% | 2.9% |
| 40 | -0.35 | -0.04 | -0.66% | 0.34% | 2.7% |
| 60 | -0.38 | -0.09 | -0.75% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.35 | 0.33 | 0.36 | 0.38 | 0.38 | 0.29 | 0.27 | 0.33 | 0.34 | 0.30 | 0.31 | 0.34 | 0.34 | 0.32 | 0.34 | 0.39 | 0.42 | 0.40 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.23 | 0.56 | 0.13 | 0.56 | 0.13 | 0.56 | 0.13 |
| 2023 | 0.41 | 0.66 | 0.24 | 0.66 | 0.24 | 0.66 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -66% of the gross P&L (10% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.88% against 1.13%).
- Against the market: long side 0.52% a year (Sharpe 0.52), short side 0.64% (Sharpe 0.61; positive = its names lagged the market); long share 45%. Raw: long 1.41%, short -0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.15% | 0.15 | 0.34 |
| mid | 144% | 1.62% | 1.65 | 0.34 |
| high | -57% | -0.65% | -0.57 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.108% | 9.6% | 439 |
| FRC@2010-12-09 |  | 0.104% | 9.2% | 333 |
| APPY@2007-08-28 | RIOT | -0.104% | -9.2% | 421 |
| PSAC@2020-09-02 | FFIE | 0.103% | 9.1% | 20 |
| SNTA@2007-02-06 | MDGL | 0.099% | 8.7% | 501 |
| MOTV@2021-02-01 | FRGE | 0.097% | 8.6% | 64 |
| RXDX@2021-03-12 |  | 0.088% | 7.8% | 187 |
| BLI@2004-01-02 | BIG | 0.083% | 7.3% | 461 |
| CUTR@2004-03-31 | CUTR | -0.082% | -7.2% | 461 |
| MARA@2014-07-28 | MARA | -0.080% | -7.1% | 481 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00062 | 268.1% | 0.1667% | 7.4% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00090 | 165.7% | 0.1484% | 6.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00074 | 198.9% | 0.1471% | 6.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00047 | 259.7% | -0.1209% | -5.4% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00112 | 97.0% | -0.1083% | -4.8% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00116 | 82.0% | -0.0955% | -4.3% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00065 | 135.8% | 0.0887% | 4.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00104 | -83.1% | 0.0865% | 3.9% | yes |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00107 | 79.2% | 0.0846% | 3.8% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00108 | -74.6% | -0.0804% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.62 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **610**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
