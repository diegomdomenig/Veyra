# r2_fc34_tenq_news_composite__large

The main in the larger half by market cap (previous session); other names neutral.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 20% / 26% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 1.15 |
| IC t-stat (Newey-West, 10 lags) | 3.58 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 3.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.00% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.64 |
| residual Sharpe after momentum and reversal | 0.89 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.63 |
| rank IC x 100 | 0.14 | 0.15 |
| IC t-stat | 3.58 | 3.80 |
| P&L t-stat, gross, unsmoothed | 3.15 | 2.43 |
| Sharpe, gross, best-net half-life | 0.55 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.89** | -0.05 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.85 | 0.89 | -0.05 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | -0.10 | 0.01 | 0.01 | -0.06 | -0.12 | 0.05 | -0.20 | 0.00 | 0.10 | 0.06 | 0.10 | 0.08 | -0.05 | 0.06 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.85 | -1.56% | 3.72% | 29.5% |
| 2 | -0.34 | 0.67 | -0.82% | 2.20% | 17.5% |
| 5 | -0.35 | 0.54 | -0.62% | 1.34% | 10.6% |
| 10 | -0.15 | 0.62 | -0.21% | 0.82% | 6.5% |
| 20 | -0.01 | 0.58 | -0.01% | 0.53% | 4.2% |
| 40 | 0.07 | 0.55 | 0.10% | 0.40% | 3.2% |
| 60 | 0.06 | 0.49 | 0.08% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.09 | 0.09 | 0.08 | 0.07 | 0.09 | 0.06 | 0.06 | 0.05 | 0.07 | 0.05 | 0.04 | 0.07 | 0.04 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.23 | -1.08 | 0.23 | -1.08 | 1.15 | 0.78 |
| 2013 | 0.16 | 1.37 | -0.35 | 1.37 | -0.35 | 0.27 | -0.38 |
| 2014 | 0.22 | 0.64 | -1.01 | 0.64 | -1.01 | 2.06 | 1.46 |
| 2015 | 0.20 | 1.41 | -0.18 | 1.41 | -0.18 | 1.91 | 1.37 |
| 2016 | 0.32 | 1.15 | -0.39 | 1.15 | -0.39 | -0.43 | -0.96 |
| 2017 | 0.13 | 1.41 | -0.42 | 1.41 | -0.42 | 0.20 | -0.35 |
| 2018 | 0.20 | 0.77 | -0.67 | 0.77 | -0.67 | 2.12 | 1.61 |
| 2019 | 0.15 | 2.33 | 0.87 | 2.33 | 0.87 | -0.43 | -0.96 |
| 2020 | 0.11 | 0.78 | -0.21 | 0.78 | -0.21 | -1.71 | -2.08 |
| 2021 | -0.12 | -0.93 | -2.20 | -0.93 | -2.20 | 1.53 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 16% of the gross P&L (20% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.35% against 2.39%).
- Against the market: long side -0.04% a year (Sharpe -0.01), short side 2.44% (Sharpe 0.70; positive = its names lagged the market); long share -2%. Raw: long 7.36%, short -4.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.14% | 0.36 | 0.02 |
| mid | 24% | 0.58% | 0.36 | 0.25 |
| high | 70% | 1.66% | 0.64 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JBL@2004-01-02 | JBL | 0.379% | 15.9% | 626 |
| MU@2004-01-02 | MU | -0.285% | -11.9% | 696 |
| OLLI@2015-07-16 | OLLI | 0.272% | 11.4% | 276 |
| RPM@2004-01-02 | RPM | 0.215% | 9.0% | 589 |
| GIS@2004-01-02 | GIS | 0.184% | 7.7% | 690 |
| HELE@2004-01-02 | HELE | -0.183% | -7.6% | 255 |
| RHAT@2004-01-02 |  | 0.168% | 7.0% | 481 |
| VEEV@2013-10-16 | VEEV | 0.168% | 7.0% | 498 |
| CIEN@2004-01-02 | CIEN | -0.161% | -6.8% | 205 |
| MDB@2017-10-19 | MDB | -0.147% | -6.2% | 175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-15 | MU@2004-01-02 | MU | -0.09123 | -7.8% | 0.7135% | 3.0% |  |
| 2020-04-06 | TJX@2004-01-02 | TJX | -0.05122 | 12.6% | -0.6440% | -2.7% |  |
| 2020-04-22 | LTD@2004-01-02 | LB | 0.03967 | -15.5% | -0.6152% | -2.6% |  |
| 2021-02-01 | CREE@2004-01-02 | CREE | -0.04522 | 12.9% | -0.5842% | -2.4% |  |
| 2020-04-01 | GPS@2004-01-02 | GPS | 0.03527 | -16.3% | -0.5761% | -2.4% |  |
| 2016-07-06 | VRX@2004-01-02 | VRX | -0.03661 | 15.6% | -0.5707% | -2.4% |  |
| 2020-04-06 | SPLK@2012-04-19 | SPLK | -0.03557 | 15.9% | -0.5663% | -2.4% |  |
| 2014-10-10 | RHAT@2004-01-02 | RHT | -0.12857 | -4.4% | 0.5648% | 2.4% |  |
| 2016-01-29 | MU@2004-01-02 | MU | -0.04755 | 11.6% | -0.5508% | -2.3% |  |
| 2015-06-10 | KMRT@2004-01-02 | SHLD | 0.02791 | -19.4% | -0.5405% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.15 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **82,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
