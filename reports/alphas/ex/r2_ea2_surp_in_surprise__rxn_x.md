# r2_ea2_surp_in_surprise__rxn_x

EA2 reversal reading: minus the 15:30 announcement reaction less its cross-sectional fit on the surprise-in-surprise (both decayed over 42 sessions): the move the news does not explain reverts.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.41 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.10 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 532% / 13% / 48% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -1.29 |
| IC t-stat (Newey-West, 10 lags) | -3.21 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0031 / -2.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / -0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.05 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.20 | -0.15 |
| residual Sharpe after momentum and reversal | 0.41 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.00 |
| rank IC x 100 | -0.24 | -0.26 |
| IC t-stat | -3.21 | -3.32 |
| P&L t-stat, gross, unsmoothed | -0.55 | -0.43 |
| Sharpe, gross, best-net half-life | 0.07 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.38 |
| best-net half-life | 60 | 40 |
| style R² | 0.50 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.13 | **0.41** | -0.21 | 0.02 | 0.39 |
| unsmoothed (h0) | -0.20 | -0.19 | -0.15 | 0.07 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.10 | -0.12 | -0.03 | 0.04 | 0.08 | -0.66 | 0.06 | -0.27 | -0.19 | 0.28 | 0.25 | 0.17 | 0.20 | -0.20 | 0.50 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | -0.20 | -2.31% | 1.75% | 13.9% |
| 2 | -0.92 | -0.01 | -1.42% | 1.16% | 9.2% |
| 5 | -0.66 | 0.06 | -0.96% | 0.82% | 6.5% |
| 10 | -0.48 | 0.10 | -0.70% | 0.60% | 4.8% |
| 20 | -0.34 | 0.13 | -0.52% | 0.48% | 3.8% |
| 40 | -0.29 | 0.10 | -0.49% | 0.41% | 3.3% |
| 60 | -0.28 | 0.07 | -0.50% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.24 | -0.23 | -0.22 | -0.23 | -0.23 | -0.21 | -0.20 | -0.21 | -0.17 | -0.19 | -0.15 | -0.13 | -0.13 | -0.13 | -0.11 | -0.09 | -0.08 | -0.07 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.81 | 0.48 | -0.34 | -1.02 | 0.88 | 0.58 |
| 2013 | -0.32 | -0.32 | -0.95 | -0.92 | -2.46 | -0.28 | -0.76 |
| 2014 | -0.28 | -1.82 | -2.45 | -1.88 | -3.37 | -1.13 | -1.60 |
| 2015 | -0.64 | 0.07 | -0.52 | -1.98 | -3.48 | -0.21 | -0.63 |
| 2016 | -0.22 | 0.76 | 0.16 | -1.06 | -2.55 | 0.41 | -0.03 |
| 2017 | -0.23 | -0.76 | -1.33 | -0.78 | -2.42 | -0.55 | -0.93 |
| 2018 | -0.12 | -0.32 | -0.85 | 1.30 | 0.02 | -0.76 | -1.14 |
| 2019 | -0.19 | 1.36 | 0.90 | 0.79 | -0.43 | 1.31 | 0.97 |
| 2020 | -0.14 | 0.75 | 0.40 | 1.18 | 0.27 | 0.78 | 0.51 |
| 2021 | -0.30 | -0.33 | -0.75 | 0.02 | -1.01 | -0.58 | -0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.13

