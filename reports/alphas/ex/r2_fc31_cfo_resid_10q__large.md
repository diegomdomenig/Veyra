# r2_fc31_cfo_resid_10q__large

The main in the larger half by market cap (previous session); other names neutral.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.07** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.08 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 22% / 9% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.60 |
| IC t-stat (Newey-West, 10 lags) | 4.73 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 3.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.35% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.07 | 0.76 |
| residual Sharpe after momentum and reversal | 1.08 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.77 |
| rank IC x 100 | 0.19 | 0.16 |
| IC t-stat | 4.73 | 3.77 |
| P&L t-stat, gross, unsmoothed | 3.33 | 2.48 |
| Sharpe, gross, best-net half-life | 0.69 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.07 | **1.08** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.07 | 1.08 | 0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | -0.02 | -0.02 | 0.03 | -0.12 | 0.19 | -0.02 | 0.00 | 0.07 | -0.02 | -0.08 | 0.03 | -0.06 | 0.09 | 0.08 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 1.07 | -1.10% | 3.79% | 30.1% |
| 2 | -0.57 | 0.50 | -1.30% | 2.19% | 17.4% |
| 5 | -0.53 | 0.49 | -0.82% | 1.34% | 10.7% |
| 10 | -0.19 | 0.70 | -0.23% | 0.84% | 6.7% |
| 20 | -0.02 | 0.66 | -0.02% | 0.56% | 4.5% |
| 40 | 0.13 | 0.70 | 0.16% | 0.44% | 3.5% |
| 60 | 0.18 | 0.69 | 0.22% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.13 | 0.13 | 0.11 | 0.12 | 0.12 | 0.11 | 0.08 | 0.08 | 0.10 | 0.04 | 0.04 | 0.04 | 0.03 | 0.06 | 0.07 | 0.05 | 0.09 | 0.12 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.50 | 0.19 | 1.50 | 0.19 | 2.06 | 1.64 |
| 2013 | 0.16 | 0.49 | -1.38 | 0.49 | -1.38 | -0.09 | -0.72 |
| 2014 | 0.16 | 1.23 | -0.32 | 1.23 | -0.32 | 2.15 | 1.53 |
| 2015 | 0.17 | 0.70 | -1.11 | 0.70 | -1.11 | 1.27 | 0.67 |
| 2016 | 0.19 | 1.94 | 0.37 | 1.94 | 0.37 | -0.49 | -1.14 |
| 2017 | 0.26 | 2.77 | 1.18 | 2.77 | 1.18 | -0.06 | -0.62 |
| 2018 | 0.39 | 1.54 | 0.07 | 1.54 | 0.07 | 2.96 | 2.42 |
| 2019 | 0.04 | -0.26 | -1.75 | -0.26 | -1.75 | -1.71 | -2.32 |
| 2020 | 0.13 | 1.30 | 0.21 | 1.30 | 0.21 | -1.14 | -1.53 |
| 2021 | 0.14 | -0.45 | -1.85 | -0.45 | -1.85 | 2.32 | 1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.07

- Top 1% of name-days: 49% of the gross P&L (22% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.95% against 2.93%).
- Against the market: long side -0.21% a year (Sharpe -0.06), short side 3.14% (Sharpe 0.92; positive = its names lagged the market); long share -7%. Raw: long 6.90%, short -3.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.01% | -0.04 | 0.02 |
| mid | 7% | 0.21% | 0.13 | 0.27 |
| high | 93% | 2.73% | 1.07 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GWRE@2012-01-25 | GWRE | 0.196% | 6.7% | 611 |
| MU@2004-01-02 | MU | -0.184% | -6.3% | 737 |
| PSTG@2015-10-07 | PSTG | -0.168% | -5.7% | 319 |
| SPLK@2012-04-19 | SPLK | -0.160% | -5.5% | 619 |
| LTD@2004-01-02 | LB | 0.158% | 5.4% | 750 |
| RPM@2004-01-02 | RPM | 0.153% | 5.2% | 622 |
| ACN@2004-01-02 | ACN | -0.149% | -5.1% | 767 |
| OLLI@2015-07-16 | OLLI | 0.147% | 5.0% | 276 |
| KMRT@2004-01-02 | SHLD | 0.139% | 4.7% | 267 |
| HAIN@2004-01-02 | HAIN | 0.136% | 4.7% | 400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.09052 | 12.2% | 1.1081% | 3.8% |  |
| 2016-01-15 | MU@2004-01-02 | MU | -0.11082 | -7.8% | 0.8667% | 3.0% |  |
| 2020-04-06 | SPLK@2012-04-19 | SPLK | -0.04926 | 15.9% | -0.7842% | -2.7% |  |
| 2021-01-28 | LW@2016-11-10 | LW | -0.13880 | 4.8% | -0.6677% | -2.3% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | 0.05053 | -13.0% | -0.6549% | -2.2% |  |
| 2021-07-20 | KMX@2004-01-02 | KMX | -0.14399 | 4.5% | -0.6530% | -2.2% |  |
| 2015-10-07 | ADBE@2004-01-02 | ADBE | 0.11630 | -5.3% | -0.6146% | -2.1% |  |
| 2020-04-01 | SPLK@2012-04-19 | SPLK | -0.04503 | -13.1% | 0.5900% | 2.0% |  |
| 2016-01-20 | MU@2004-01-02 | MU | -0.08475 | -6.9% | 0.5886% | 2.0% |  |
| 2018-10-10 | GWRE@2012-01-25 | GWRE | -0.11902 | -4.8% | 0.5771% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.14 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **74,153**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
