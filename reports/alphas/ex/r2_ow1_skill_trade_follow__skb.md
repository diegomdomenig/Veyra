# r2_ow1_skill_trade_follow__skb

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); book skill SKB (value-weighted book return) instead of trade skill.

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 18% / 18% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / -0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.43 |
| residual Sharpe after momentum and reversal | 0.34 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.32 |
| rank IC x 100 | 0.08 | 0.01 |
| IC t-stat | 1.57 | 0.16 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.34 |
| Sharpe, gross, best-net half-life | 0.30 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.08 |
| best-net half-life | 5 | 40 |
| style R² | 0.06 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.34** | 0.07 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.42 | 0.34 | 0.07 | 0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.00 | 0.06 | -0.01 | -0.01 | -0.03 | 0.19 | -0.04 | 0.02 | 0.04 | -0.11 | -0.05 | -0.08 | -0.01 | 0.08 | 0.06 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.42 | -0.45% | 0.89% | 7.1% |
| 2 | -0.21 | 0.35 | -0.34% | 0.65% | 5.2% |
| 5 | -0.20 | 0.30 | -0.33% | 0.56% | 4.5% |
| 10 | -0.22 | 0.24 | -0.37% | 0.50% | 4.0% |
| 20 | -0.25 | 0.17 | -0.42% | 0.45% | 3.6% |
| 40 | -0.26 | 0.13 | -0.44% | 0.40% | 3.2% |
| 60 | -0.26 | 0.10 | -0.46% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.07 | 0.06 | 0.06 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.93 | 0.06 | 0.93 | 0.06 | 0.39 | -0.22 |
| 2013 | -0.11 | -0.45 | -1.30 | -0.45 | -1.30 | -0.60 | -1.17 |
| 2014 | 0.07 | 2.85 | 2.00 | 2.85 | 2.00 | 2.94 | 2.30 |
| 2015 | 0.01 | -0.32 | -1.17 | -0.32 | -1.17 | -0.47 | -1.06 |
| 2016 | -0.13 | -2.14 | -2.90 | -2.14 | -2.90 | -1.96 | -2.52 |
| 2017 | 0.01 | 0.02 | -0.80 | 0.02 | -0.80 | 0.02 | -0.57 |
| 2018 | 0.30 | 1.99 | 1.23 | 1.99 | 1.23 | 1.95 | 1.38 |
| 2019 | 0.06 | -0.91 | -1.59 | -0.91 | -1.59 | -0.74 | -1.21 |
| 2020 | 0.23 | 0.41 | -0.08 | 0.41 | -0.08 | 0.69 | 0.34 |
| 2021 | 0.36 | 1.96 | 1.37 | 1.96 | 1.37 | 0.94 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 85% of the gross P&L (18% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.53% against 0.69%).
- Against the market: long side 0.62% a year (Sharpe 0.35), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 92%. Raw: long 8.47%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.27% | 0.25 | 0.34 |
| mid | 117% | 0.81% | 0.78 | 0.37 |
| high | -57% | -0.40% | -0.49 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.118% | -17.1% | 2285 |
| AG@2010-12-15 | AG | 0.055% | 7.9% | 2245 |
| DNJR@2018-03-20 | BTBT | 0.052% | 7.5% | 190 |
| RUBI@2014-04-02 | MGNI | 0.052% | 7.4% | 944 |
| GLNG@2004-01-02 | GLNG | -0.051% | -7.4% | 2517 |
| ITMN@2004-01-02 |  | 0.051% | 7.4% | 691 |
| KPTI@2013-11-06 | KPTI | -0.051% | -7.3% | 1699 |
| P@2011-06-15 |  | 0.046% | 6.7% | 1635 |
| IMMU@2004-01-02 |  | 0.045% | 6.5% | 926 |
| ERI@2014-09-22 | CZR | 0.043% | 6.3% | 1177 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00148 | 230.9% | 0.3416% | 4.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00249 | 134.8% | -0.3357% | -4.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00213 | 145.0% | 0.3081% | 4.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00251 | 109.7% | 0.2754% | 4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00157 | 170.8% | 0.2676% | 3.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00260 | 92.5% | -0.2400% | -3.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00248 | 92.7% | -0.2296% | -3.3% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00240 | -91.8% | -0.2201% | -3.2% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00219 | 99.8% | 0.2184% | 3.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00205 | 103.9% | -0.2128% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.13 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **16,564**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