- Top 1% of name-days: 532% of the gross P&L (13% of the absolute contributions); top 10 names: 48%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.15% against 0.21%).
- Against the market: long side 0.43% a year (Sharpe 0.45), short side -0.23% (Sharpe -0.20; positive = its names lagged the market); long share 213%. Raw: long 8.12%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.01% | -0.02 | 0.30 |
| mid | -61% | -0.13% | -0.14 | 0.33 |
| high | 168% | 0.35% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TITN@2007-12-06 | TITN | 0.090% | 43.6% | 1043 |
| CMN@2004-01-02 |  | -0.058% | -28.3% | 2281 |
| LULU@2007-07-30 | LULU | -0.046% | -22.2% | 2408 |
| APOL@2004-01-02 |  | 0.045% | 21.7% | 1176 |
| MGNX@2013-10-10 | MGNX | -0.038% | -18.6% | 1676 |
| CASY@2004-01-02 | CASY | 0.037% | 18.0% | 2404 |
| ALOG@2004-01-02 |  | 0.035% | 17.0% | 1526 |
| OCZ@2010-04-23 | OCZ | 0.033% | 15.9% | 57 |
| ULTA@2007-10-25 | ULTA | 0.033% | 15.9% | 2408 |
| NVDA@2004-01-02 | NVDA | -0.031% | -15.3% | 2363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.06475 | 7.3% | 0.4735% | 23.1% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.07232 | -6.4% | -0.4618% | -22.5% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | 0.02175 | 17.6% | 0.3833% | 18.7% |  |
| 2012-06-12 | DBRN@2004-01-02 | ASNA | -0.05643 | 6.6% | -0.3739% | -18.2% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.07460 | 4.8% | 0.3617% | 17.6% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.06966 | 5.0% | 0.3484% | 17.0% |  |
| 2012-06-29 | TITN@2007-12-06 | TITN | 0.05452 | 6.4% | 0.3475% | 16.9% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | 0.07694 | -4.2% | -0.3235% | -15.8% |  |
| 2012-06-21 | CMN@2004-01-02 | CMN | -0.06678 | -4.6% | 0.3043% | 14.8% |  |
| 2012-06-14 | CMN@2004-01-02 | CMN | -0.07820 | 3.9% | -0.3013% | -14.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: -154% of the gross P&L (14% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.39% against -0.33%).
- Against the market: long side 0.43% a year (Sharpe 0.28), short side -0.75% (Sharpe -0.50; positive = its names lagged the market); long share -131%. Raw: long 8.12%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.02% | 0.03 | 0.30 |
| mid | 32% | -0.11% | -0.11 | 0.32 |
| high | 75% | -0.25% | -0.26 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CMN@2004-01-02 |  | -0.071% | 21.6% | 1488 |
| LNN@2004-01-02 | LNN | -0.061% | 18.7% | 1554 |
| LULU@2007-07-30 | LULU | -0.059% | 17.9% | 1610 |
| CIEN@2004-01-02 | CIEN | -0.059% | 17.8% | 1605 |
| SVU@2004-01-02 |  | -0.058% | 17.6% | 698 |
| RECN@2004-01-02 | RGP | 0.057% | -17.3% | 1386 |
| TITN@2007-12-06 | TITN | 0.056% | -16.9% | 645 |
| FCEL@2004-01-02 | FCEL | -0.055% | 16.6% | 165 |
| AMBA@2012-10-10 | AMBA | -0.052% | 15.7% | 1365 |
| CAMP@2004-01-02 | CAMP | 0.051% | -15.3% | 1049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-12 | DBRN@2004-01-02 | ASNA | -0.06770 | 6.6% | -0.4487% | 13.6% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | 0.02469 | 17.6% | 0.4353% | -13.2% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.05769 | -6.4% | -0.3684% | 11.2% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.07579 | 4.8% | 0.3674% | -11.2% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | 0.02607 | -13.8% | -0.3585% | 10.9% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.04483 | 7.3% | 0.3278% | -10.0% |  |
| 2021-01-27 | PETS@2004-01-23 | PETS | 0.00834 | 33.6% | 0.2806% | -8.5% |  |
| 2012-06-13 | TITN@2007-12-06 | TITN | 0.07658 | -3.5% | -0.2672% | 8.1% |  |
| 2012-07-06 | TIBX@2004-01-02 | TIBX | -0.04213 | -6.3% | 0.2663% | -8.1% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.05145 | 5.0% | 0.2574% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.25 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **22,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
