# r2_fq4_sbc_burden__prof

The main score among firms with positive TTM operating income, where investors price earnings (names outside at 0).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.80** |
| Sharpe, gross, unsmoothed | -0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.75 / -0.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.81 / -0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 13% / 4% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.66 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0033 / -2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.49 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.03 |
| Sharpe, net, traded one session later | -1.05 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -2.68% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.95% / -1.21% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.80 | -0.56 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.80 | -0.58 |
| residual Sharpe after momentum and reversal | -0.75 | -0.52 |
| Sharpe, gross, returns clipped at ±30% | -0.81 | -0.55 |
| rank IC x 100 | -0.27 | -0.16 |
| IC t-stat | -2.66 | -1.41 |
| P&L t-stat, gross, unsmoothed | -2.49 | -1.84 |
| Sharpe, gross, best-net half-life | -0.82 | -0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.02 | -0.72 |
| best-net half-life | 2 | 60 |
| style R² | 0.61 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.80 | **-0.75** | -0.29 | 0.03 | 0.25 |
| unsmoothed (h0) | -0.80 | -0.75 | -0.29 | 0.03 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.11 | -0.38 | -0.05 | -0.02 | -0.14 | -0.45 | -0.03 | -0.41 | 0.06 | 0.44 | 0.42 | 0.45 | 0.52 | -0.36 | 0.61 | -1.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.80 | -2.70% | 0.34% | 2.7% |
| 2 | -1.02 | -0.82 | -2.68% | 0.29% | 2.3% |
| 5 | -1.03 | -0.83 | -2.68% | 0.27% | 2.2% |
| 10 | -1.04 | -0.84 | -2.69% | 0.26% | 2.1% |
| 20 | -1.05 | -0.85 | -2.68% | 0.26% | 2.0% |
| 40 | -1.05 | -0.86 | -2.67% | 0.25% | 2.0% |
| 60 | -1.06 | -0.87 | -2.67% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.28 | -0.29 | -0.29 | -0.28 | -0.28 | -0.28 | -0.27 | -0.28 | -0.27 | -0.27 | -0.27 | -0.27 | -0.27 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.38 | 0.00 | 0.38 | 0.00 | 0.39 | 0.06 |
| 2013 | 0.25 | 0.59 | 0.18 | 0.59 | 0.18 | 0.51 | 0.15 |
| 2014 | -0.19 | -1.10 | -1.42 | -1.10 | -1.42 | -1.10 | -1.39 |
| 2015 | -0.45 | -1.96 | -2.20 | -1.96 | -2.20 | -1.99 | -2.21 |
| 2016 | 0.07 | 0.85 | 0.60 | 0.85 | 0.60 | 0.79 | 0.56 |
| 2017 | -0.67 | -1.76 | -2.04 | -1.76 | -2.04 | -1.77 | -2.02 |
| 2018 | -0.51 | -1.99 | -2.25 | -1.99 | -2.25 | -1.99 | -2.23 |
| 2019 | -0.49 | -0.65 | -0.89 | -0.65 | -0.89 | -0.68 | -0.91 |
| 2020 | -0.94 | -1.78 | -1.93 | -1.78 | -1.93 | -1.82 | -1.95 |
| 2021 | 0.03 | -0.02 | -0.20 | -0.02 | -0.20 | 0.02 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.80

- Top 1% of name-days: 24% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe -0.81 (return a year -2.12% against -2.11%).
- Against the market: long side -0.96% a year (Sharpe -0.53), short side -1.18% (Sharpe -0.72; positive = its names lagged the market); long share 45%. Raw: long 6.93%, short -9.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.19% | -0.17 | 0.33 |
| mid | 35% | -0.73% | -0.67 | 0.33 |
| high | 57% | -1.19% | -0.91 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UBNT@2011-10-14 | UI | 0.098% | -4.6% | 2307 |
| HEES@2006-01-31 | HEES | 0.086% | -4.1% | 2412 |
| AMZN@2004-01-02 | AMZN | -0.083% | 3.9% | 2517 |
| WHR@2004-01-02 | WHR | 0.078% | -3.7% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.068% | 3.2% | 486 |
| CPRT@2004-01-02 | CPRT | -0.067% | 3.2% | 2319 |
| NFLX@2004-01-02 | NFLX | -0.066% | 3.1% | 2517 |
| FTNT@2009-11-18 | FTNT | -0.062% | 3.0% | 2456 |
| TDY@2004-01-02 | TDY | 0.059% | -2.8% | 2476 |
| ADPT@2014-06-25 | ADPT | -0.059% | 2.8% | 275 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00225 | 146.0% | 0.3279% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00199 | 112.4% | 0.2236% | -1.1% |  |
| 2020-03-19 | EBIX@2004-01-02 | EBIX | 0.00279 | 58.6% | 0.1633% | -0.8% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00280 | -57.4% | -0.1609% | 0.8% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00232 | -68.0% | -0.1577% | 0.7% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00301 | 50.1% | 0.1506% | -0.7% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | 0.00314 | 46.9% | 0.1474% | -0.7% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.00367 | -39.9% | -0.1463% | 0.7% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | 0.00267 | 50.6% | 0.1351% | -0.6% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00258 | -48.6% | -0.1252% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.21 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **55,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
