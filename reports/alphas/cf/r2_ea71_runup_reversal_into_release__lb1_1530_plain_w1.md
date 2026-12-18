# r2_ea71_runup_reversal_into_release__lb1_1530_plain_w1

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(1), all reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.97 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.84 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 34% / 62% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -2.85 |
| annual return, net of 5 bps | 0.98% |
| daily turnover | 31.5% |
| cost-model cost a year | 21.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 5.12% / -0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.46.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 1.08 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.33 | 0.31 |
| residual Sharpe after momentum and reversal | 0.97 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.95 |
| rank IC x 100 | 0.08 | -0.07 |
| IC t-stat | 0.45 | -0.39 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.45 |
| Sharpe, gross, best-net half-life | 0.97 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.49 |
| best-net half-life | 2 | 20 |
| style R² | 0.04 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.97 | **0.97** | -0.05 | 0.16 | 0.02 |
| unsmoothed (h0) | 0.33 | 0.33 | -0.06 | 0.08 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.12 | 0.01 | 0.04 | 0.03 | 0.01 | -0.06 | -0.10 | -0.03 | -0.07 | -0.04 | -0.04 | -0.05 | -0.04 | 0.01 | 0.04 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.33 | -6.19% | 9.32% | 74.0% |
| 2 | 0.19 | 0.97 | 0.98% | 3.97% | 31.5% |
| 5 | -0.08 | 0.71 | -0.30% | 2.83% | 22.5% |
| 10 | -0.08 | 0.72 | -0.26% | 2.52% | 20.0% |
| 20 | 0.03 | 0.47 | 0.07% | 0.87% | 6.9% |
| 40 | -0.07 | 0.30 | -0.17% | 0.70% | 5.6% |
| 60 | -0.05 | 0.30 | -0.12% | 0.65% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.51 | 0.07 | -0.08 | 0.26 | 0.15 | 0.25 | -0.37 | -0.30 | 0.05 | -0.31 | -0.17 | -0.16 | -0.15 | 0.08 | 0.08 | 0.04 | 0.13 | -0.24 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.16 | 0.65 | -0.20 | 0.71 | -0.27 | 0.65 | -0.20 |
| 2023 | 0.29 | 1.24 | 0.50 | -0.00 | -0.95 | 1.24 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.97

- Top 1% of name-days: 74% of the gross P&L (34% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 3.96% against 5.11%).
- Against the market: long side 5.12% a year (Sharpe 1.05), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 6.70%, short -1.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 2.80% | 0.73 | 0.20 |
| mid | 3% | 0.16% | 0.06 | 0.21 |
| high | 42% | 2.15% | 0.80 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | 1.312% | 25.7% | 16 |
| SFBS@2014-05-14 | SFBS | -1.074% | -21.0% | 264 |
| ESTC@2018-10-05 | ESTC | -0.703% | -13.8% | 82 |
| FTCH@2018-09-21 | FTCH | 0.647% | 12.7% | 66 |
| PHR@2019-07-18 | PHR | 0.600% | 11.7% | 25 |
| USB@2004-01-02 | USB | 0.567% | 11.1% | 196 |
| S@2021-06-30 | S | 0.549% | 10.7% | 26 |
| NINE@2018-01-19 | NINE | 0.445% | 8.7% | 9 |
| ALLY@2014-04-10 | ALLY | 0.415% | 8.1% | 229 |
| SNAP@2017-03-02 | SNAP | 0.398% | 7.8% | 246 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.01137 | 259.7% | 2.9532% | 29.1% |  |
| 2022-12-01 | GIII@2004-01-02 | GIII | 0.02297 | -44.7% | -1.0259% | -10.1% |  |
| 2023-06-01 | PSTG@2015-10-07 | PSTG | -0.04495 | 19.1% | -0.8572% | -8.4% |  |
| 2023-01-18 | PNFP@2004-01-02 | PNFP | -0.09718 | -8.8% | 0.8510% | 8.4% |  |
| 2022-01-19 | BOKF@2004-01-02 | BOKF | -0.11749 | -7.1% | 0.8317% | 8.2% |  |
| 2022-10-18 | SFBS@2014-05-14 | SFBS | 0.05556 | -14.0% | -0.7792% | -7.7% |  |
| 2023-09-07 | DSW@2005-06-29 | DBI | 0.03464 | 22.0% | 0.7609% | 7.5% |  |
| 2022-10-18 | SI@2019-11-07 | SI | 0.03324 | -22.7% | -0.7550% | -7.4% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | -0.02597 | -27.9% | 0.7235% | 7.1% |  |
| 2023-09-01 | DELL@2018-12-28 | DELL | 0.03404 | 21.2% | 0.7232% | 7.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -82% of the gross P&L (24% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 3.90% against 3.25%).
- Against the market: long side 7.08% a year (Sharpe 0.95), short side -3.83% (Sharpe -0.46; positive = its names lagged the market); long share 218%. Raw: long 9.71%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.99% | -0.16 | 0.15 |
| mid | -16% | -0.52% | -0.10 | 0.15 |
| high | 147% | 4.77% | 0.86 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BMBL@2021-02-11 | BMBL | -2.137% | -65.8% | 9 |
| AI@2020-12-09 | AI | -1.340% | -41.2% | 18 |
| DOMO@2018-06-29 | DOMO | 1.322% | 40.7% | 13 |
| FTCH@2018-09-21 | FTCH | 1.273% | 39.2% | 12 |
| AMBA@2012-10-10 | AMBA | 1.239% | 38.1% | 10 |
| JWN@2004-01-02 | JWN | 1.198% | 36.9% | 19 |
| APAT@2004-01-02 | CLFD | -1.165% | -35.9% | 32 |
| VSCO@2021-08-03 | VSCO | -1.073% | -33.0% | 20 |
| CRMT@2004-01-02 | CRMT | 1.047% | 32.2% | 17 |
| SFBS@2014-05-14 | SFBS | -1.045% | -32.2% | 12 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-09 | BMBL@2021-02-11 | BMBL | -0.07197 | 41.9% | -3.0155% | -46.7% |  |
| 2023-09-07 | DSW@2005-06-29 | DBI | 0.13561 | 22.0% | 2.9787% | 46.1% |  |
| 2022-08-24 | FTCH@2018-09-21 | FTCH | 0.09836 | 21.3% | 2.0952% | 32.4% |  |
| 2022-09-01 | NTNX@2016-09-30 | NTNX | 0.06738 | 29.1% | 1.9630% | 30.4% |  |
| 2022-11-18 | APAT@2004-01-02 | CLFD | -0.06925 | 26.7% | -1.8504% | -28.6% |  |
| 2023-05-25 | GCO@2004-01-02 | GCO | 0.05405 | -32.2% | -1.7394% | -26.9% |  |
| 2023-08-30 | AMBA@2012-10-10 | AMBA | -0.08154 | -20.4% | 1.6613% | 25.7% |  |
| 2023-08-23 | FL@2004-01-02 | FL | -0.05672 | -28.3% | 1.6038% | 24.8% |  |
| 2023-12-06 | S@2021-06-30 | S | 0.09476 | 16.6% | 1.5731% | 24.4% |  |
| 2022-03-09 | MDB@2017-10-19 | MDB | 0.08449 | 18.6% | 1.5699% | 24.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.48 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **5,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
