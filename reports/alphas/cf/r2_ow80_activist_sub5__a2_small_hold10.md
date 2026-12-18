# r2_ow80_activist_sub5__a2_small_hold10

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, less liquid half, first 10 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 46% / 171% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0131 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | 1.30% |
| daily turnover | 8.6% |
| cost-model cost a year | 11.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.33% / -0.88% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.89 |
| residual Sharpe after momentum and reversal | 0.74 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.91 |
| rank IC x 100 | 0.30 | -0.10 |
| IC t-stat | 0.32 | -0.13 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.45 |
| Sharpe, gross, best-net half-life | 0.77 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.63 |
| best-net half-life | 0 | 0 |
| style R² | 0.11 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.74** | 0.11 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.77 | 0.74 | 0.11 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.13 | -0.07 | -0.03 | 0.12 | -0.11 | 0.14 | 0.00 | -0.02 | 0.21 | -0.09 | -0.09 | -0.02 | -0.07 | 0.08 | 0.11 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.77 | 1.30% | 1.09% | 8.6% |
| 2 | 0.24 | 0.53 | 0.78% | 0.89% | 7.0% |
| 5 | 0.30 | 0.59 | 1.02% | 0.87% | 6.9% |
| 10 | 0.14 | 0.42 | 0.50% | 0.88% | 7.0% |
| 20 | 0.32 | 0.60 | 1.36% | 1.00% | 8.0% |
| 40 | 0.02 | 0.27 | 0.05% | 0.36% | 2.8% |
| 60 | -0.20 | 0.05 | -0.49% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | -1.03 | -0.96 | -0.83 | -0.51 | 0.47 | 1.06 | 0.59 | 1.34 | 1.47 | 1.81 | 1.46 | 0.88 | 0.92 | 1.07 | 0.86 | -0.44 | -0.28 | 0.15 | -0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.63 | 0.91 | 0.65 | 0.91 | 0.65 | 0.91 | 0.65 |
| 2023 | -0.01 | 0.65 | -0.07 | 0.65 | -0.07 | 0.65 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 5% of the gross P&L (46% of the absolute contributions); top 10 names: 171%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.53% against 2.45%).
- Against the market: long side 3.33% a year (Sharpe 0.84), short side -0.88% (Sharpe -0.36; positive = its names lagged the market); long share 136%. Raw: long 3.07%, short -0.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.47% | 0.58 | 0.10 |
| mid | 64% | 1.56% | 0.67 | 0.09 |
| high | -23% | -0.58% | -0.49 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RADI@2020-10-05 | RADI | 2.158% | 88.0% | 81 |
| OAS@2020-11-20 | CHRD | 1.250% | 51.0% | 119 |
| FRG@2019-11-15 |  | 0.979% | 39.9% | 76 |
| EXTR@2004-01-02 | EXTR | 0.592% | 24.2% | 119 |
| POL@2004-01-02 | AVNT | -0.445% | -18.1% | 119 |
| RCII@2004-01-02 | UPBD | -0.408% | -16.6% | 119 |
| TNC@2004-01-02 | TNC | -0.368% | -15.0% | 119 |
| WMIH@2015-09-28 | COOP | 0.358% | 14.6% | 119 |
| AIR@2004-01-02 | AIR | 0.350% | 14.3% | 119 |
| TSAI@2004-01-02 | ACIW | -0.277% | -11.3% | 119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-04 | OAS@2020-11-20 | OAS | 0.31020 | 8.2% | 2.5361% | 52.0% |  |
| 2022-11-09 | RADI@2020-10-05 | RADI | 0.18851 | 12.3% | 2.3262% | 47.7% |  |
| 2022-03-07 | OAS@2020-11-20 | OAS | 0.30339 | 5.5% | 1.6714% | 34.3% |  |
| 2022-11-10 | RADI@2020-10-05 | RADI | 0.18885 | 7.9% | 1.4873% | 30.5% |  |
| 2022-08-15 | FRG@2019-11-15 | FRG | 0.30931 | 4.1% | 1.2610% | 25.9% |  |
| 2022-11-10 | EXTR@2004-01-02 | EXTR | 0.20201 | 5.0% | 1.0193% | 20.9% |  |
| 2022-03-08 | OAS@2020-11-20 | OAS | 0.30423 | -3.3% | -1.0118% | -20.8% |  |
| 2022-02-15 | CYBX@2004-01-02 | LIVN | 0.38082 | 2.2% | 0.8457% | 17.3% |  |
| 2022-11-09 | EXTR@2004-01-02 | EXTR | 0.20166 | -3.9% | -0.7782% | -16.0% |  |
| 2022-11-04 | EXTR@2004-01-02 | EXTR | 0.20072 | 2.9% | 0.5897% | 12.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.11 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **5,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
