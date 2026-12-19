# r2_fq90_profit_threshold_cross__fcf_big

Free-cash-flow crossing, events in the 1,000 largest names only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.21 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.27 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -253% / 42% / 99% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0061 / -1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / 0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.17 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.22 | 0.13 |
| residual Sharpe after momentum and reversal | 0.21 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.16 |
| rank IC x 100 | 0.48 | 0.61 |
| IC t-stat | 3.22 | 3.62 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.39 |
| Sharpe, gross, best-net half-life | 0.23 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.05 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.29 | **0.21** | 0.12 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.22 | 0.14 | 0.12 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.08 | 0.15 | -0.07 | -0.02 | 0.01 | 0.17 | -0.04 | 0.08 | -0.01 | -0.05 | -0.12 | -0.10 | -0.18 | 0.16 | 0.09 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.22 | -0.48% | 0.88% | 7.0% |
| 2 | 0.01 | 0.29 | 0.02% | 0.55% | 4.3% |
| 5 | -0.07 | 0.18 | -0.18% | 0.46% | 3.7% |
| 10 | -0.07 | 0.15 | -0.19% | 0.39% | 3.1% |
| 20 | 0.02 | 0.23 | 0.06% | 0.37% | 3.0% |
| 40 | -0.05 | 0.15 | -0.15% | 0.33% | 2.6% |
| 60 | -0.04 | 0.17 | -0.11% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.45 | 0.41 | 0.43 | 0.47 | 0.52 | 0.55 | 0.56 | 0.55 | 0.55 | 0.58 | 0.57 | 0.59 | 0.54 | 0.48 | 0.53 | 0.50 | 0.49 | 0.52 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.98 | -0.25 | -0.50 | -0.16 | -0.49 | -0.32 | -0.55 |
| 2013 | 0.67 | 0.47 | 0.14 | 0.50 | 0.07 | -0.51 | -0.75 |
| 2014 | 0.18 | 0.49 | 0.22 | 1.09 | 0.58 | -0.10 | -0.31 |
| 2015 | 1.01 | 0.67 | 0.38 | 0.56 | 0.15 | 0.20 | -0.01 |
| 2016 | 0.30 | 1.35 | 1.09 | 1.14 | 0.78 | 1.24 | 1.05 |
| 2017 | 0.58 | 0.37 | -0.05 | -0.42 | -1.04 | 0.83 | 0.56 |
| 2018 | -0.60 | 1.98 | 1.73 | 1.65 | 1.20 | 1.56 | 1.33 |
| 2019 | 0.65 | 0.42 | 0.10 | 0.81 | 0.32 | -0.70 | -0.93 |
| 2020 | 0.15 | -1.86 | -2.08 | -1.70 | -2.01 | 0.18 | 0.02 |
| 2021 | 1.18 | -0.17 | -0.44 | -0.48 | -0.85 | -0.09 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.29

