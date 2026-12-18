# r2_fl73_surprisal_warning_score__only_204

FL73 single component 204: minus the sum over the firm's 8-K item 2.04 events (known by 15:30, member on the known day, within 5 sessions counted once) of 0.5^((t - t0)/126), kernel cut at 1,003 sessions; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.07 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.02 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3818% / 33% / 1501% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.28% / 0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | -0.04 |
| residual Sharpe after momentum and reversal | -0.07 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.00 |
| rank IC x 100 | -0.09 | -0.23 |
| IC t-stat | -0.70 | -2.36 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.12 |
| Sharpe, gross, best-net half-life | -0.05 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.25 |
| best-net half-life | 2 | 0 |
| style R² | 0.14 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **-0.07** | 0.10 | -0.04 | 0.05 |
| unsmoothed (h0) | -0.05 | -0.07 | 0.10 | -0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.05 | -0.03 | 0.03 | -0.05 | 0.21 | 0.05 | 0.25 | -0.04 | -0.12 | -0.21 | -0.16 | -0.27 | 0.15 | 0.14 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | -0.05 | -0.67% | 0.31% | 2.5% |
| 2 | -0.29 | -0.05 | -0.65% | 0.29% | 2.3% |
| 5 | -0.30 | -0.06 | -0.66% | 0.28% | 2.2% |
| 10 | -0.30 | -0.07 | -0.67% | 0.27% | 2.2% |
| 20 | -0.30 | -0.07 | -0.67% | 0.27% | 2.1% |
| 40 | -0.32 | -0.08 | -0.70% | 0.26% | 2.1% |
| 60 | -0.34 | -0.10 | -0.73% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.08 | -0.07 | -0.06 | -0.05 | -0.06 | -0.05 | -0.06 | -0.07 | -0.08 | -0.08 | -0.07 | -0.07 | -0.06 | -0.05 | -0.04 | -0.05 | -0.05 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | 0.14 | -0.15 | 0.14 | -0.15 | 0.16 | -0.11 |
| 2013 | 0.23 | 0.05 | -0.26 | 0.05 | -0.26 | 0.08 | -0.22 |
| 2014 | -0.15 | 0.74 | 0.43 | 0.74 | 0.43 | 0.64 | 0.34 |
| 2015 | -0.69 | 0.52 | 0.28 | 0.52 | 0.28 | 0.53 | 0.30 |
| 2016 | -0.48 | -1.00 | -1.22 | -1.00 | -1.22 | -1.05 | -1.26 |
| 2017 | 0.00 | 0.25 | -0.02 | 0.25 | -0.02 | 0.23 | -0.02 |
| 2018 | 0.42 | 1.93 | 1.67 | 1.93 | 1.67 | 1.98 | 1.72 |
| 2019 | -0.24 | -0.29 | -0.56 | -0.29 | -0.56 | -0.32 | -0.56 |
| 2020 | 0.22 | -0.49 | -0.74 | -0.49 | -0.74 | -0.39 | -0.63 |
| 2021 | 0.35 | -1.19 | -1.37 | -1.19 | -1.37 | -1.24 | -1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: 3818% of the gross P&L (33% of the absolute contributions); top 10 names: 1501%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.04% against -0.11%).
- Against the market: long side -0.32% a year (Sharpe -0.31), short side 0.17% (Sharpe 0.07; positive = its names lagged the market); long share 217%. Raw: long 7.55%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -386% | 0.42% | 0.32 | 0.27 |
| mid | -29% | 0.03% | 0.02 | 0.32 |
| high | 515% | -0.56% | -0.37 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.340% | 309.9% | 2285 |
| CDW@2013-06-27 | CDW | -0.179% | 163.5% | 1890 |
| BYD@2004-01-02 | BYD | -0.163% | 148.9% | 2517 |
| NUAN@2004-01-02 | NUAN | -0.146% | 133.2% | 2517 |
| MTZ@2004-01-02 | MTZ | -0.144% | 131.6% | 2517 |
| DLPH@2011-11-17 | APTV | -0.144% | 131.4% | 2286 |
| LRCX@2004-01-02 | LRCX | -0.138% | 126.2% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.134% | 122.7% | 2517 |
| QCOM@2004-01-02 | QCOM | -0.128% | 117.2% | 2517 |
| VRTX@2004-01-02 | VRTX | -0.128% | 116.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00784 | 134.8% | -1.0574% | 96.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00748 | 103.9% | -0.7772% | 71.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00785 | 92.7% | -0.7280% | 66.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00751 | -86.4% | 0.6483% | -59.2% | yes |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00900 | 62.4% | -0.5615% | 51.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00777 | 67.9% | -0.5272% | 48.2% |  |
| 2017-09-21 | CCC@2004-01-02 | CCC | -0.00829 | 62.1% | -0.5149% | 47.0% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00803 | -61.3% | 0.4921% | -45.0% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00740 | -62.3% | 0.4612% | -42.1% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00768 | -60.0% | 0.4607% | -42.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.13 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **63,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
