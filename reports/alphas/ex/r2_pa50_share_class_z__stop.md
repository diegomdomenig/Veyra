# r2_pa50_share_class_z__stop

PA50 with the pair dropped for 21 sessions after its |z| exceeds 4 (the shared pair stop).

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 11% / 111% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0128 / 1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -3.58 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 49.8% |
| cost-model cost a year | 46.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 4.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.39.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | -0.07 |
| residual Sharpe after momentum and reversal | 0.48 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | -0.07 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 1.63 | -0.22 |
| Sharpe, gross, best-net half-life | 0.50 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.29 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.48** | 0.03 | 0.05 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.48 | 0.03 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | 0.02 | -0.01 | 0.00 | 0.08 | 0.03 | -0.04 | 0.04 | -0.03 | 0.01 | -0.00 | -0.00 | -0.01 | 0.00 | 0.02 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.50 | -1.19% | 6.28% | 49.8% |
| 2 | -0.26 | 0.00 | -2.65% | 2.42% | 19.2% |
| 5 | -0.40 | -0.23 | -4.14% | 1.52% | 12.1% |
| 10 | -0.33 | -0.19 | -3.31% | 1.13% | 9.0% |
| 20 | -0.29 | -0.19 | -3.04% | 0.77% | 6.1% |
| 40 | -0.17 | -0.09 | -1.81% | 0.62% | 5.0% |
| 60 | -0.19 | -0.12 | -2.07% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.13 | -0.62 | 0.13 | -0.62 | 0.13 | -0.62 |
| 2013 | nan | -0.27 | -1.01 | -0.27 | -1.01 | -0.27 | -1.01 |
| 2014 | nan | -0.29 | -1.10 | -0.29 | -1.10 | -0.29 | -1.10 |
| 2015 | nan | -0.19 | -0.85 | -0.19 | -0.85 | -0.19 | -0.85 |
| 2016 | nan | -0.61 | -1.35 | -0.61 | -1.35 | -0.61 | -1.35 |
| 2017 | nan | 1.62 | 0.79 | 1.62 | 0.79 | 1.62 | 0.79 |
| 2018 | nan | 1.60 | 1.06 | 1.60 | 1.06 | 1.60 | 1.06 |
| 2019 | nan | 1.27 | 0.66 | 1.27 | 0.66 | 1.27 | 0.66 |
| 2020 | nan | 0.93 | 0.51 | 0.93 | 0.51 | 0.93 | 0.51 |
| 2021 | nan | 0.07 | -0.38 | 0.07 | -0.38 | 0.07 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 80% of the gross P&L (11% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 5.37% against 5.34%).
- Against the market: long side 0.95% a year (Sharpe 0.11), short side 4.42% (Sharpe 0.55; positive = its names lagged the market); long share 18%. Raw: long 8.82%, short -3.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.78% | 0.37 | 0.07 |
| mid | 46% | 2.47% | 0.45 | 0.24 |
| high | 20% | 1.09% | 0.12 | 0.69 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 1.876% | 35.1% | 1322 |
| NWS.A@2004-11-12 |  | 1.117% | 20.9% | 1809 |
| LILAK@2015-07-02 | LILAK | 1.102% | 20.6% | 1194 |
| LBTYK@2005-09-07 | LBTYK | -1.059% | -19.8% | 1728 |
| LGF@2004-01-02 | LGF.A | 0.828% | 15.5% | 985 |
| NYLD@2013-07-17 | CWEN | 0.814% | 15.2% | 756 |
| DISCA@2005-07-21 | DISCA | -0.748% | -14.0% | 2321 |
| BRK.B@2004-01-02 | BRK.B | 0.688% | 12.9% | 2187 |
| UAA@2016-12-07 | UAA | 0.678% | 12.7% | 1006 |
| LBRDK@2014-11-05 | LBRDK | 0.650% | 12.2% | 1427 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | Z@2011-07-20 | Z | 0.21827 | -26.9% | -5.8769% | -11.0% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.15699 | 31.7% | -4.9709% | -9.3% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.15899 | -26.9% | -4.2732% | -8.0% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.15759 | 26.4% | 4.1555% | 7.8% |  |
| 2020-04-06 | LEN@2004-01-02 | LEN | -0.22299 | 17.5% | -3.8936% | -7.3% |  |
| 2020-03-27 | NYLD@2013-07-17 | CWEN | -0.50000 | -7.0% | 3.4849% | 6.5% |  |
| 2021-11-05 | LGF@2004-01-02 | LGF.A | -0.15727 | 22.1% | -3.4697% | -6.5% |  |
| 2020-03-20 | UAA@2016-12-07 | UAA | -0.35075 | -9.8% | 3.4455% | 6.5% |  |
| 2020-03-26 | NYLD@2013-07-17 | CWEN | -0.35210 | 9.4% | -3.3134% | -6.2% |  |
| 2020-03-20 | NYLD@2013-07-17 | CWEN | 0.50000 | 6.6% | 3.3134% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,387**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
