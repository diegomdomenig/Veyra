# r2_an57_bk_skill_rc__vol

As main with the skill on volatility-scaled drift: a * CAR(k'+1, k'+21) / (sigma[k'] * sqrt(21)), sigma: std of ar over the 63 sessions before k'.

Family AN, catalogue idea AN57; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.70** |
| Sharpe, gross, unsmoothed | -0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.75 / -0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.67 / -0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 13% / -3% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.76 |
| IC t-stat (Newey-West, 10 lags) | -1.04 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.30 |
| Sharpe, net, traded one session later | -1.23 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -3.77% |
| daily turnover | 9.9% |
| cost-model cost a year | 3.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / -3.33% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.42.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.70 | -0.70 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | -0.70 | -0.74 |
| residual Sharpe after momentum and reversal | -0.75 | -0.90 |
| Sharpe, gross, returns clipped at ±30% | -0.67 | -0.64 |
| rank IC x 100 | -0.12 | -0.11 |
| IC t-stat | -1.04 | -0.87 |
| P&L t-stat, gross, unsmoothed | -1.03 | -1.19 |
| Sharpe, gross, best-net half-life | -0.71 | -0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 | -1.01 |
| best-net half-life | 2 | 60 |
| style R² | 0.21 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.70 | **-0.75** | 0.11 | 0.01 | 0.03 |
| unsmoothed (h0) | -0.70 | -0.75 | 0.11 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.14 | 0.25 | 0.14 | -0.01 | -0.13 | 0.18 | 0.02 | 0.06 | -0.09 | -0.09 | -0.09 | -0.20 | -0.05 | 0.13 | 0.21 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | -0.70 | -4.32% | 1.75% | 13.9% |
| 2 | -1.17 | -0.71 | -3.77% | 1.25% | 9.9% |
| 5 | -1.27 | -0.86 | -3.88% | 1.01% | 8.0% |
| 10 | -1.32 | -0.95 | -3.76% | 0.81% | 6.4% |
| 20 | -1.37 | -1.02 | -3.44% | 0.63% | 5.0% |
| 40 | -1.37 | -1.03 | -2.98% | 0.50% | 4.0% |
| 60 | -1.34 | -1.01 | -2.77% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.16 | -0.11 | -0.09 | -0.12 | -0.07 | -0.09 | -0.12 | -0.10 | -0.09 | -0.09 | -0.03 | -0.05 | -0.06 | -0.00 | 0.02 | 0.02 | 0.02 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.01 | -0.05 | -0.62 | -0.05 | -0.62 | -0.04 | -0.48 |
| 2023 | -0.24 | -1.46 | -2.11 | -1.46 | -2.11 | -1.50 | -2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.70

- Top 1% of name-days: 91% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -0.67 (return a year -2.21% against -2.32%).
- Against the market: long side 1.44% a year (Sharpe 0.57), short side -3.77% (Sharpe -1.32; positive = its names lagged the market); long share -61%. Raw: long 2.35%, short -4.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -56% | 1.30% | 0.84 | 0.17 |
| mid | 122% | -2.84% | -1.44 | 0.30 |
| high | 34% | -0.78% | -0.34 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.586% | -25.2% | 215 |
| LPSN@2004-01-02 | LPSN | -0.536% | 23.1% | 106 |
| CVNA@2017-04-28 | CVNA | 0.461% | -19.8% | 310 |
| TSLA@2010-06-29 | TSLA | -0.439% | 18.9% | 315 |
| NGM@2019-04-04 | NGM | -0.325% | 14.0% | 43 |
| BBBY@2004-01-02 | BBBY | 0.287% | -12.4% | 82 |
| NOVA@2019-07-25 | NOVA | 0.285% | -12.3% | 188 |
| COIN@2021-04-14 | COIN | -0.262% | 11.3% | 174 |
| NVDA@2004-01-02 | NVDA | 0.254% | -10.9% | 245 |
| SHOP@2015-05-21 | SHOP | -0.245% | 10.5% | 243 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.01023 | -57.7% | -0.5905% | 12.8% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00775 | -61.5% | 0.4764% | -10.3% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | -0.00639 | 58.8% | -0.3760% | 8.1% |  |
| 2023-03-20 | FRC@2010-12-09 | FRC | -0.00738 | -47.1% | 0.3479% | -7.5% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.00798 | -43.3% | 0.3455% | -7.5% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00652 | 52.2% | -0.3405% | 7.4% |  |
| 2022-11-21 | SHC@2020-11-20 | SHC | -0.00983 | 32.9% | -0.3232% | 7.0% |  |
| 2023-05-22 | ICPT@2012-10-11 | ICPT | -0.01022 | -29.7% | 0.3037% | -6.6% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00686 | -42.2% | 0.2894% | -6.3% |  |
| 2023-06-02 | MDB@2017-10-19 | MDB | -0.01027 | 28.0% | -0.2876% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.18 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **7,372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
