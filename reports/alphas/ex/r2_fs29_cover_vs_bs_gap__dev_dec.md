# r2_fs29_cover_vs_bs_gap__dev_dec

Leg on the firm's own norm: 1 where X is more than 0.3% below the median of its previous 8 filings, 0 for other filers.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.45 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.43 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 371% / 21% / 112% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.58 |
| IC t-stat (Newey-West, 10 lags) | -2.01 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 7.5% |
| cost-model cost a year | 3.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.67% / -0.66% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.52 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.38 | 0.45 |
| residual Sharpe after momentum and reversal | 0.45 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.56 |
| rank IC x 100 | -0.27 | -0.19 |
| IC t-stat | -2.01 | -1.34 |
| P&L t-stat, gross, unsmoothed | 1.19 | 1.44 |
| Sharpe, gross, best-net half-life | 0.45 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.45 | **0.45** | -0.04 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.38 | 0.36 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.03 | 0.03 | -0.05 | 0.12 | -0.06 | -0.03 | -0.01 | -0.09 | 0.04 | 0.01 | 0.05 | -0.02 | 0.01 | 0.03 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | 0.38 | -1.31% | 2.11% | 16.7% |
| 2 | -0.38 | 0.39 | -1.00% | 1.79% | 14.2% |
| 5 | -0.37 | 0.33 | -0.94% | 1.52% | 12.0% |
| 10 | -0.08 | 0.45 | -0.19% | 0.95% | 7.5% |
| 20 | -0.18 | 0.14 | -0.38% | 0.43% | 3.4% |
| 40 | -0.30 | 0.02 | -0.59% | 0.37% | 2.9% |
| 60 | -0.37 | -0.05 | -0.68% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.29 | -0.23 | -0.28 | -0.26 | -0.23 | -0.20 | -0.15 | -0.15 | -0.10 | -0.17 | -0.22 | -0.16 | -0.16 | -0.16 | -0.19 | -0.25 | -0.28 | -0.28 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.95 | -0.32 | -0.89 | 0.85 | -0.11 | -0.32 | -0.89 |
| 2013 | -0.05 | 1.02 | 0.43 | 0.51 | -0.54 | 1.02 | 0.43 |
| 2014 | -0.47 | -0.12 | -0.76 | 0.25 | -0.65 | -0.12 | -0.76 |
| 2015 | -0.09 | 0.34 | -0.28 | 1.42 | 0.42 | 0.34 | -0.28 |
| 2016 | 0.02 | 0.12 | -0.38 | 0.15 | -0.60 | 0.12 | -0.38 |
| 2017 | -0.93 | 1.80 | 1.28 | 0.74 | -0.13 | 1.80 | 1.28 |
| 2018 | -0.39 | 0.19 | -0.46 | 0.03 | -0.90 | 0.19 | -0.46 |
| 2019 | -0.42 | -0.34 | -0.97 | -0.36 | -1.38 | -0.34 | -0.97 |
| 2020 | 0.32 | 0.27 | -0.15 | -0.26 | -0.94 | 0.27 | -0.15 |
| 2021 | 0.20 | 1.20 | 0.75 | 0.84 | 0.14 | 1.20 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.45

- Top 1% of name-days: 371% of the gross P&L (21% of the absolute contributions); top 10 names: 112%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.91% against 1.01%).
- Against the market: long side 1.67% a year (Sharpe 0.66), short side -0.66% (Sharpe -0.44; positive = its names lagged the market); long share 166%. Raw: long 9.54%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.38% | -0.24 | 0.34 |
| mid | 84% | 0.85% | 0.61 | 0.35 |
| high | 53% | 0.54% | 0.42 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDIT@2016-02-03 | EDIT | 0.137% | 13.5% | 1137 |
| WATT@2014-03-28 | WATT | 0.130% | 12.8% | 599 |
| NVAX@2004-01-02 | NVAX | 0.120% | 11.9% | 857 |
| DNLI@2017-12-08 | DNLI | 0.116% | 11.5% | 698 |
| PRFT@2004-01-02 | PRFT | 0.112% | 11.1% | 590 |
| ARVN@2018-09-27 | ARVN | 0.107% | 10.6% | 424 |
| STMP@2004-01-02 |  | 0.107% | 10.6% | 1633 |
| GMCR@2004-01-02 |  | 0.103% | 10.2% | 1004 |
| GBT@2015-08-12 | GBT | 0.101% | 10.0% | 1197 |
| CRSP@2016-10-19 | CRSP | 0.099% | 9.8% | 908 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00707 | 168.1% | 1.1882% | 11.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00772 | 95.1% | 0.7334% | 7.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00839 | 82.2% | 0.6894% | 6.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00627 | 88.3% | 0.5536% | 5.5% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.00953 | -57.8% | -0.5507% | -5.5% |  |
| 2014-02-11 | BLOX@2012-04-20 | BLOX | 0.01128 | -48.1% | -0.5431% | -5.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00814 | 64.9% | 0.5280% | 5.2% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | 0.00933 | 49.8% | 0.4648% | 4.6% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.01115 | 39.3% | 0.4384% | 4.3% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00518 | -78.8% | -0.4084% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 422% of the gross P&L (24% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.11% against 1.05%).
- Against the market: long side 2.19% a year (Sharpe 0.73), short side -1.15% (Sharpe -0.57; positive = its names lagged the market); long share 209%. Raw: long 10.06%, short -9.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.08% | -0.04 | 0.33 |
| mid | 42% | 0.44% | 0.23 | 0.35 |
| high | 66% | 0.69% | 0.42 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAKE@2004-01-02 | LAKE | 0.235% | 22.3% | 258 |
| CEMP@2012-02-03 | CEMP | -0.206% | -19.6% | 336 |
| ARUN@2007-03-27 | ARUN | 0.185% | 17.6% | 570 |
| JBL@2004-01-02 | JBL | 0.180% | 17.1% | 1596 |
| LRCX@2004-01-02 | LRCX | 0.158% | 15.0% | 1684 |
| KFY@2004-01-02 | KFY | 0.157% | 14.9% | 1678 |
| GME@2004-01-02 | GME | -0.150% | -14.3% | 1493 |
| EDIT@2016-02-03 | EDIT | 0.134% | 12.7% | 831 |
| SGMS@2004-01-02 | SGMS | 0.127% | 12.0% | 1043 |
| DVA@2004-01-02 | DVA | 0.123% | 11.7% | 1685 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-02 | CEMP@2012-02-03 | CEMP | 0.02511 | -60.9% | -1.5284% | -14.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00751 | 168.1% | 1.2632% | 12.0% |  |
| 2020-10-14 | LCI@2004-01-02 | LCI | 0.19590 | -4.9% | -0.9515% | -9.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00770 | 95.1% | 0.7320% | 7.0% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00888 | 82.2% | 0.7302% | 6.9% |  |
| 2020-02-10 | PLAB@2004-01-02 | PLAB | 0.04749 | 14.7% | 0.6974% | 6.6% |  |
| 2018-02-01 | GES@2004-01-02 | GES | 0.03682 | -17.7% | -0.6535% | -6.2% |  |
| 2021-02-08 | LAKE@2004-01-02 | LAKE | 0.04672 | 13.4% | 0.6247% | 5.9% |  |
| 2014-07-14 | KNDI@2008-03-18 | KNDI | 0.02197 | 26.6% | 0.5851% | 5.6% |  |
| 2018-01-30 | SMG@2004-01-02 | SMG | 0.04121 | -14.2% | -0.5848% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.20 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **12,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
