# r2_nw73_stale_news_fade__spread_c

Post-hoc: as __spread with cut-offs 0.7 / 0.15.

Family NW, catalogue idea NW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 15% / -61% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.46 |
| residual Sharpe after momentum and reversal | 0.48 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.57 |
| rank IC x 100 | 0.03 | 0.01 |
| IC t-stat | 0.72 | 0.31 |
| P&L t-stat, gross, unsmoothed | 1.20 | 1.50 |
| Sharpe, gross, best-net half-life | 0.32 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.48** | -0.00 | -0.24 | 0.02 |
| unsmoothed (h0) | 0.37 | 0.48 | -0.00 | -0.24 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | 0.01 | 0.06 | -0.02 | -0.05 | 0.20 | 0.03 | 0.10 | 0.13 | -0.06 | -0.09 | -0.07 | -0.07 | 0.08 | 0.07 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.37 | -8.10% | 10.26% | 81.4% |
| 2 | -0.73 | 0.36 | -3.35% | 4.76% | 37.8% |
| 5 | -0.59 | 0.30 | -1.98% | 2.75% | 21.8% |
| 10 | -0.52 | 0.22 | -1.37% | 1.70% | 13.5% |
| 20 | -0.36 | 0.25 | -0.78% | 1.06% | 8.4% |
| 40 | -0.23 | 0.28 | -0.44% | 0.72% | 5.7% |
| 60 | -0.15 | 0.32 | -0.28% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.04 | 0.01 | 0.02 | -0.05 | -0.02 | 0.00 | 0.02 | -0.01 | -0.04 | -0.02 | 0.03 | 0.03 | 0.04 | 0.02 | 0.00 | -0.05 | -0.05 | -0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 1.22 | -0.80 | 1.22 | -0.80 | -0.79 | -1.29 |
| 2013 | 0.04 | 0.26 | -2.10 | 0.26 | -2.10 | 1.02 | 0.50 |
| 2014 | -0.14 | 0.21 | -2.19 | 0.21 | -2.19 | 0.23 | -0.32 |
| 2015 | 0.25 | 0.02 | -2.13 | 0.02 | -2.13 | 0.22 | -0.25 |
| 2016 | -0.01 | 0.23 | -1.42 | 0.23 | -1.42 | -0.79 | -1.33 |
| 2017 | -0.23 | -1.14 | -2.69 | -1.14 | -2.69 | 0.71 | 0.28 |
| 2018 | -0.13 | 0.52 | -1.07 | 0.52 | -1.07 | 0.62 | 0.18 |
| 2019 | -0.04 | -0.23 | -1.75 | -0.23 | -1.75 | 0.82 | 0.39 |
| 2020 | 0.23 | 0.74 | -0.27 | 0.74 | -0.27 | -0.37 | -0.80 |
| 2021 | 0.23 | 1.64 | 0.28 | 1.64 | 0.28 | 1.47 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: 52% of the gross P&L (15% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 3.08% against 2.41%).
- Against the market: long side 0.05% a year (Sharpe 0.01), short side 2.36% (Sharpe 0.43; positive = its names lagged the market); long share 2%. Raw: long 7.92%, short -5.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.26% | 0.07 | 0.15 |
| mid | 8% | 0.20% | 0.04 | 0.26 |
| high | 81% | 1.95% | 0.49 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.574% | -23.9% | 21 |
| IMMU@2004-01-02 | IMMU | -0.350% | -14.5% | 83 |
| CYRX@2015-07-24 | CYRX | 0.329% | 13.7% | 30 |
| SGMO@2004-01-02 | SGMO | -0.324% | -13.5% | 85 |
| MNK@2013-07-01 | MNK | 0.295% | 12.2% | 153 |
| ENDP@2004-01-02 | ENDP | -0.280% | -11.6% | 188 |
| COTY@2013-06-13 | COTY | -0.268% | -11.1% | 131 |
| FB@2012-05-18 | FB | -0.267% | -11.1% | 805 |
| GOGO@2013-06-21 | GOGO | -0.262% | -10.9% | 208 |
| ICPT@2012-10-11 | ICPT | 0.231% | 9.6% | 128 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.03054 | 171.6% | -5.2398% | -21.8% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.07325 | -38.4% | -2.8120% | -11.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.02444 | 99.8% | -2.4388% | -10.1% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | -0.04516 | 53.0% | -2.3929% | -10.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.02829 | -84.5% | -2.3913% | -10.0% | yes |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.03384 | 68.1% | 2.3032% | 9.6% |  |
| 2019-01-02 | WATT@2014-03-28 | WATT | 0.10989 | 18.7% | 2.0498% | 8.5% |  |
| 2019-02-08 | COTY@2013-06-13 | COTY | -0.06291 | 32.2% | -2.0226% | -8.4% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.09168 | 21.2% | -1.9447% | -8.1% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.05446 | -35.5% | 1.9335% | 8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.10 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **84,205**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
