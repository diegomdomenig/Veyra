# r2_fq89_believable_earnings_composite__xst_vs

__xst sized by inverse volatility.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.75 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -42% / 9% / 29% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.78 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / -0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.47.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.45 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.66 | 0.45 |
| residual Sharpe after momentum and reversal | 0.65 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.53 |
| rank IC x 100 | 0.54 | 1.28 |
| IC t-stat | 2.29 | 3.12 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.70 |
| Sharpe, gross, best-net half-life | 0.65 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.30 |
| best-net half-life | 10 | 5 |
| style R² | 0.48 | 0.89 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.65** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.66 | 0.65 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.18 | 0.13 | 0.02 | -0.14 | -0.02 | 0.10 | 0.30 | 0.01 | -0.16 | -0.45 | 0.23 | -0.32 | 0.03 | 0.48 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.66 | 0.56% | 0.42% | 3.4% |
| 2 | 0.29 | 0.62 | 0.54% | 0.37% | 2.9% |
| 5 | 0.32 | 0.64 | 0.60% | 0.35% | 2.8% |
| 10 | 0.33 | 0.65 | 0.61% | 0.34% | 2.7% |
| 20 | 0.31 | 0.63 | 0.57% | 0.33% | 2.7% |
| 40 | 0.26 | 0.57 | 0.48% | 0.33% | 2.6% |
| 60 | 0.24 | 0.55 | 0.43% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.53 | 0.53 | 0.53 | 0.57 | 0.56 | 0.57 | 0.58 | 0.58 | 0.60 | 0.60 | 0.57 | 0.59 | 0.59 | 0.58 | 0.58 | 0.58 | 0.57 | 0.57 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.34 | -0.06 | -0.39 | -0.06 | -0.39 | -0.10 | -0.40 |
| 2023 | 0.74 | 1.58 | 1.18 | 1.58 | 1.18 | 1.58 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -42% of the gross P&L (9% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.40% against 1.23%).
- Against the market: long side 1.50% a year (Sharpe 0.71), short side -0.33% (Sharpe -0.18; positive = its names lagged the market); long share 128%. Raw: long 2.41%, short -1.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.05 | 0.30 |
| mid | 45% | 0.55% | 0.61 | 0.33 |
| high | 52% | 0.64% | 0.63 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.101% | 8.2% | 378 |
| BRBR@2019-10-17 | BRBR | 0.099% | 8.0% | 418 |
| LPG@2014-05-08 | LPG | 0.095% | 7.8% | 501 |
| GE@2004-01-02 | GE | -0.077% | -6.2% | 501 |
| ROG@2004-01-02 | ROG | 0.076% | 6.2% | 501 |
| MRVI@2020-11-20 | MRVI | -0.073% | -5.9% | 501 |
| VFC@2004-01-02 | VFC | 0.072% | 5.9% | 501 |
| BCC@2013-02-06 | BCC | 0.070% | 5.7% | 501 |
| EGRX@2014-02-12 | EGRX | -0.068% | -5.6% | 501 |
| BIO@2004-01-02 | BIO | 0.067% | 5.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00071 | 124.8% | -0.0891% | -3.6% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00197 | -44.3% | 0.0875% | 3.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00091 | 87.5% | 0.0796% | 3.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00030 | 259.7% | -0.0789% | -3.2% |  |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00150 | 49.9% | 0.0749% | 3.1% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00045 | 135.8% | -0.0617% | -2.5% |  |
| 2022-02-25 | CARG@2017-10-12 | CARG | 0.00129 | 44.0% | 0.0566% | 2.3% |  |
| 2022-12-13 | VNDA@2006-04-12 | VNDA | 0.00177 | -31.1% | -0.0552% | -2.3% |  |
| 2022-02-24 | SJI@2004-01-02 | SJI | -0.00138 | 39.9% | -0.0552% | -2.3% |  |
| 2022-11-03 | CEY@2004-01-02 | FIS | -0.00196 | -28.0% | 0.0550% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.73 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **6,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
