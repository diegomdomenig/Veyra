# r2_ea5_surp_rev_margin_split__ctrl_sp_h63vs

EA5 control: the plain EPS surprise on EA5's releases, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.04 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -614% / 11% / 64% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.74 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.38 |
| residual Sharpe after momentum and reversal | 0.04 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.35 |
| rank IC x 100 | 0.12 | 0.11 |
| IC t-stat | 1.74 | 1.40 |
| P&L t-stat, gross, unsmoothed | 0.32 | 1.23 |
| Sharpe, gross, best-net half-life | 0.06 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.04** | 0.06 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.11 | 0.04 | 0.06 | -0.01 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.05 | -0.05 | 0.06 | 0.06 | 0.27 | -0.02 | -0.07 | 0.11 | -0.07 | -0.03 | 0.03 | 0.02 | 0.04 | 0.15 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.11 | -0.92% | 0.81% | 6.4% |
| 2 | -0.77 | -0.09 | -0.94% | 0.59% | 4.7% |
| 5 | -0.76 | -0.15 | -0.94% | 0.52% | 4.1% |
| 10 | -0.70 | -0.14 | -0.89% | 0.47% | 3.7% |
| 20 | -0.58 | -0.07 | -0.76% | 0.43% | 3.4% |
| 40 | -0.45 | 0.02 | -0.61% | 0.39% | 3.1% |
| 60 | -0.38 | 0.06 | -0.53% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.10 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.06 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.07 | 0.06 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.65 | -1.16 | -0.65 | -1.16 | -1.33 | -1.64 |
| 2013 | 0.32 | 2.40 | 1.11 | 2.40 | 1.11 | 1.96 | 1.29 |
| 2014 | 0.13 | -0.03 | -1.38 | -0.03 | -1.38 | 0.90 | 0.22 |
| 2015 | 0.50 | 1.56 | 0.54 | 1.56 | 0.54 | 0.81 | 0.33 |
| 2016 | 0.09 | -1.12 | -2.21 | -1.12 | -2.21 | -1.23 | -1.72 |
| 2017 | 0.36 | 1.89 | 0.60 | 1.89 | 0.60 | 1.39 | 0.80 |
| 2018 | -0.04 | -0.97 | -2.06 | -0.97 | -2.06 | -0.97 | -1.56 |
| 2019 | -0.68 | -2.48 | -3.53 | -2.48 | -3.53 | -1.28 | -1.87 |
| 2020 | -0.10 | -0.78 | -1.49 | -0.78 | -1.49 | -0.53 | -0.93 |
| 2021 | 0.63 | 1.91 | 1.29 | 1.91 | 1.29 | 1.54 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: -614% of the gross P&L (11% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.09% against 0.13%).
- Against the market: long side 0.24% a year (Sharpe 0.14), short side -0.13% (Sharpe -0.08; positive = its names lagged the market); long share 212%. Raw: long 7.91%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.05% | -0.08 | 0.30 |
| mid | 204% | 0.26% | 0.35 | 0.32 |
| high | -63% | -0.08% | -0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.142% | -109.7% | 2124 |
| TITN@2007-12-06 | TITN | 0.075% | 58.2% | 540 |
| BF.B@2004-01-02 | BF.B | -0.058% | -44.5% | 1054 |
| SVU@2004-01-02 | SVU | 0.054% | 41.9% | 932 |
| WOR@2004-01-02 | WOR | 0.050% | 38.5% | 2157 |
| CYBX@2004-01-02 | LIVN | 0.047% | 36.1% | 2043 |
| APOL@2004-01-02 |  | -0.037% | -28.2% | 906 |
| SPR@2006-11-21 | SPR | 0.032% | 24.9% | 1783 |
| F@2004-01-02 | F | 0.031% | 23.8% | 2015 |
| RE@2004-01-02 | RE | 0.030% | 23.0% | 2022 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | TITN@2007-12-06 | TITN | -0.04041 | -21.8% | 0.8795% | 67.9% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.03513 | -13.8% | 0.4832% | 37.3% |  |
| 2012-06-19 | ADM@2004-01-02 | ADM | 0.11735 | -3.6% | -0.4275% | -33.0% |  |
| 2012-06-14 | FO@2004-01-02 | BEAM | -0.11393 | 2.9% | -0.3264% | -25.2% |  |
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.06941 | 4.6% | 0.3192% | 24.6% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.03022 | -9.4% | -0.2833% | -21.9% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.05531 | -5.0% | 0.2789% | 21.5% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.05906 | 4.6% | -0.2702% | -20.9% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.07436 | -3.5% | -0.2601% | -20.1% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | 0.06118 | -4.2% | -0.2572% | -19.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.19 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **39,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