- Top 1% of name-days: -253% of the gross P&L (42% of the absolute contributions); top 10 names: 99%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.71% against 0.75%).
- Against the market: long side -0.15% a year (Sharpe -0.07), short side 0.89% (Sharpe 0.35; positive = its names lagged the market); long share -21%. Raw: long 6.86%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.20% | 0.42 | 0.03 |
| mid | -25% | -0.18% | -0.11 | 0.25 |
| high | 99% | 0.73% | 0.31 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.286% | 38.3% | 1063 |
| HUN@2005-02-11 | HUN | -0.207% | -27.8% | 1851 |
| DXCM@2005-04-14 | DXCM | 0.184% | 24.7% | 1635 |
| ESV@2004-01-02 | ESV | 0.174% | 23.4% | 1059 |
| WYNN@2004-01-02 | WYNN | 0.174% | 23.3% | 1851 |
| NVAX@2004-01-02 | NVAX | 0.134% | 17.9% | 568 |
| HAL@2004-01-02 | HAL | -0.131% | -17.6% | 1851 |
| MU@2004-01-02 | MU | -0.130% | -17.4% | 1851 |
| AR@2013-10-10 | AR | 0.128% | 17.2% | 1021 |
| REGN@2004-01-02 | REGN | 0.127% | 17.0% | 1851 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | DXCM@2005-04-14 | DXCM | -0.02883 | -32.7% | 0.9413% | 12.6% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.02180 | -39.2% | 0.8541% | 11.5% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.01264 | 64.9% | 0.8201% | 11.0% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | -0.01840 | 34.4% | -0.6337% | -8.5% |  |
| 2016-02-29 | ENDP@2004-01-02 | ENDP | -0.02982 | -21.0% | 0.6269% | 8.4% |  |
| 2016-04-21 | XON@2013-08-08 | XON | 0.02277 | -26.4% | -0.6014% | -8.1% |  |
| 2016-03-15 | ENDP@2004-01-02 | ENDP | -0.02608 | -22.6% | 0.5894% | 7.9% |  |
| 2017-05-02 | AMD@2004-01-02 | AMD | 0.01985 | -24.2% | -0.4808% | -6.5% |  |
| 2017-03-29 | VRTX@2004-01-02 | VRTX | 0.02263 | 20.5% | 0.4629% | 6.2% |  |
| 2019-07-25 | SAVE@2011-05-26 | SAVE | 0.01900 | -23.7% | -0.4501% | -6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -324% of the gross P&L (41% of the absolute contributions); top 10 names: 129%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.54% against 0.58%).
- Against the market: long side -0.65% a year (Sharpe -0.29), short side 1.22% (Sharpe 0.48; positive = its names lagged the market); long share -115%. Raw: long 6.32%, short -5.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.20% | 0.43 | 0.03 |
| mid | -49% | -0.29% | -0.18 | 0.24 |
| high | 115% | 0.67% | 0.28 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.275% | 47.5% | 924 |
| DXCM@2005-04-14 | DXCM | 0.207% | 35.8% | 1548 |
| HUN@2005-02-11 | HUN | -0.206% | -35.6% | 1767 |
| ESV@2004-01-02 | ESV | 0.197% | 34.0% | 875 |
| WYNN@2004-01-02 | WYNN | 0.151% | 26.0% | 1774 |
| MU@2004-01-02 | MU | -0.146% | -25.2% | 1774 |
| TRGP@2010-12-07 | TRGP | 0.136% | 23.6% | 1718 |
| NVAX@2004-01-02 | NVAX | 0.135% | 23.4% | 466 |
| HAL@2004-01-02 | HAL | -0.131% | -22.6% | 1774 |
| MRNA@2018-12-07 | MRNA | 0.129% | 22.3% | 453 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | DXCM@2005-04-14 | DXCM | -0.02901 | -32.7% | 0.9471% | 16.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.01304 | 64.9% | 0.8460% | 14.6% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.02075 | -39.2% | 0.8130% | 14.1% |  |
| 2016-02-29 | ENDP@2004-01-02 | ENDP | -0.02982 | -21.0% | 0.6269% | 10.8% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | -0.01778 | 34.4% | -0.6125% | -10.6% |  |
| 2016-04-21 | XON@2013-08-08 | XON | 0.02264 | -26.4% | -0.5981% | -10.3% |  |
| 2016-03-15 | ENDP@2004-01-02 | ENDP | -0.02510 | -22.6% | 0.5673% | 9.8% |  |
| 2017-05-02 | AMD@2004-01-02 | AMD | 0.01952 | -24.2% | -0.4728% | -8.2% |  |
| 2019-11-19 | CRSP@2016-10-19 | CRSP | 0.02671 | 17.0% | 0.4531% | 7.8% |  |
| 2017-03-29 | VRTX@2004-01-02 | VRTX | 0.02214 | 20.5% | 0.4528% | 7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.52 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **91,485**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
