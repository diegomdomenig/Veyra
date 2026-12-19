# r2_al23_rec_event_surge__flag1_own

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 1, else 0; own rate only: names without 12 months of base score 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 22% / 39% |
| rank IC (1 session ahead), mean | 0.0113 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0113 / 4.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.21 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.79 |
| Sharpe, net, traded one session later | 0.71 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 2.84% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 2.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 11% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.83 |
| residual Sharpe after momentum and reversal | 0.91 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.71 |
| rank IC x 100 | 1.13 | 0.46 |
| IC t-stat | 4.41 | 2.86 |
| P&L t-stat, gross, unsmoothed | 3.21 | 2.82 |
| Sharpe, gross, best-net half-life | 0.96 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 | 0.71 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.91** | 0.09 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.96 | 0.91 | 0.09 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.07 | 0.03 | -0.02 | -0.05 | 0.11 | -0.02 | 0.06 | -0.02 | -0.06 | -0.09 | -0.06 | -0.09 | 0.01 | 0.03 | 0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.79 | 0.96 | 2.84% | 0.43% | 3.4% |
| 2 | 0.78 | 0.94 | 2.80% | 0.38% | 3.0% |
| 5 | 0.77 | 0.92 | 2.79% | 0.36% | 2.8% |
| 10 | 0.73 | 0.88 | 2.67% | 0.34% | 2.7% |
| 20 | 0.65 | 0.80 | 2.33% | 0.31% | 2.5% |
| 40 | 0.48 | 0.62 | 1.64% | 0.29% | 2.3% |
| 60 | 0.35 | 0.49 | 1.15% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.13 | 1.10 | 1.09 | 1.10 | 1.10 | 1.06 | 1.04 | 1.02 | 1.04 | 1.06 | 1.06 | 1.07 | 1.02 | 1.01 | 0.98 | 0.96 | 0.94 | 0.95 | 0.96 | 0.96 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 1.83 | 1.32 | 1.06 | 1.32 | 1.06 | 1.32 | 1.06 |
| 2015 | 1.27 | 1.50 | 1.31 | 1.50 | 1.31 | 1.50 | 1.31 |
| 2016 | 1.11 | 1.31 | 1.07 | 1.31 | 1.07 | 1.31 | 1.07 |
| 2017 | 0.26 | -1.14 | -1.33 | -1.14 | -1.33 | -1.14 | -1.33 |
| 2018 | 1.27 | 1.75 | 1.52 | 1.75 | 1.52 | 1.75 | 1.52 |
| 2019 | 0.36 | 1.06 | 0.90 | 1.06 | 0.90 | 1.06 | 0.90 |
| 2020 | 1.25 | 1.94 | 1.74 | 1.94 | 1.74 | 1.94 | 1.74 |
| 2021 | 1.68 | 1.11 | 0.93 | 1.11 | 0.93 | 1.11 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 16% of the gross P&L (22% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 3.19% against 3.47%).
- Against the market: long side 1.46% a year (Sharpe 0.34), short side 2.02% (Sharpe 0.38; positive = its names lagged the market); long share 42%. Raw: long 6.87%, short -3.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.42% | 0.71 | 0.16 |
| mid | 37% | 1.28% | 0.58 | 0.21 |
| high | 22% | 0.76% | 0.33 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.418% | 12.1% | 1616 |
| ENDP@2004-01-02 | ENDP | 0.220% | 6.4% | 1445 |
| LCI@2004-01-02 | LCI | 0.205% | 5.9% | 1639 |
| MNK@2013-07-01 | MNK | 0.191% | 5.5% | 1302 |
| BSX@2004-01-02 | BSX | -0.176% | -5.1% | 2014 |
| AKN@2004-11-24 | AKRX | 0.171% | 4.9% | 1258 |
| HAE@2004-01-02 | HAE | 0.168% | 4.9% | 2014 |
| ABT@2004-01-02 | ABT | -0.164% | -4.7% | 2014 |
| GE@2004-01-02 | GE | 0.164% | 4.7% | 2014 |
| HTWR@2009-02-25 |  | 0.164% | 4.7% | 672 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03248 | -60.0% | 1.9488% | 5.6% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.03103 | -54.0% | 1.6756% | 4.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02966 | 46.8% | -1.3879% | -4.0% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.03182 | -35.2% | 1.1186% | 3.2% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02222 | -44.4% | 0.9873% | 2.9% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02901 | -33.3% | 0.9650% | 2.8% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.03745 | -23.8% | 0.8918% | 2.6% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.02367 | -36.7% | 0.8689% | 2.5% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.03614 | -22.9% | 0.8272% | 2.4% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.02449 | 32.9% | -0.8045% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.25 | 1.05 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **77,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
