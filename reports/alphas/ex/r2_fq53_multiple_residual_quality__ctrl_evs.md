# r2_fq53_multiple_residual_quality__ctrl_evs

Control: minus ln(EV / TTM revenue), the plain multiple; ex-financials.

Family FU-Q, catalogue idea FQ53; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.01 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1257% / 13% / 2813% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.01 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / -0.76% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | 0.13 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.00 | 0.13 |
| residual Sharpe after momentum and reversal | 0.29 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.12 |
| rank IC x 100 | -0.32 | -0.41 |
| IC t-stat | -1.45 | -1.57 |
| P&L t-stat, gross, unsmoothed | -0.01 | 0.41 |
| Sharpe, gross, best-net half-life | -0.00 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.81 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.00 | **0.29** | -0.65 | 0.04 | 0.43 |
| unsmoothed (h0) | -0.00 | 0.29 | -0.65 | 0.04 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.11 | -0.43 | -0.03 | 0.06 | -0.15 | -0.62 | -0.03 | -0.53 | 0.04 | 0.44 | 0.51 | 0.56 | 0.52 | -0.42 | 0.81 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | -0.00 | -0.69% | 0.42% | 3.4% |
| 2 | -0.17 | -0.05 | -0.77% | 0.31% | 2.5% |
| 5 | -0.20 | -0.08 | -0.90% | 0.29% | 2.3% |
| 10 | -0.23 | -0.11 | -1.00% | 0.28% | 2.2% |
| 20 | -0.26 | -0.14 | -1.12% | 0.28% | 2.2% |
| 40 | -0.29 | -0.16 | -1.23% | 0.28% | 2.2% |
| 60 | -0.30 | -0.18 | -1.29% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.33 | -0.34 | -0.35 | -0.35 | -0.36 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.37 | -0.39 | -0.39 | -0.39 | -0.39 | -0.41 | -0.40 | -0.41 | -0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 1.02 | 0.73 | 1.02 | 0.73 | 1.02 | 0.73 |
| 2013 | 0.65 | 1.21 | 0.90 | 1.21 | 0.90 | 1.21 | 0.90 |
| 2014 | 0.25 | 0.40 | 0.16 | 0.40 | 0.16 | 0.40 | 0.16 |
| 2015 | -1.04 | -0.74 | -0.90 | -0.74 | -0.90 | -0.74 | -0.90 |
| 2016 | 0.97 | 2.23 | 2.07 | 2.23 | 2.07 | 2.23 | 2.07 |
| 2017 | -0.79 | -1.18 | -1.36 | -1.18 | -1.36 | -1.18 | -1.36 |
| 2018 | -1.31 | -1.61 | -1.78 | -1.61 | -1.78 | -1.61 | -1.78 |
| 2019 | -0.69 | 0.12 | -0.02 | 0.12 | -0.02 | 0.12 | -0.02 |
| 2020 | -1.86 | -1.31 | -1.41 | -1.31 | -1.41 | -1.31 | -1.41 |
| 2021 | 0.48 | 1.25 | 1.13 | 1.25 | 1.13 | 1.25 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.00

- Top 1% of name-days: -1257% of the gross P&L (13% of the absolute contributions); top 10 names: 2813%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.05% against -0.01%).
- Against the market: long side 0.75% a year (Sharpe 0.39), short side -0.76% (Sharpe -0.25; positive = its names lagged the market); long share -6581%. Raw: long 8.63%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5676% | 0.84% | 0.54 | 0.33 |
| mid | 3826% | -0.57% | -0.28 | 0.34 |
| high | 1950% | -0.29% | -0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.083% | 557.9% | 2478 |
| STRP@2013-08-01 |  | -0.077% | 514.8% | 565 |
| TDG@2006-03-15 | TDG | -0.068% | 456.7% | 2517 |
| CPRT@2004-01-02 | CPRT | -0.066% | 446.5% | 2517 |
| ASF@2004-01-02 | NSP | 0.065% | -439.1% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.065% | 434.7% | 2477 |
| TWP@2004-01-02 | TREX | -0.064% | 429.9% | 2471 |
| EXAS@2004-01-02 | EXAS | -0.061% | 410.0% | 2468 |
| MPWR@2004-11-19 | MPWR | -0.060% | 401.5% | 2468 |
| GME@2004-01-02 | GME | 0.059% | -399.9% | 2262 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00226 | 168.1% | -0.3802% | 256.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00187 | 151.2% | -0.2825% | 190.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00243 | 87.7% | 0.2128% | -143.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00115 | 172.2% | -0.1977% | 133.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00161 | 114.4% | -0.1845% | 124.3% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00219 | 83.0% | 0.1816% | -122.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00121 | 146.0% | -0.1766% | 119.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00199 | 88.3% | 0.1755% | -118.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 130.4% | 0.1701% | -114.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1604% | 108.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.38 | -0.66 |

## Trials

Trials in this window, every evaluation counted: **67,237**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
