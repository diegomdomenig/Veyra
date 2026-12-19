# r2_pa50_share_class_z__ewm20

PA50 against an exponentially weighted mean of the ratio (half-life 20 sessions), over the 63-session sd of the deviation.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 10% / 102% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0139 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -2.29% |
| daily turnover | 4.7% |
| cost-model cost a year | 2.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.27% / -0.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.29.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.15 |
| residual Sharpe after momentum and reversal | 0.35 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.15 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 1.21 | 0.48 |
| Sharpe, gross, best-net half-life | -0.13 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.11 |
| best-net half-life | 40 | 0 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.35** | 0.03 | 0.07 | 0.00 |
| unsmoothed (h0) | 0.38 | 0.35 | 0.03 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | 0.01 | 0.03 | -0.01 | 0.03 | 0.06 | -0.07 | 0.05 | -0.00 | 0.03 | 0.03 | 0.01 | 0.00 | 0.04 | 0.02 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.38 | -2.95% | 6.55% | 52.0% |
| 2 | -0.33 | -0.07 | -3.43% | 2.47% | 19.6% |
| 5 | -0.41 | -0.24 | -4.27% | 1.50% | 11.9% |
| 10 | -0.36 | -0.24 | -3.81% | 1.06% | 8.4% |
| 20 | -0.32 | -0.23 | -3.55% | 0.77% | 6.1% |
| 40 | -0.21 | -0.13 | -2.29% | 0.60% | 4.7% |
| 60 | -0.25 | -0.18 | -2.78% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.17 | -0.60 | 0.17 | -0.60 | -0.84 | -0.92 |
| 2013 | nan | -0.34 | -1.14 | -0.34 | -1.14 | 0.14 | 0.05 |
| 2014 | nan | 0.22 | -0.59 | 0.22 | -0.59 | -0.74 | -0.85 |
| 2015 | nan | -0.22 | -0.86 | -0.22 | -0.86 | -1.24 | -1.33 |
| 2016 | nan | -0.95 | -1.65 | -0.95 | -1.65 | -0.67 | -0.74 |
| 2017 | nan | 1.32 | 0.46 | 1.32 | 0.46 | 0.68 | 0.60 |
| 2018 | nan | 1.64 | 1.00 | 1.64 | 1.00 | 0.46 | 0.37 |
| 2019 | nan | 1.43 | 0.76 | 1.43 | 0.76 | 0.74 | 0.66 |
| 2020 | nan | 0.75 | 0.20 | 0.75 | 0.20 | -0.05 | -0.12 |
| 2021 | nan | -0.58 | -1.04 | -0.58 | -1.04 | -0.11 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 24% of the gross P&L (10% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 3.87% against 3.85%).
- Against the market: long side 1.20% a year (Sharpe 0.16), short side 2.66% (Sharpe 0.34; positive = its names lagged the market); long share 31%. Raw: long 9.08%, short -5.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.94% | 0.23 | 0.07 |
| mid | 48% | 1.84% | 0.34 | 0.23 |
| high | 28% | 1.07% | 0.12 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 2.031% | 52.8% | 1365 |
| LILAK@2015-07-02 | LILAK | 1.108% | 28.8% | 1238 |
| DISCA@2005-07-21 | DISCA | -0.755% | -19.6% | 2427 |
| LBTYA@2004-06-08 | LBTYA | 0.689% | 17.9% | 693 |
| LBTYK@2005-09-07 | LBTYK | -0.591% | -15.4% | 1824 |
| LGF@2004-01-02 | LGF.A | 0.569% | 14.8% | 1006 |
| BRK.B@2004-01-02 | BRK.B | 0.539% | 14.0% | 2517 |
| CMCSA@2004-01-02 | CMCSA | -0.481% | -12.5% | 995 |
| LMC.B@2004-01-02 |  | 0.423% | 11.0% | 225 |
| MOLX@2004-01-02 |  | 0.411% | 10.7% | 488 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.19169 | -26.9% | -5.1523% | -13.4% |  |
| 2018-11-07 | Z@2011-07-20 | Z | 0.17474 | -26.9% | -4.7049% | -12.2% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.11289 | 31.7% | -3.5746% | -9.3% |  |
| 2015-07-17 | GOOGL@2014-04-03 | GOOGL | -0.21849 | 16.3% | -3.5523% | -9.2% |  |
| 2014-07-16 | NWS.A@2004-11-12 | FOXA | -0.50000 | -6.2% | 3.1117% | 8.1% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.11799 | 26.4% | 3.1113% | 8.1% |  |
| 2014-11-04 | DISCA@2005-07-21 | DISCA | 0.41239 | -6.6% | -2.7285% | -7.1% |  |
| 2018-10-30 | UAA@2016-12-07 | UAA | 0.09830 | 27.7% | 2.7235% | 7.1% |  |
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.14124 | -18.9% | 2.6724% | 7.0% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.16716 | -15.5% | 2.5864% | 6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,331**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
