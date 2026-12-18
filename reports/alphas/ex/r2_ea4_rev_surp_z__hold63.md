# r2_ea4_rev_surp_z__hold63

EA4: revenue surprise (actual over consensus revenue - 1, clipped at +-0.5) scaled by the std of the firm's previous 8 revenue surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; held 63 sessions (variant d).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -128% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 5.55 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0055 / 5.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / 0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.42 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.36 |
| residual Sharpe after momentum and reversal | 0.29 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.50 |
| rank IC x 100 | 0.51 | 0.56 |
| IC t-stat | 5.55 | 5.62 |
| P&L t-stat, gross, unsmoothed | 1.39 | 1.09 |
| Sharpe, gross, best-net half-life | 0.45 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.29** | 0.27 | -0.00 | 0.47 |
| unsmoothed (h0) | 0.47 | 0.29 | 0.27 | -0.00 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.16 | 0.05 | -0.06 | 0.07 | 0.67 | -0.02 | 0.42 | 0.11 | -0.38 | -0.34 | -0.26 | -0.26 | 0.41 | 0.58 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.47 | -0.16% | 0.75% | 5.9% |
| 2 | -0.12 | 0.32 | -0.21% | 0.55% | 4.4% |
| 5 | -0.08 | 0.30 | -0.16% | 0.48% | 3.8% |
| 10 | -0.04 | 0.31 | -0.07% | 0.43% | 3.4% |
| 20 | 0.04 | 0.35 | 0.09% | 0.38% | 3.0% |
| 40 | 0.14 | 0.41 | 0.31% | 0.34% | 2.7% |
| 60 | 0.20 | 0.45 | 0.44% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.49 | 0.47 | 0.45 | 0.45 | 0.46 | 0.44 | 0.45 | 0.45 | 0.44 | 0.44 | 0.44 | 0.43 | 0.43 | 0.42 | 0.41 | 0.42 | 0.43 | 0.42 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | -0.58 | -1.05 | -0.58 | -1.05 | -0.55 | -0.79 |
| 2013 | 0.39 | 1.51 | 0.58 | 1.51 | 0.58 | 1.12 | 0.64 |
| 2014 | 0.30 | 0.87 | -0.07 | 0.87 | -0.07 | 2.02 | 1.58 |
| 2015 | 1.00 | 1.86 | 1.29 | 1.86 | 1.29 | 1.57 | 1.31 |
| 2016 | 0.02 | -2.74 | -3.32 | -2.74 | -3.32 | -2.80 | -3.06 |
| 2017 | 0.81 | 1.58 | 0.91 | 1.58 | 0.91 | 2.07 | 1.78 |
| 2018 | 0.69 | 1.76 | 1.10 | 1.76 | 1.10 | 1.54 | 1.26 |
| 2019 | 0.22 | -0.35 | -0.87 | -0.35 | -0.87 | -0.60 | -0.86 |
| 2020 | 0.74 | 0.70 | 0.30 | 0.70 | 0.30 | 0.59 | 0.42 |
| 2021 | 1.00 | 1.02 | 0.51 | 1.02 | 0.51 | 1.05 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -128% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.95% against 0.83%).
- Against the market: long side 1.02% a year (Sharpe 1.01), short side -0.20% (Sharpe -0.19; positive = its names lagged the market); long share 125%. Raw: long 8.69%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.10% | 0.12 | 0.31 |
| mid | 52% | 0.43% | 0.47 | 0.32 |
| high | 36% | 0.30% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.089% | 10.7% | 2106 |
| GME@2004-01-02 | GME | -0.047% | -5.6% | 1955 |
| TITN@2007-12-06 | TITN | 0.044% | 5.3% | 894 |
| MOV@2004-01-02 | MOV | -0.042% | -5.0% | 2115 |
| WOR@2004-01-02 | WOR | 0.040% | 4.9% | 2220 |
| AVII@2004-01-02 | SRPT | -0.038% | -4.6% | 1985 |
| CASY@2004-01-02 | CASY | 0.036% | 4.4% | 2257 |
| SHOP@2015-05-21 | SHOP | 0.033% | 4.0% | 1351 |
| JOYG@2004-01-02 |  | -0.033% | -4.0% | 1182 |
| PBYI@2012-10-19 | PBYI | -0.033% | -4.0% | 928 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-07 | CYBX@2004-01-02 | CYBX | 0.10402 | 4.6% | 0.4784% | 5.8% |  |
| 2012-06-07 | UNFI@2004-01-02 | UNFI | 0.11916 | -3.2% | -0.3850% | -4.7% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.04966 | 7.3% | 0.3632% | 4.4% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.05393 | -6.4% | -0.3444% | -4.2% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.05675 | 5.6% | 0.3163% | 3.8% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.05786 | -5.4% | -0.3123% | -3.8% |  |
| 2012-06-29 | BKS@2004-01-02 | BKS | -0.03448 | 7.9% | -0.2736% | -3.3% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.03944 | -6.9% | 0.2718% | 3.3% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.03561 | 7.6% | -0.2713% | -3.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00131 | 199.7% | -0.2610% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.60 | 0.74 |

## Trials

Trials in this window, every evaluation counted: **30,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
