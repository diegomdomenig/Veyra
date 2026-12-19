# r2_pa50_share_class_z__vw

PA50 on the ratio of the two lines' session VWAPs ([VW]: removes the bid-ask bounce of the close).

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 10% / 96% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0116 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -2.30% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / -0.87% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.51.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | -0.04 |
| residual Sharpe after momentum and reversal | 0.25 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | -0.04 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 0.86 | -0.12 |
| Sharpe, gross, best-net half-life | -0.13 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.23 |
| best-net half-life | 40 | 60 |
| style R² | 0.02 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.25** | 0.03 | 0.07 | 0.00 |
| unsmoothed (h0) | 0.28 | 0.25 | 0.03 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.00 | 0.03 | -0.00 | 0.04 | 0.06 | -0.07 | 0.05 | 0.00 | 0.02 | 0.03 | 0.02 | 0.01 | 0.03 | 0.02 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.28 | -3.20% | 5.63% | 44.6% |
| 2 | -0.32 | -0.07 | -3.19% | 2.21% | 17.6% |
| 5 | -0.35 | -0.19 | -3.52% | 1.39% | 11.0% |
| 10 | -0.32 | -0.20 | -3.23% | 1.01% | 8.0% |
| 20 | -0.33 | -0.23 | -3.37% | 0.77% | 6.1% |
| 40 | -0.22 | -0.13 | -2.30% | 0.62% | 4.9% |
| 60 | -0.24 | -0.16 | -2.53% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | -0.01 | -0.75 | -0.01 | -0.75 | -1.03 | -1.12 |
| 2013 | nan | -0.27 | -1.00 | -0.27 | -1.00 | -0.21 | -0.30 |
| 2014 | nan | 0.10 | -0.67 | 0.10 | -0.67 | -0.60 | -0.71 |
| 2015 | nan | 0.23 | -0.33 | 0.23 | -0.33 | -1.45 | -1.54 |
| 2016 | nan | -0.86 | -1.52 | -0.86 | -1.52 | -0.50 | -0.59 |
| 2017 | nan | 1.84 | 1.09 | 1.84 | 1.09 | 0.89 | 0.80 |
| 2018 | nan | 0.97 | 0.42 | 0.97 | 0.42 | 0.50 | 0.41 |
| 2019 | nan | 0.83 | 0.26 | 0.83 | 0.26 | 0.50 | 0.42 |
| 2020 | nan | 0.66 | 0.17 | 0.66 | 0.17 | 0.20 | 0.13 |
| 2021 | nan | -0.93 | -1.38 | -0.93 | -1.38 | -0.19 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: 12% of the gross P&L (10% of the absolute contributions); top 10 names: 96%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 2.70% against 2.68%).
- Against the market: long side 0.01% a year (Sharpe 0.00), short side 2.69% (Sharpe 0.35; positive = its names lagged the market); long share 0%. Raw: long 7.88%, short -5.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.73% | 0.17 | 0.07 |
| mid | 69% | 1.85% | 0.35 | 0.23 |
| high | 4% | 0.10% | 0.01 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NWS.A@2004-11-12 |  | 0.754% | 28.2% | 1809 |
| Z@2011-07-20 | Z | 0.744% | 27.8% | 1365 |
| BRK.B@2004-01-02 | BRK.B | 0.663% | 24.8% | 2517 |
| LILAK@2015-07-02 | LILAK | 0.588% | 22.0% | 1238 |
| DISCA@2005-07-21 | DISCA | -0.568% | -21.2% | 2427 |
| FOXA@2019-03-19 | FOXA | -0.501% | -18.7% | 464 |
| LMC.B@2004-01-02 |  | 0.479% | 17.9% | 225 |
| NWSA@2013-07-01 | NWSA | 0.477% | 17.8% | 1868 |
| HEI@2004-01-02 | HEI | -0.425% | -15.9% | 760 |
| LBTYA@2004-06-08 | LBTYA | 0.359% | 13.4% | 693 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.15278 | -26.9% | -4.1065% | -15.4% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.12910 | 31.7% | -4.0876% | -15.3% |  |
| 2018-11-07 | Z@2011-07-20 | Z | 0.14184 | -26.9% | -3.8191% | -14.3% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.13826 | 26.4% | 3.6459% | 13.6% |  |
| 2021-11-05 | LGF@2004-01-02 | LGF.A | -0.15328 | 22.1% | -3.3817% | -12.7% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.20035 | -15.5% | 3.1000% | 11.6% |  |
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.15797 | -18.9% | 2.9890% | 11.2% |  |
| 2020-03-16 | LBRDK@2014-11-05 | LBRDK | -0.16671 | -15.8% | 2.6412% | 9.9% |  |
| 2014-11-04 | DISCA@2005-07-21 | DISCA | 0.39067 | -6.6% | -2.5847% | -9.7% |  |
| 2014-08-07 | NWS.A@2004-11-12 | FOXA | 0.50000 | 5.0% | 2.5209% | 9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
