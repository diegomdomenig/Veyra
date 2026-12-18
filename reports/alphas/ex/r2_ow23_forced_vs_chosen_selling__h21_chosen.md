# r2_ow23_forced_vs_chosen_selling__h21_chosen

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); ACT, live 21 sessions, chosen leg alone.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -139% / 24% / 49% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 41% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.24 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.12% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.48 |
| residual Sharpe after momentum and reversal | 0.54 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.42 |
| rank IC x 100 | 0.09 | -0.06 |
| IC t-stat | 0.70 | -0.60 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.51 |
| Sharpe, gross, best-net half-life | -0.01 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.54** | 0.06 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.55 | 0.54 | 0.06 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.08 | 0.02 | -0.09 | 0.08 | -0.31 | 0.19 | 0.15 | 0.05 | 0.04 | 0.00 | -0.07 | -0.08 | -0.06 | -0.03 | 0.17 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | 0.55 | -2.43% | 3.26% | 25.9% |
| 2 | -0.81 | 0.29 | -1.46% | 1.73% | 13.8% |
| 5 | -0.63 | 0.20 | -1.03% | 1.11% | 8.8% |
| 10 | -0.61 | 0.09 | -0.91% | 0.80% | 6.4% |
| 20 | -0.59 | -0.00 | -0.85% | 0.60% | 4.8% |
| 40 | -0.51 | -0.01 | -0.73% | 0.47% | 3.7% |
| 60 | -0.47 | -0.01 | -0.69% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.11 | 0.09 | 0.16 | 0.25 | 0.35 | 0.40 | 0.38 | 0.43 | 0.36 | 0.29 | 0.21 | 0.23 | 0.26 | 0.28 | 0.20 | 0.17 | 0.12 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | 0.46 | -1.59 | 0.46 | -1.59 | -0.79 | -1.33 |
| 2013 | 0.12 | 1.18 | -0.65 | 1.18 | -0.65 | -0.57 | -1.17 |
| 2014 | -0.31 | 0.24 | -2.21 | 0.24 | -2.21 | 1.49 | 0.94 |
| 2015 | 0.44 | 0.49 | -1.25 | 0.49 | -1.25 | 1.49 | 1.06 |
| 2016 | 0.41 | -0.46 | -2.34 | -0.46 | -2.34 | -0.64 | -1.15 |
| 2017 | -0.09 | 0.55 | -1.59 | 0.55 | -1.59 | -0.73 | -1.23 |
| 2018 | -0.16 | 1.05 | -0.92 | 1.05 | -0.92 | -0.14 | -0.67 |
| 2019 | -0.05 | -0.43 | -2.38 | -0.43 | -2.38 | 0.33 | -0.18 |
| 2020 | 0.55 | 1.18 | 0.06 | 1.18 | 0.06 | -0.22 | -0.55 |
| 2021 | 0.06 | 0.87 | -0.88 | 0.87 | -0.88 | -0.33 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -139% of the gross P&L (24% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.96% against 1.08%).
- Against the market: long side 0.22% a year (Sharpe 0.20), short side 0.83% (Sharpe 0.39; positive = its names lagged the market); long share 21%. Raw: long 8.07%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.81% | 0.57 | 0.30 |
| mid | 55% | 0.59% | 0.48 | 0.33 |
| high | -30% | -0.32% | -0.21 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FD@2004-01-02 | M | 0.082% | 7.6% | 2483 |
| ISIS@2004-01-02 | IONS | -0.082% | -7.6% | 2504 |
| SONC@2004-01-02 |  | 0.078% | 7.2% | 1748 |
| VIA.B@2004-01-02 | VIAC | 0.073% | 6.8% | 2504 |
| CNK@2007-04-24 | CNK | 0.071% | 6.6% | 2504 |
| ANGI@2011-11-17 | ANGI | 0.066% | 6.1% | 2021 |
| HP@2004-01-02 | HP | 0.061% | 5.6% | 2504 |
| MXWL@2004-01-02 | MXWL | 0.059% | 5.5% | 891 |
| QSII@2004-01-02 | NXGN | 0.059% | 5.5% | 2504 |
| SGMO@2004-01-02 | SGMO | 0.058% | 5.4% | 1888 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-28 | SONC@2004-01-02 | SONC | -0.11626 | -7.3% | 0.8474% | 7.9% |  |
| 2012-01-05 | ISIS@2004-01-02 | ISIS | -0.17535 | 3.5% | -0.6097% | -5.6% |  |
| 2020-04-01 | CNK@2007-04-24 | CNK | -0.02678 | -21.2% | 0.5676% | 5.3% |  |
| 2020-03-30 | CNK@2007-04-24 | CNK | -0.02646 | -17.9% | 0.4733% | 4.4% |  |
| 2017-06-27 | CBI@2004-01-02 | CBI | -0.01208 | 39.0% | -0.4715% | -4.4% |  |
| 2021-03-26 | VIA.B@2004-01-02 | VIAC | -0.01693 | -27.3% | 0.4623% | 4.3% |  |
| 2012-12-20 | NYX@2006-03-08 | NYX | -0.01310 | 34.1% | -0.4466% | -4.1% |  |
| 2018-03-27 | SGMO@2004-01-02 | SGMO | -0.02574 | -15.7% | 0.4052% | 3.8% |  |
| 2020-03-27 | HDI@2004-01-02 | HOG | -0.02839 | -14.2% | 0.4036% | 3.7% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.00798 | -49.1% | 0.3923% | 3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.00 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **28,366**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
