# r2_fs29_cover_vs_bs_gap__surp

-X over the std of the firm's X in its previous 8 filings (at least 4, std floored at 0.2%, clipped to +-5): the surprise version, held 42 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 208% / 15% / 64% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.99% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.20 |
| residual Sharpe after momentum and reversal | 0.37 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.37 |
| rank IC x 100 | -0.04 | 0.00 |
| IC t-stat | -0.70 | 0.01 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.58 |
| Sharpe, gross, best-net half-life | 0.02 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.24 |
| best-net half-life | 20 | 40 |
| style R² | 0.39 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.37** | -0.18 | 0.01 | 0.15 |
| unsmoothed (h0) | 0.22 | 0.37 | -0.18 | 0.01 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.05 | -0.28 | 0.03 | 0.02 | -0.13 | -0.49 | 0.01 | -0.35 | 0.03 | 0.33 | 0.35 | 0.37 | 0.30 | -0.31 | 0.39 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.22 | -1.70% | 1.93% | 15.3% |
| 2 | -0.59 | 0.14 | -1.20% | 1.23% | 9.8% |
| 5 | -0.46 | 0.12 | -0.85% | 0.82% | 6.5% |
| 10 | -0.39 | 0.07 | -0.70% | 0.57% | 4.5% |
| 20 | -0.35 | 0.02 | -0.64% | 0.44% | 3.5% |
| 40 | -0.35 | -0.04 | -0.69% | 0.36% | 2.9% |
| 60 | -0.38 | -0.09 | -0.78% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.03 | -0.06 | -0.07 | -0.07 | -0.05 | -0.06 | -0.04 | -0.05 | -0.02 | -0.04 | -0.04 | -0.04 | -0.03 | -0.02 | -0.03 | -0.02 | -0.05 | -0.05 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.68 | -0.46 | 0.68 | -0.46 | 0.43 | 0.01 |
| 2013 | 0.06 | 0.19 | -0.96 | 0.19 | -0.96 | -0.01 | -0.52 |
| 2014 | -0.13 | -0.92 | -1.99 | -0.92 | -1.99 | -0.47 | -0.86 |
| 2015 | -0.21 | 0.60 | -0.21 | 0.60 | -0.21 | -0.66 | -1.00 |
| 2016 | 0.15 | 0.82 | -0.22 | 0.82 | -0.22 | 1.45 | 1.07 |
| 2017 | -0.14 | -0.57 | -1.88 | -0.57 | -1.88 | -1.13 | -1.57 |
| 2018 | 0.06 | 0.26 | -0.83 | 0.26 | -0.83 | -0.25 | -0.66 |
| 2019 | -0.13 | 0.28 | -0.75 | 0.28 | -0.75 | 0.29 | -0.07 |
| 2020 | -0.34 | -0.41 | -1.24 | -0.41 | -1.24 | -0.80 | -1.08 |
| 2021 | 0.34 | 1.00 | 0.17 | 1.00 | 0.17 | 1.51 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 208% of the gross P&L (15% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.71% against 0.48%).
- Against the market: long side 1.29% a year (Sharpe 0.79), short side -0.82% (Sharpe -0.41; positive = its names lagged the market); long share 276%. Raw: long 9.16%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.33% | 0.26 | 0.33 |
| mid | -18% | -0.09% | -0.06 | 0.34 |
| high | 49% | 0.23% | 0.19 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.155% | -32.3% | 1493 |
| LE@2014-04-07 | LE | 0.109% | 22.7% | 1055 |
| AVAV@2007-01-23 | AVAV | 0.100% | 20.8% | 1664 |
| PLCE@2004-01-02 | PLCE | 0.092% | 19.2% | 1649 |
| LAKE@2004-01-02 | LAKE | 0.092% | 19.1% | 258 |
| BLI@2004-01-02 | BIG | -0.090% | -18.7% | 1680 |
| FLEX@2004-01-02 | FLEX | 0.085% | 17.7% | 1677 |
| QSII@2004-01-02 | NXGN | 0.075% | 15.5% | 1681 |
| PAY@2005-04-29 | PAY | -0.072% | -14.9% | 1131 |
| RH@2012-11-02 | RH | 0.071% | 14.9% | 1356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00706 | 134.8% | -0.9513% | -19.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00268 | 281.1% | -0.7544% | -15.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00330 | 199.7% | 0.6585% | 13.7% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01372 | 42.6% | -0.5844% | -12.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00828 | 67.9% | -0.5621% | -11.7% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.01822 | -30.2% | 0.5502% | 11.5% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01208 | 45.4% | -0.5481% | -11.4% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00739 | 72.5% | -0.5359% | -11.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00560 | 92.7% | -0.5195% | -10.8% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.00801 | 57.2% | 0.4581% | 9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.08 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **9,914**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
