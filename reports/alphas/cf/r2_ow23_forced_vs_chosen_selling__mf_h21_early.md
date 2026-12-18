# r2_ow23_forced_vs_chosen_selling__mf_h21_early

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions, reports known within 35 days.

Family OW, catalogue idea OW23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.37 / 1.32 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.54 / 1.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 174% / 25% / 2% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | 0.96% |
| daily turnover | 9.6% |
| cost-model cost a year | 3.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.95% / -0.59% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.44.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.27 |
| best-gross half-life | 2 | 20 |
| Sharpe, gross, unsmoothed | 1.27 | 0.55 |
| residual Sharpe after momentum and reversal | 1.37 | 1.45 |
| Sharpe, gross, returns clipped at ±30% | 1.54 | 1.26 |
| rank IC x 100 | 0.00 | -0.28 |
| IC t-stat | 0.01 | -0.76 |
| P&L t-stat, gross, unsmoothed | 1.98 | 0.90 |
| Sharpe, gross, best-net half-life | 1.32 | 1.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.54 | 0.96 |
| best-net half-life | 5 | 20 |
| style R² | 0.05 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.32 | **1.37** | -0.04 | -0.02 | 0.02 |
| unsmoothed (h0) | 1.27 | 1.32 | -0.05 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.05 | -0.03 | 0.01 | -0.03 | -0.11 | 0.07 | -0.04 | -0.07 | -0.01 | -0.01 | 0.07 | -0.04 | -0.03 | 0.05 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 1.27 | 0.14% | 1.89% | 15.0% |
| 2 | 0.46 | 1.32 | 0.81% | 1.37% | 10.9% |
| 5 | 0.54 | 1.32 | 0.96% | 1.21% | 9.6% |
| 10 | 0.14 | 0.86 | 0.26% | 1.16% | 9.2% |
| 20 | 0.49 | 0.94 | 0.84% | 0.54% | 4.3% |
| 40 | 0.36 | 0.78 | 0.60% | 0.44% | 3.5% |
| 60 | 0.43 | 0.82 | 0.71% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.25 | -0.23 | -0.65 | -0.58 | -0.51 | -0.44 | -0.27 | -0.51 | -0.18 | 0.47 | 0.34 | 0.42 | 0.12 | 0.83 | 0.02 | 0.26 | 0.22 | 0.24 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.71 | 0.19 | -0.63 | 0.80 | -0.33 | -0.22 | -0.98 |
| 2023 | -0.72 | 2.75 | 1.81 | 1.80 | 0.52 | 3.20 | 2.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.32

- Top 1% of name-days: 174% of the gross P&L (25% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.54 (return a year 2.57% against 2.35%).
- Against the market: long side 3.34% a year (Sharpe 1.97), short side -1.02% (Sharpe -0.51; positive = its names lagged the market); long share 144%. Raw: long 2.16%, short 0.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.27% | 1.07 | 0.17 |
| mid | 5% | 0.11% | 0.08 | 0.21 |
| high | 41% | 0.97% | 0.68 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.347% | 14.8% | 204 |
| RXDX@2021-03-12 | RXDX | -0.338% | -14.4% | 125 |
| CDNA@2014-07-17 | CDNA | 0.170% | 7.2% | 330 |
| TMDX@2019-05-02 | TMDX | -0.155% | -6.6% | 330 |
| GSAH@2018-07-30 | VRT | 0.149% | 6.3% | 330 |
| BEAM@2020-02-06 | BEAM | -0.134% | -5.7% | 330 |
| KRTX@2019-06-28 | KRTX | -0.133% | -5.7% | 319 |
| SMTC@2004-01-02 | SMTC | 0.129% | 5.5% | 330 |
| HRMY@2020-08-19 | HRMY | 0.129% | 5.5% | 279 |
| BYND@2019-05-02 | BYND | -0.127% | -5.4% | 330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00453 | 165.7% | -0.7497% | -16.1% |  |
| 2023-10-13 | HRMY@2020-08-19 | HRMY | -0.00996 | -30.2% | 0.3013% | 6.5% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00343 | 71.8% | -0.2463% | -5.3% |  |
| 2022-07-15 | PINS@2019-04-18 | PINS | -0.01519 | 16.2% | -0.2457% | -5.3% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00472 | 51.2% | -0.2417% | -5.2% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | -0.00536 | 39.1% | -0.2096% | -4.5% |  |
| 2022-07-15 | BYND@2019-05-02 | BYND | -0.01521 | 13.7% | -0.2080% | -4.5% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00353 | -57.7% | 0.2036% | 4.4% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00211 | 93.9% | 0.1978% | 4.2% |  |
| 2023-01-20 | SIVB@2004-01-02 | SIVB | -0.01170 | 16.6% | -0.1938% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.27

- Top 1% of name-days: 185% of the gross P&L (26% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.27 (return a year 2.12% against 2.18%).
- Against the market: long side 1.66% a year (Sharpe 0.99), short side 0.47% (Sharpe 0.24; positive = its names lagged the market); long share 78%. Raw: long 3.21%, short -1.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.71% | 1.46 | 0.15 |
| mid | -2% | -0.05% | -0.04 | 0.19 |
| high | 24% | 0.52% | 0.38 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HRMY@2020-08-19 | HRMY | 0.238% | 10.9% | 251 |
| SI@2019-11-07 | SI | 0.232% | 10.6% | 184 |
| KRTX@2019-06-28 | KRTX | -0.206% | -9.5% | 287 |
| NOVA@2019-07-25 | NOVA | 0.169% | 7.8% | 298 |
| CDNA@2014-07-17 | CDNA | 0.167% | 7.7% | 298 |
| TMDX@2019-05-02 | TMDX | -0.163% | -7.5% | 298 |
| BRKS@2004-01-02 | AZTA | -0.147% | -6.8% | 298 |
| APLS@2017-11-09 | APLS | -0.146% | -6.7% | 298 |
| GSAH@2018-07-30 | VRT | 0.145% | 6.6% | 298 |
| WNC@2004-01-02 | WNC | 0.144% | 6.6% | 298 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-10-13 | HRMY@2020-08-19 | HRMY | -0.01735 | -30.2% | 0.5247% | 12.1% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00389 | 71.8% | -0.2795% | -6.5% |  |
| 2023-11-07 | TMDX@2019-05-02 | TMDX | -0.00499 | 51.2% | -0.2554% | -5.9% |  |
| 2023-10-16 | HRMY@2020-08-19 | HRMY | -0.01736 | 13.2% | -0.2294% | -5.3% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00391 | -57.7% | 0.2255% | 5.2% |  |
| 2022-07-15 | PINS@2019-04-18 | PINS | -0.01350 | 16.2% | -0.2184% | -5.0% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | -0.00541 | 39.1% | -0.2115% | -4.9% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00216 | 93.9% | 0.2030% | 4.7% |  |
| 2023-01-20 | SIVB@2004-01-02 | SIVB | -0.01140 | 16.6% | -0.1887% | -4.4% |  |
| 2023-11-10 | TMCI@2021-04-23 | TMCI | -0.00495 | -37.9% | 0.1877% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.00 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **3,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
