# r2_pa50_share_class_z__m126

PA50 with the mean and sd of the ratio over 126 sessions.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 10% / 158% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0144 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.70 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -2.28% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.10% / -0.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.33.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | 0.13 |
| residual Sharpe after momentum and reversal | 0.19 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.13 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 0.70 | 0.42 |
| Sharpe, gross, best-net half-life | -0.15 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.07 |
| best-net half-life | 40 | 0 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.19** | 0.05 | 0.05 | 0.00 |
| unsmoothed (h0) | 0.22 | 0.19 | 0.05 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.03 | 0.00 | 0.05 | -0.02 | 0.02 | 0.08 | -0.06 | 0.06 | 0.02 | 0.02 | 0.02 | 0.01 | -0.00 | 0.04 | 0.02 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.22 | -2.90% | 4.84% | 38.4% |
| 2 | -0.30 | -0.10 | -3.01% | 1.75% | 13.9% |
| 5 | -0.36 | -0.23 | -3.63% | 1.06% | 8.4% |
| 10 | -0.34 | -0.24 | -3.43% | 0.76% | 6.0% |
| 20 | -0.30 | -0.22 | -3.08% | 0.58% | 4.6% |
| 40 | -0.22 | -0.15 | -2.28% | 0.47% | 3.7% |
| 60 | -0.25 | -0.18 | -2.59% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | -0.13 | -0.67 | -0.13 | -0.67 | -0.56 | -0.64 |
| 2013 | nan | -0.24 | -0.82 | -0.24 | -0.82 | 0.64 | 0.57 |
| 2014 | nan | -0.03 | -0.65 | -0.03 | -0.65 | -0.60 | -0.68 |
| 2015 | nan | -0.29 | -0.79 | -0.29 | -0.79 | -1.41 | -1.50 |
| 2016 | nan | -1.16 | -1.69 | -1.16 | -1.69 | -1.04 | -1.11 |
| 2017 | nan | 1.15 | 0.43 | 1.15 | 0.43 | 0.31 | 0.24 |
| 2018 | nan | 1.33 | 0.81 | 1.33 | 0.81 | 0.22 | 0.14 |
| 2019 | nan | 0.97 | 0.43 | 0.97 | 0.43 | 0.75 | 0.67 |
| 2020 | nan | 0.69 | 0.29 | 0.69 | 0.29 | -0.10 | -0.16 |
| 2021 | nan | -0.37 | -0.69 | -0.37 | -0.69 | 0.16 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: 101% of the gross P&L (10% of the absolute contributions); top 10 names: 158%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 2.21% against 2.19%).
- Against the market: long side 0.05% a year (Sharpe 0.01), short side 2.12% (Sharpe 0.28; positive = its names lagged the market); long share 2%. Raw: long 7.95%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.21% | 0.05 | 0.07 |
| mid | 18% | 0.38% | 0.07 | 0.23 |
| high | 73% | 1.60% | 0.18 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 1.213% | 55.4% | 1365 |
| DISCA@2005-07-21 | DISCA | -1.125% | -51.4% | 2427 |
| LILAK@2015-07-02 | LILAK | 1.035% | 47.3% | 1238 |
| LBTYA@2004-06-08 | LBTYA | 0.980% | 44.8% | 693 |
| BRK.B@2004-01-02 | BRK.B | 0.872% | 39.8% | 2517 |
| LMC.B@2004-01-02 |  | 0.498% | 22.8% | 225 |
| CMCSA@2004-01-02 | CMCSA | -0.498% | -22.7% | 995 |
| NWS.A@2004-11-12 |  | 0.418% | 19.1% | 1809 |
| GOOGL@2014-04-03 | GOOGL | 0.409% | 18.7% | 1534 |
| VIA.B@2006-01-03 | VIAB | -0.335% | -15.3% | 407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.17613 | -26.9% | -4.7340% | -21.7% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.12402 | 31.7% | -3.9268% | -18.0% |  |
| 2018-11-07 | Z@2011-07-20 | Z | 0.12664 | -26.9% | -3.4098% | -15.6% |  |
| 2015-07-17 | GOOGL@2014-04-03 | GOOGL | -0.19617 | 16.3% | -3.1894% | -14.6% |  |
| 2021-11-03 | Z@2011-07-20 | Z | -0.12043 | -24.9% | 3.0010% | 13.7% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.11075 | 26.4% | 2.9206% | 13.4% |  |
| 2014-11-04 | DISCA@2005-07-21 | DISCA | 0.42662 | -6.6% | -2.8226% | -12.9% |  |
| 2017-07-31 | DISCA@2005-07-21 | DISCA | -0.33626 | -8.2% | 2.7604% | 12.6% |  |
| 2020-03-16 | HEI@2004-01-02 | HEI | 0.15766 | -16.4% | -2.5822% | -11.8% |  |
| 2020-02-11 | UAA@2016-12-07 | UAA | -0.13680 | -18.9% | 2.5822% | 11.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,289**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
