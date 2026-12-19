# r2_fc35_inventory_surprise_10q__builds_rpos_z

Doubt test: __builds_z where revenue_sue > 0 (builds alongside growing revenue); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.60 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 18% / 36% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.82 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 46% |
| event IC (scored names only), mean / t-stat | 0.0049 / 2.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / -0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.60 |
| residual Sharpe after momentum and reversal | 0.60 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.61 |
| rank IC x 100 | 0.19 | 0.18 |
| IC t-stat | 3.82 | 3.39 |
| P&L t-stat, gross, unsmoothed | 2.14 | 2.02 |
| Sharpe, gross, best-net half-life | 0.19 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.03 |
| best-net half-life | 60 | 10 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.60** | 0.06 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.65 | 0.60 | 0.06 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.03 | 0.04 | -0.04 | -0.02 | 0.10 | 0.03 | -0.03 | 0.11 | -0.06 | -0.04 | -0.01 | 0.01 | 0.06 | 0.04 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.65 | -0.48% | 2.19% | 17.4% |
| 2 | -0.24 | 0.36 | -0.66% | 1.40% | 11.1% |
| 5 | -0.22 | 0.28 | -0.54% | 1.00% | 8.0% |
| 10 | -0.10 | 0.30 | -0.24% | 0.69% | 5.5% |
| 20 | -0.12 | 0.21 | -0.26% | 0.49% | 3.9% |
| 40 | -0.13 | 0.17 | -0.27% | 0.39% | 3.1% |
| 60 | -0.10 | 0.19 | -0.21% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | 0.15 | 0.14 | 0.13 | 0.17 | 0.17 | 0.18 | 0.16 | 0.14 | 0.14 | 0.13 | 0.15 | 0.19 | 0.18 | 0.16 | 0.13 | 0.15 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.37 | -0.19 | 0.37 | -0.19 | 0.41 | 0.18 |
| 2013 | 0.14 | -0.45 | -1.59 | -0.45 | -1.59 | 0.33 | -0.04 |
| 2014 | 0.42 | 1.99 | 0.92 | 1.99 | 0.92 | 0.61 | 0.25 |
| 2015 | 0.07 | 0.23 | -0.55 | 0.23 | -0.55 | 0.61 | 0.30 |
| 2016 | 0.19 | 2.03 | 1.23 | 2.03 | 1.23 | 0.19 | -0.11 |
| 2017 | 0.27 | 0.28 | -0.85 | 0.28 | -0.85 | -1.95 | -2.34 |
| 2018 | 0.15 | 1.40 | 0.39 | 1.40 | 0.39 | 1.93 | 1.63 |
| 2019 | 0.01 | -0.37 | -1.17 | -0.37 | -1.17 | 0.47 | 0.19 |
| 2020 | 0.23 | 0.85 | 0.30 | 0.85 | 0.30 | -0.90 | -1.13 |
| 2021 | 0.32 | 0.20 | -0.69 | 0.20 | -0.69 | 0.28 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 15% of the gross P&L (18% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.95% against 1.95%).
- Against the market: long side 0.30% a year (Sharpe 0.10), short side 1.66% (Sharpe 0.49; positive = its names lagged the market); long share 15%. Raw: long 7.60%, short -5.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.91% | 0.49 | 0.27 |
| mid | 42% | 0.82% | 0.43 | 0.29 |
| high | 11% | 0.21% | 0.11 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.288% | 14.8% | 677 |
| DE@2004-01-02 | DE | -0.221% | -11.3% | 477 |
| PLUG@2004-01-02 | PLUG | 0.220% | 11.3% | 163 |
| AAOI@2013-09-26 | AAOI | 0.162% | 8.3% | 480 |
| CAM@2004-01-02 | CAM | 0.157% | 8.0% | 477 |
| DAR@2004-01-02 | DAR | -0.156% | -8.0% | 795 |
| MTSI@2012-03-15 | MTSI | 0.137% | 7.0% | 693 |
| GD@2004-01-02 | GD | -0.132% | -6.8% | 833 |
| CMN@2004-01-02 |  | 0.127% | 6.5% | 902 |
| HZO@2004-01-02 | HZO | 0.126% | 6.5% | 447 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.03010 | 42.6% | 1.2824% | 6.6% |  |
| 2019-01-16 | UNFI@2004-01-02 | UNFI | -0.02930 | 28.3% | -0.8289% | -4.3% |  |
| 2021-01-28 | HZO@2004-01-02 | HZO | 0.07085 | -11.3% | -0.8036% | -4.1% |  |
| 2016-04-19 | AAOI@2013-09-26 | AAOI | -0.02691 | -27.3% | 0.7334% | 3.8% |  |
| 2015-01-09 | FIVE@2012-07-19 | FIVE | -0.03566 | -19.4% | 0.6904% | 3.6% |  |
| 2020-10-02 | NEOG@2004-01-02 | NEOG | -0.05809 | -11.5% | 0.6672% | 3.4% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | 0.02807 | 23.6% | 0.6611% | 3.4% |  |
| 2017-10-03 | TTS@2012-08-22 | TTS | 0.01741 | -36.0% | -0.6265% | -3.2% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | -0.01681 | -35.2% | 0.5923% | 3.0% |  |
| 2021-01-27 | HZO@2004-01-02 | HZO | 0.07655 | 7.6% | 0.5815% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.15 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **85,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
