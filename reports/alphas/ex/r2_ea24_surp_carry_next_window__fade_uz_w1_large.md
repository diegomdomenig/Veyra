# r2_ea24_surp_carry_next_window__fade_uz_w1_large

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; minus EA2's UZ (surprise less the usual surprise) in W(1), more liquid half (63-session dollar volume rank through t-1).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 21% / 38% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -2.74 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 37.9% |
| cost-model cost a year | 24.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.72% / 2.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.46.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.47 |
| residual Sharpe after momentum and reversal | 0.60 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.48 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.64 | 0.83 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.62 |
| Sharpe, gross, best-net half-life | 0.57 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.60** | -0.09 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.57 | 0.60 | -0.09 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.02 | 0.01 | 0.00 | -0.00 | -0.06 | 0.02 | 0.04 | 0.04 | 0.01 | 0.01 | 0.01 | 0.01 | -0.01 | 0.01 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.57 | -0.76% | 4.77% | 37.9% |
| 2 | -0.65 | -0.21 | -3.54% | 2.30% | 18.3% |
| 5 | -0.71 | -0.15 | -2.29% | 1.64% | 13.0% |
| 10 | -0.82 | -0.29 | -2.44% | 1.41% | 11.2% |
| 20 | -0.93 | -0.55 | -1.79% | 0.53% | 4.2% |
| 40 | -0.73 | -0.38 | -1.28% | 0.41% | 3.3% |
| 60 | -0.65 | -0.31 | -1.11% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.00 | -0.02 | -0.01 | -0.19 | -0.01 | -0.06 | -0.06 | -0.01 | -0.19 | -0.20 | -0.11 | -0.09 | -0.09 | -0.09 | -0.13 | -0.08 | -0.03 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.18 | 0.00 | -0.62 | 0.00 | -0.62 | 0.00 | -0.62 |
| 2014 | -0.15 | 0.79 | -0.10 | 0.79 | -0.10 | 0.79 | -0.10 |
| 2015 | -0.10 | -0.06 | -0.99 | -0.06 | -0.99 | -0.06 | -0.99 |
| 2016 | 0.17 | 1.17 | 0.50 | 1.17 | 0.50 | 1.17 | 0.50 |
| 2017 | 0.26 | 1.65 | 0.88 | 1.65 | 0.88 | 1.65 | 0.88 |
| 2018 | 0.34 | -0.14 | -0.84 | -0.14 | -0.84 | -0.14 | -0.84 |
| 2019 | -0.28 | -0.26 | -0.94 | -0.26 | -0.94 | -0.26 | -0.94 |
| 2020 | 0.31 | 1.32 | 0.68 | 1.32 | 0.68 | 1.32 | 0.68 |
| 2021 | -0.25 | 0.80 | 0.04 | 0.80 | 0.04 | 0.80 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 28% of the gross P&L (21% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 3.85% against 4.10%).
- Against the market: long side 1.72% a year (Sharpe 0.28), short side 2.46% (Sharpe 0.44; positive = its names lagged the market); long share 41%. Raw: long 5.22%, short -1.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -56% | -2.31% | -0.51 | 0.11 |
| high | 156% | 6.40% | 1.03 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.582% | 14.2% | 85 |
| URBN@2004-01-02 | URBN | -0.520% | -12.7% | 39 |
| SFIX@2017-11-17 | SFIX | 0.457% | 11.2% | 1 |
| TTD@2016-09-21 | TTD | 0.404% | 9.9% | 28 |
| PBYI@2012-10-19 | PBYI | -0.396% | -9.7% | 29 |
| BURL@2013-10-02 | BURL | 0.360% | 8.8% | 33 |
| CYBR@2014-09-24 | CYBR | -0.356% | -8.7% | 42 |
| ADSK@2004-01-02 | ADSK | 0.342% | 8.4% | 74 |
| RETA@2016-05-26 | RETA | 0.337% | 8.2% | 19 |
| SPLK@2012-04-19 | SPLK | 0.332% | 8.1% | 65 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | NVDA@2004-01-02 | NVDA | 0.19787 | 29.8% | 5.8978% | 14.4% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.11641 | 39.2% | 4.5679% | 11.2% |  |
| 2020-05-27 | STNE@2018-10-25 | STNE | 0.11802 | 27.4% | 3.2311% | 7.9% |  |
| 2016-08-11 | FD@2004-01-02 | M | -0.17469 | 17.1% | -2.9852% | -7.3% |  |
| 2020-05-15 | FTCH@2018-09-21 | FTCH | -0.24241 | -11.3% | 2.7307% | 6.7% |  |
| 2018-08-10 | PANL@2004-01-02 | OLED | -0.19418 | 13.5% | -2.6300% | -6.4% |  |
| 2019-08-29 | BURL@2013-10-02 | BURL | 0.13648 | 18.6% | 2.5324% | 6.2% |  |
| 2020-05-13 | CYBR@2014-09-24 | CYBR | 0.19588 | -12.2% | -2.3883% | -5.8% |  |
| 2021-11-18 | FD@2004-01-02 | M | 0.10829 | 21.2% | 2.2929% | 5.6% |  |
| 2021-05-12 | LITE@2015-08-04 | LITE | 0.13400 | -16.9% | -2.2675% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.13 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **62,918**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
