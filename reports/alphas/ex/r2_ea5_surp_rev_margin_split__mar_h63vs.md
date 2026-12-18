# r2_ea5_surp_rev_margin_split__mar_h63vs

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(margin) alone, held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -545% / 11% / 56% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.36 |
| residual Sharpe after momentum and reversal | 0.11 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.33 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 1.22 | 0.88 |
| P&L t-stat, gross, unsmoothed | 0.37 | 1.19 |
| Sharpe, gross, best-net half-life | 0.08 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.11** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.11 | 0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | -0.10 | -0.06 | 0.07 | 0.04 | 0.16 | 0.01 | -0.18 | 0.11 | -0.01 | 0.03 | 0.09 | 0.09 | -0.05 | 0.14 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.12 | -0.92% | 0.81% | 6.5% |
| 2 | -0.79 | -0.02 | -0.85% | 0.59% | 4.7% |
| 5 | -0.76 | -0.07 | -0.83% | 0.52% | 4.1% |
| 10 | -0.70 | -0.07 | -0.79% | 0.47% | 3.8% |
| 20 | -0.60 | -0.01 | -0.69% | 0.43% | 3.4% |
| 40 | -0.48 | 0.05 | -0.57% | 0.39% | 3.1% |
| 60 | -0.43 | 0.08 | -0.52% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.06 | 0.07 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.01 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.84 | -1.45 | -0.84 | -1.45 | -1.30 | -1.67 |
| 2013 | 0.32 | 2.91 | 1.50 | 2.91 | 1.50 | 1.94 | 1.19 |
| 2014 | 0.06 | -0.24 | -1.61 | -0.24 | -1.61 | 0.65 | -0.10 |
| 2015 | 0.26 | 1.15 | -0.19 | 1.15 | -0.19 | 0.14 | -0.50 |
| 2016 | 0.19 | 0.30 | -0.95 | 0.30 | -0.95 | -0.06 | -0.66 |
| 2017 | 0.24 | 1.08 | -0.37 | 1.08 | -0.37 | 0.55 | -0.16 |
| 2018 | -0.08 | -0.97 | -2.15 | -0.97 | -2.15 | -0.90 | -1.54 |
| 2019 | -0.66 | -2.36 | -3.48 | -2.36 | -3.48 | -0.99 | -1.61 |
| 2020 | -0.13 | -0.53 | -1.27 | -0.53 | -1.27 | -0.47 | -0.91 |
| 2021 | 0.53 | 1.66 | 0.99 | 1.66 | 0.99 | 1.40 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -545% of the gross P&L (11% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.09% against 0.13%).
- Against the market: long side 0.34% a year (Sharpe 0.20), short side -0.22% (Sharpe -0.14; positive = its names lagged the market); long share 290%. Raw: long 7.99%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -92% | -0.12% | -0.18 | 0.30 |
| mid | 80% | 0.11% | 0.15 | 0.32 |
| high | 111% | 0.15% | 0.23 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SVU@2004-01-02 | SVU | 0.070% | 53.7% | 932 |
| WOR@2004-01-02 | WOR | 0.058% | 44.2% | 2157 |
| VRNT@2004-01-02 | VRNT | -0.057% | -43.5% | 2107 |
| APOL@2004-01-02 |  | -0.047% | -35.6% | 906 |
| TITN@2007-12-06 | TITN | -0.039% | -29.9% | 538 |
| AVAV@2007-01-23 | AVAV | -0.031% | -23.8% | 1204 |
| F@2004-01-02 | F | 0.031% | 23.7% | 2015 |
| GS@2004-01-02 | GS | 0.030% | 22.7% | 2360 |
| SONC@2004-01-02 |  | 0.030% | 22.6% | 1448 |
| SCHN@2004-01-02 | SCHN | 0.029% | 21.7% | 1553 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.04585 | -13.8% | 0.6307% | 48.1% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.15853 | -3.5% | -0.5546% | -42.3% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.09179 | -5.0% | 0.4628% | 35.3% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | 0.06034 | -6.9% | -0.4158% | -31.7% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08852 | 4.6% | -0.4050% | -30.9% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | 0.08633 | -4.2% | -0.3630% | -27.7% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | 0.06308 | 5.7% | 0.3592% | 27.4% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | -0.04553 | 7.3% | -0.3329% | -25.4% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | -0.05028 | -6.4% | 0.3210% | 24.5% |  |
| 2012-06-15 | COO@2004-01-02 | COO | -0.18250 | 1.8% | -0.3199% | -24.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.13 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **39,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
