# r2_ow67_13d_first_fast__small

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half at K-1 (63-session $ volume).

Family OW, catalogue idea OW67; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.11** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.12 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.14 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 54% / 64% |
| rank IC (1 session ahead), mean | 0.0082 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.91 |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | -1.54 |
| annual return, net of 5 bps | 9.54% |
| daily turnover | 15.6% |
| cost-model cost a year | 29.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 12.49% / -0.84% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.10 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.70 | 0.76 |
| residual Sharpe after momentum and reversal | 1.12 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 1.12 |
| rank IC x 100 | 0.82 | 0.31 |
| IC t-stat | 0.74 | 0.40 |
| P&L t-stat, gross, unsmoothed | 0.89 | 1.03 |
| Sharpe, gross, best-net half-life | 1.11 | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.91 | 0.96 |
| best-net half-life | 2 | 2 |
| style R² | 0.05 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.11 | **1.12** | -0.07 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.70 | 0.71 | -0.01 | -0.14 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.04 | 0.01 | -0.04 | -0.08 | -0.01 | 0.03 | 0.05 | -0.01 | -0.11 | 0.01 | 0.02 | -0.06 | -0.04 | 0.05 | 1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.70 | 3.31% | 2.48% | 19.7% |
| 2 | 0.91 | 1.11 | 9.54% | 1.96% | 15.6% |
| 5 | 0.74 | 0.92 | 6.97% | 1.47% | 11.7% |
| 10 | -0.19 | -0.04 | -1.72% | 1.12% | 8.9% |
| 20 | -0.96 | -0.80 | -5.24% | 0.66% | 5.3% |
| 40 | -1.16 | -0.98 | -5.24% | 0.57% | 4.5% |
| 60 | -1.21 | -1.03 | -5.20% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.82 | 1.20 | 1.74 | 2.74 | 1.10 | 0.63 | -0.12 | -0.05 | -0.41 | 0.38 | 1.02 | 0.94 | 1.53 | 1.30 | 1.71 | 1.68 | 0.44 | 0.23 | 0.26 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.41 | 1.25 | 1.03 | 0.97 | 0.67 | 1.25 | 1.03 |
| 2023 | 1.46 | 0.95 | 0.77 | 0.28 | -0.05 | 0.95 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.11

- Top 1% of name-days: 64% of the gross P&L (54% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 11.88% against 11.66%).
- Against the market: long side 12.49% a year (Sharpe 1.13), short side -0.84% (Sharpe -0.21; positive = its names lagged the market); long share 107%. Raw: long 8.48%, short 3.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 148% | 17.22% | 1.85 | 0.29 |
| mid | -55% | -6.41% | -0.90 | 0.19 |
| high | 7% | 0.85% | 0.32 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NYLD@2013-07-17 | CWEN | -3.626% | -31.1% | 310 |
| CVAC@2020-08-14 | CVAC | 3.611% | 31.0% | 310 |
| ZYME@2017-04-28 | ZYME | 2.826% | 24.2% | 310 |
| HZO@2004-01-02 | HZO | 2.411% | 20.7% | 310 |
| NAKD@2015-12-18 | CENN | -2.127% | -18.2% | 20 |
| CERE@2020-10-28 | CERE | 2.002% | 17.2% | 162 |
| LXU@2004-01-02 | LXU | 1.846% | 15.8% | 229 |
| RVNC@2014-02-06 | RVNC | -1.844% | -15.8% | 310 |
| RCM@2017-03-15 | RCM | 1.181% | 10.1% | 310 |
| PRAA@2004-01-02 | PRAA | 1.175% | 10.1% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-02 | ZUO@2018-04-12 | ZUO | 0.32702 | 17.4% | 5.7029% | 24.6% |  |
| 2022-04-29 | ZYME@2017-04-28 | ZYME | 0.22781 | 23.2% | 5.2818% | 22.8% |  |
| 2022-06-24 | XM@2021-01-28 | XM | 0.42385 | 10.0% | 4.2353% | 18.3% |  |
| 2022-05-17 | CVAC@2020-08-14 | CVAC | 0.29228 | 12.0% | 3.4998% | 15.1% |  |
| 2023-05-01 | CERE@2020-10-28 | CERE | 0.37963 | 7.8% | 2.9544% | 12.7% |  |
| 2022-06-23 | XM@2021-01-28 | XM | 0.42699 | 6.8% | 2.9129% | 12.6% |  |
| 2023-06-06 | HZO@2004-01-02 | HZO | 0.30575 | 8.7% | 2.6631% | 11.5% |  |
| 2022-06-27 | XM@2021-01-28 | XM | 0.41711 | -6.4% | -2.6497% | -11.4% |  |
| 2022-05-02 | ZYME@2017-04-28 | ZYME | 0.20310 | 12.4% | 2.5263% | 10.9% |  |
| 2022-07-15 | RCM@2017-03-15 | RCM | 0.38302 | 6.5% | 2.4885% | 10.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 55% of the gross P&L (55% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 5.88% against 5.89%).
- Against the market: long side 7.69% a year (Sharpe 0.86), short side -1.80% (Sharpe -0.50; positive = its names lagged the market); long share 131%. Raw: long 6.13%, short -0.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 194% | 11.45% | 1.69 | 0.19 |
| mid | -81% | -4.79% | -0.72 | 0.13 |
| high | -13% | -0.77% | -0.35 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| XM@2021-01-28 | XM | 3.407% | 57.8% | 147 |
| ZYME@2017-04-28 | ZYME | 2.672% | 45.3% | 209 |
| RVNC@2014-02-06 | RVNC | -2.303% | -39.1% | 209 |
| HZO@2004-01-02 | HZO | 2.214% | 37.6% | 209 |
| NYLD@2013-07-17 | CWEN | -2.159% | -36.6% | 209 |
| RLGY@2012-10-11 | HOUS | 2.157% | 36.6% | 196 |
| LXU@2004-01-02 | LXU | 1.828% | 31.0% | 148 |
| VSAT@2004-01-02 | VSAT | -1.773% | -30.1% | 209 |
| UPLD@2014-11-06 | UPLD | -1.699% | -28.8% | 133 |
| ZUO@2018-04-12 | ZUO | -1.673% | -28.4% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-24 | XM@2021-01-28 | XM | 0.42393 | 10.0% | 4.2361% | 36.2% |  |
| 2022-04-29 | ZYME@2017-04-28 | ZYME | 0.16613 | 23.2% | 3.8517% | 32.9% |  |
| 2023-05-01 | CERE@2020-10-28 | CERE | 0.37971 | 7.8% | 2.9550% | 25.2% |  |
| 2022-06-23 | XM@2021-01-28 | XM | 0.42725 | 6.8% | 2.9146% | 24.9% |  |
| 2022-11-30 | RLGY@2012-10-11 | HOUS | 0.34277 | 8.2% | 2.7991% | 23.9% |  |
| 2023-06-06 | HZO@2004-01-02 | HZO | 0.30581 | 8.7% | 2.6636% | 22.7% |  |
| 2022-06-27 | XM@2021-01-28 | XM | 0.41720 | -6.4% | -2.6502% | -22.6% |  |
| 2023-06-14 | VSAT@2004-01-02 | VSAT | 0.37168 | -6.7% | -2.4762% | -21.1% |  |
| 2022-01-14 | NAKD@2015-12-18 | CENN | 0.10696 | 21.8% | 2.3360% | 19.9% |  |
| 2023-06-02 | HZO@2004-01-02 | HZO | 0.30075 | 7.2% | 2.1735% | 18.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.15 | 0.88 |

## Trials

Trials in this window, every evaluation counted: **3,956**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
