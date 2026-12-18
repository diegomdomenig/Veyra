# r2_fc6_sue_streak__frac12_state_vs

__frac12 as a state signal, sized by inverse volatility.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.65 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.87 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 9% / 1% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 2.34 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 18% |
| event IC (scored names only), mean / t-stat | 0.0055 / 2.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.37% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.36 |
| residual Sharpe after momentum and reversal | 0.65 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.65 |
| rank IC x 100 | 0.50 | 0.87 |
| IC t-stat | 2.34 | 3.08 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.58 |
| Sharpe, gross, best-net half-life | 0.69 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.65** | 0.06 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.44 | 0.38 | 0.10 | 0.04 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.10 | -0.18 | -0.03 | -0.06 | -0.20 | 0.20 | 0.02 | 0.45 | 0.09 | -0.06 | -0.08 | 0.41 | -0.02 | 0.09 | 0.49 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.44 | 0.11% | 0.39% | 3.1% |
| 2 | 0.10 | 0.46 | 0.17% | 0.36% | 2.8% |
| 5 | 0.12 | 0.47 | 0.20% | 0.34% | 2.7% |
| 10 | 0.13 | 0.48 | 0.22% | 0.34% | 2.7% |
| 20 | 0.17 | 0.52 | 0.28% | 0.33% | 2.6% |
| 40 | 0.27 | 0.62 | 0.43% | 0.32% | 2.6% |
| 60 | 0.33 | 0.69 | 0.53% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.52 | 0.52 | 0.52 | 0.54 | 0.53 | 0.54 | 0.54 | 0.54 | 0.56 | 0.57 | 0.56 | 0.56 | 0.55 | 0.54 | 0.56 | 0.56 | 0.56 | 0.54 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.36 | 0.56 | 0.21 | 0.39 | 0.02 | 0.56 | 0.21 |
| 2023 | 0.64 | 0.83 | 0.47 | 0.51 | 0.12 | 0.83 | 0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: -62% of the gross P&L (9% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.36% against 1.10%).
- Against the market: long side 0.66% a year (Sharpe 0.29), short side 0.37% (Sharpe 0.19; positive = its names lagged the market); long share 64%. Raw: long 1.58%, short -0.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 1.34% | 1.65 | 0.32 |
| mid | -2% | -0.02% | -0.02 | 0.30 |
| high | -20% | -0.22% | -0.28 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.102% | 9.3% | 255 |
| SI@2019-11-07 | SI | -0.095% | -8.6% | 314 |
| SNTA@2007-02-06 | MDGL | -0.090% | -8.1% | 501 |
| FIC@2004-01-02 | FICO | 0.086% | 7.9% | 501 |
| BRBR@2019-10-17 | BRBR | 0.079% | 7.2% | 418 |
| HAIN@2004-01-02 | HAIN | -0.079% | -7.1% | 501 |
| SMCI@2007-03-29 | SMCI | 0.072% | 6.5% | 376 |
| ELF@2016-09-22 | ELF | 0.069% | 6.3% | 501 |
| HMST@2012-02-10 | HMST | -0.067% | -6.1% | 461 |
| RETA@2016-05-26 |  | -0.063% | -5.7% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00065 | 268.1% | -0.1742% | -8.0% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00136 | 79.2% | 0.1077% | 4.9% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00110 | -74.6% | -0.0819% | -3.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00034 | 198.9% | -0.0673% | -3.1% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00094 | 67.7% | -0.0635% | -2.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00058 | 109.2% | -0.0633% | -2.9% |  |
| 2022-03-11 | POSTw@2012-01-27 | POST | -0.00173 | -33.5% | 0.0580% | 2.7% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | -0.00147 | 39.1% | -0.0576% | -2.6% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00022 | 259.7% | -0.0567% | -2.6% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00079 | 68.4% | -0.0542% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -137% of the gross P&L (9% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.04% against 0.75%).
- Against the market: long side 0.70% a year (Sharpe 0.29), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 102%. Raw: long 1.61%, short -0.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 162% | 1.22% | 1.49 | 0.32 |
| mid | -9% | -0.07% | -0.08 | 0.30 |
| high | -53% | -0.40% | -0.50 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ELF@2016-09-22 | ELF | 0.082% | 10.9% | 501 |
| SI@2019-11-07 | SI | -0.082% | -10.9% | 314 |
| SNTA@2007-02-06 | MDGL | -0.080% | -10.7% | 501 |
| FIC@2004-01-02 | FICO | 0.080% | 10.6% | 501 |
| BRBR@2019-10-17 | BRBR | 0.072% | 9.6% | 418 |
| HAIN@2004-01-02 | HAIN | -0.069% | -9.2% | 501 |
| RETA@2016-05-26 |  | -0.062% | -8.3% | 439 |
| HMST@2012-02-10 | HMST | -0.061% | -8.2% | 461 |
| SMCI@2007-03-29 | SMCI | 0.061% | 8.0% | 376 |
| LLY@2004-01-02 | LLY | -0.059% | -7.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00058 | 268.1% | -0.1558% | -10.4% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00125 | 79.2% | 0.0990% | 6.6% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | 0.00098 | -74.6% | -0.0728% | -4.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00033 | 198.9% | -0.0649% | -4.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | -0.00056 | 109.2% | -0.0617% | -4.1% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00023 | 259.7% | -0.0606% | -4.1% |  |
| 2022-03-11 | POSTw@2012-01-27 | POST | -0.00179 | -33.5% | 0.0599% | 4.0% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | -0.00133 | 39.1% | -0.0521% | -3.5% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | -0.00076 | 67.7% | -0.0512% | -3.4% |  |
| 2022-02-25 | KAR@2009-12-11 | KAR | -0.00133 | 38.3% | -0.0509% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.94 | 0.32 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **2,150**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
