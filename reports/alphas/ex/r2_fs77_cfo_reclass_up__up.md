# r2_fs77_cfo_reclass_up__up

Upward leg only: -rc for upward recasts, other names 0.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.91 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 43% / -20% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0038 / -0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 2.29% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 2.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 1.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.92 | 0.99 |
| residual Sharpe after momentum and reversal | 0.91 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.96 |
| rank IC x 100 | -0.03 | 0.13 |
| IC t-stat | -0.16 | 0.96 |
| P&L t-stat, gross, unsmoothed | 3.03 | 3.24 |
| Sharpe, gross, best-net half-life | 0.95 | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.86 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.91** | 0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.92 | 0.88 | 0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | 0.01 | -0.04 | 0.07 | 0.02 | 0.04 | -0.00 | 0.07 | 0.06 | -0.03 | -0.00 | 0.02 | -0.05 | -0.02 | 0.02 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.71 | 0.92 | 2.13% | 0.40% | 3.2% |
| 2 | 0.76 | 0.95 | 2.29% | 0.34% | 2.7% |
| 5 | 0.76 | 0.94 | 2.28% | 0.32% | 2.6% |
| 10 | 0.72 | 0.90 | 2.16% | 0.31% | 2.5% |
| 20 | 0.70 | 0.88 | 2.07% | 0.31% | 2.4% |
| 40 | 0.58 | 0.76 | 1.69% | 0.30% | 2.4% |
| 60 | 0.49 | 0.67 | 1.40% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.03 | -0.05 | -0.02 | 0.01 | -0.01 | 0.03 | 0.02 | 0.05 | 0.06 | 0.06 | 0.05 | 0.05 | 0.06 | 0.04 | 0.04 | 0.03 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.24 | 0.02 | 0.28 | 0.03 | 0.24 | 0.02 |
| 2013 | 0.07 | 3.66 | 3.42 | 3.56 | 3.29 | 3.66 | 3.42 |
| 2014 | -0.42 | 0.78 | 0.52 | 0.86 | 0.57 | 0.78 | 0.52 |
| 2015 | -0.20 | 0.92 | 0.70 | 0.91 | 0.66 | 0.92 | 0.70 |
| 2016 | 0.24 | 0.56 | 0.31 | 0.60 | 0.33 | 0.56 | 0.31 |
| 2017 | 1.45 | 0.01 | -0.33 | 0.02 | -0.36 | 0.01 | -0.33 |
| 2018 | 0.58 | -0.15 | -0.39 | 0.13 | -0.14 | -0.15 | -0.39 |
| 2019 | -0.40 | 0.49 | 0.39 | 0.36 | 0.25 | 0.49 | 0.39 |
| 2020 | -0.54 | 0.46 | 0.31 | 0.40 | 0.24 | 0.46 | 0.31 |
| 2021 | -1.17 | 2.68 | 2.50 | 2.44 | 2.24 | 2.68 | 2.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: -72% of the gross P&L (43% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.64% against 2.86%).
- Against the market: long side 0.18% a year (Sharpe 0.12), short side 2.70% (Sharpe 0.83; positive = its names lagged the market); long share 6%. Raw: long 8.22%, short -5.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 2.24% | 1.03 | 0.28 |
| mid | 19% | 0.54% | 0.28 | 0.29 |
| high | 3% | 0.08% | 0.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.438% | -15.3% | 1072 |
| PZZA@2004-01-02 | PZZA | -0.398% | -13.9% | 2289 |
| UNT@2004-01-02 | UNT | 0.322% | 11.3% | 1701 |
| CATS@2017-04-26 | OTRK | 0.273% | 9.6% | 315 |
| BCEI@2011-12-15 |  | 0.241% | 8.4% | 1292 |
| VC@2011-01-10 | VC | -0.209% | -7.3% | 1749 |
| LC@2014-12-11 | LC | 0.202% | 7.1% | 819 |
| TTD@2016-09-21 | TTD | -0.200% | -7.0% | 842 |
| CURO@2017-12-07 | CURO | -0.195% | -6.8% | 169 |
| ENSG@2007-11-09 | ENSG | -0.183% | -6.4% | 2256 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03816 | -33.7% | 1.2863% | 4.5% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02894 | -37.4% | 1.0824% | 3.8% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02736 | 38.8% | -1.0604% | -3.7% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02606 | -39.7% | 1.0336% | 3.6% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02221 | 46.3% | -1.0293% | -3.6% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02143 | -44.5% | 0.9540% | 3.3% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03797 | -23.2% | 0.8821% | 3.1% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02813 | -31.0% | 0.8731% | 3.1% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.04411 | -19.4% | 0.8579% | 3.0% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.02660 | 28.0% | -0.7455% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: -80% of the gross P&L (44% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.55% against 2.76%).
- Against the market: long side 0.14% a year (Sharpe 0.09), short side 2.63% (Sharpe 0.81; positive = its names lagged the market); long share 5%. Raw: long 8.16%, short -5.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 2.23% | 1.03 | 0.28 |
| mid | 18% | 0.51% | 0.26 | 0.29 |
| high | 1% | 0.02% | 0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.429% | -15.6% | 1068 |
| PZZA@2004-01-02 | PZZA | -0.406% | -14.7% | 2285 |
| UNT@2004-01-02 | UNT | 0.313% | 11.3% | 1697 |
| CATS@2017-04-26 | OTRK | 0.277% | 10.0% | 315 |
| BCEI@2011-12-15 |  | 0.233% | 8.4% | 1292 |
| LC@2014-12-11 | LC | 0.223% | 8.1% | 819 |
| TTD@2016-09-21 | TTD | -0.218% | -7.9% | 838 |
| VC@2011-01-10 | VC | -0.212% | -7.7% | 1745 |
| CURO@2017-12-07 | CURO | -0.188% | -6.8% | 169 |
| ENSG@2007-11-09 | ENSG | -0.184% | -6.7% | 2252 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.03550 | -33.7% | 1.1966% | 4.3% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02888 | -37.4% | 1.0802% | 3.9% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02728 | 38.8% | -1.0574% | -3.8% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02609 | -39.7% | 1.0348% | 3.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02225 | 46.3% | -1.0311% | -3.7% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02145 | -44.5% | 0.9550% | 3.5% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02803 | -31.0% | 0.8699% | 3.2% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.04412 | -19.4% | 0.8581% | 3.1% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03557 | -23.2% | 0.8262% | 3.0% |  |
| 2020-11-06 | TTD@2016-09-21 | TTD | -0.02877 | 26.6% | -0.7647% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.13 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **32,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
