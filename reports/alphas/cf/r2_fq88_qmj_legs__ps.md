# r2_fq88_qmj_legs__ps

PROF + SAFE: the total without the payout leg.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -89% / 10% / 21% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 1.84 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.81% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.58.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.63 | 0.47 |
| residual Sharpe after momentum and reversal | 0.60 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.56 |
| rank IC x 100 | 0.67 | 1.43 |
| IC t-stat | 2.16 | 2.86 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.69 |
| Sharpe, gross, best-net half-life | 0.63 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.37 | 0.36 |
| best-net half-life | 0 | 0 |
| style R² | 0.62 | 0.93 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.63 | **0.60** | 0.09 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.63 | 0.60 | 0.09 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.13 | -0.26 | 0.10 | 0.02 | -0.19 | 0.14 | 0.09 | 0.26 | 0.07 | -0.07 | -0.23 | 0.51 | -0.28 | 0.05 | 0.62 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.63 | 0.93% | 0.40% | 3.2% |
| 2 | 0.32 | 0.56 | 0.82% | 0.35% | 2.7% |
| 5 | 0.30 | 0.53 | 0.77% | 0.33% | 2.6% |
| 10 | 0.30 | 0.53 | 0.77% | 0.32% | 2.5% |
| 20 | 0.31 | 0.54 | 0.80% | 0.31% | 2.5% |
| 40 | 0.33 | 0.55 | 0.83% | 0.31% | 2.5% |
| 60 | 0.33 | 0.55 | 0.84% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.65 | 0.66 | 0.66 | 0.69 | 0.69 | 0.70 | 0.70 | 0.69 | 0.69 | 0.69 | 0.67 | 0.70 | 0.69 | 0.67 | 0.68 | 0.68 | 0.67 | 0.68 | 0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.32 | -0.19 | -0.44 | -0.19 | -0.44 | -0.19 | -0.44 |
| 2023 | 1.03 | 1.56 | 1.30 | 1.56 | 1.30 | 1.56 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.63

- Top 1% of name-days: -89% of the gross P&L (10% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.98% against 1.59%).
- Against the market: long side 0.67% a year (Sharpe 0.36), short side 0.81% (Sharpe 0.49; positive = its names lagged the market); long share 46%. Raw: long 1.60%, short -0.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.22% | 1.09 | 0.34 |
| mid | -26% | -0.42% | -0.35 | 0.34 |
| high | 50% | 0.79% | 0.73 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.180% | 11.3% | 378 |
| ELF@2016-09-22 | ELF | 0.141% | 8.9% | 501 |
| CVNA@2017-04-28 | CVNA | 0.122% | 7.7% | 481 |
| MRVI@2020-11-20 | MRVI | -0.117% | -7.3% | 460 |
| AEHR@2004-01-02 | AEHR | 0.115% | 7.2% | 501 |
| SIGA@2004-01-02 | SIGA | -0.113% | -7.1% | 274 |
| SNTA@2007-02-06 | MDGL | -0.105% | -6.6% | 501 |
| SMCI@2007-03-29 | SMCI | 0.103% | 6.5% | 376 |
| HBI@2006-09-06 | HBI | 0.099% | 6.2% | 398 |
| TMDX@2019-05-02 | TMDX | -0.098% | -6.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00076 | 268.1% | -0.2042% | -6.5% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00068 | 259.7% | -0.1762% | -5.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00108 | 124.8% | -0.1343% | -4.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00075 | 165.7% | -0.1247% | -3.9% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00167 | -67.2% | 0.1124% | 3.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00076 | 135.8% | -0.1025% | -3.2% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00130 | 68.4% | -0.0886% | -2.8% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | -0.00090 | 93.9% | -0.0845% | -2.7% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00173 | 44.6% | 0.0774% | 2.4% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | 0.00168 | -45.6% | -0.0768% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 0.48 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **6,728**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
