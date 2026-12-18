# r2_fq4_sbc_burden__xres

The main score without pre-revenue research firms (revenue < 2 x R&D).

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.54** |
| Sharpe, gross, unsmoothed | -0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.40 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.56 / -0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -17% / 13% / -8% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -2.03 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.65 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -2.29% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.60% / -1.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.54 | -0.33 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.54 | -0.35 |
| residual Sharpe after momentum and reversal | -0.40 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.56 | -0.32 |
| rank IC x 100 | -0.33 | -0.10 |
| IC t-stat | -2.03 | -0.53 |
| P&L t-stat, gross, unsmoothed | -1.65 | -1.08 |
| Sharpe, gross, best-net half-life | -0.54 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.73 | -0.45 |
| best-net half-life | 0 | 60 |
| style R² | 0.70 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.54 | **-0.40** | -0.37 | -0.00 | 0.28 |
| unsmoothed (h0) | -0.54 | -0.40 | -0.37 | -0.00 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.09 | -0.41 | -0.05 | 0.03 | -0.20 | -0.48 | 0.01 | -0.45 | 0.07 | 0.47 | 0.44 | 0.52 | 0.50 | -0.41 | 0.70 | -1.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.54 | -2.29% | 0.35% | 2.8% |
| 2 | -0.74 | -0.56 | -2.31% | 0.30% | 2.4% |
| 5 | -0.74 | -0.57 | -2.31% | 0.28% | 2.3% |
| 10 | -0.75 | -0.58 | -2.33% | 0.28% | 2.2% |
| 20 | -0.77 | -0.60 | -2.37% | 0.27% | 2.2% |
| 40 | -0.76 | -0.59 | -2.31% | 0.27% | 2.2% |
| 60 | -0.76 | -0.59 | -2.31% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.34 | -0.34 | -0.34 | -0.33 | -0.33 | -0.33 | -0.33 | -0.34 | -0.34 | -0.33 | -0.33 | -0.33 | -0.33 | -0.33 | -0.33 | -0.33 | -0.33 | -0.34 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.69 | 0.33 | 0.69 | 0.33 | 0.69 | 0.33 |
| 2013 | 0.35 | 0.09 | -0.29 | 0.09 | -0.29 | 0.09 | -0.29 |
| 2014 | -0.26 | -1.09 | -1.38 | -1.09 | -1.38 | -1.09 | -1.38 |
| 2015 | -0.56 | -1.55 | -1.78 | -1.55 | -1.78 | -1.55 | -1.78 |
| 2016 | 0.37 | 1.36 | 1.15 | 1.36 | 1.15 | 1.36 | 1.15 |
| 2017 | -0.71 | -1.60 | -1.84 | -1.60 | -1.84 | -1.60 | -1.84 |
| 2018 | -1.03 | -2.08 | -2.29 | -2.08 | -2.29 | -2.08 | -2.29 |
| 2019 | -0.56 | -0.38 | -0.57 | -0.38 | -0.57 | -0.38 | -0.57 |
| 2020 | -1.57 | -1.73 | -1.85 | -1.73 | -1.85 | -1.73 | -1.85 |
| 2021 | 0.43 | 1.02 | 0.86 | 1.02 | 0.86 | 1.02 | 0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.54

- Top 1% of name-days: -17% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe -0.56 (return a year -1.75% against -1.69%).
- Against the market: long side -0.60% a year (Sharpe -0.33), short side -1.11% (Sharpe -0.62; positive = its names lagged the market); long share 35%. Raw: long 7.27%, short -8.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | 0.12% | 0.10 | 0.33 |
| mid | 39% | -0.67% | -0.53 | 0.33 |
| high | 67% | -1.14% | -0.77 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.101% | -6.0% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.098% | 5.8% | 2176 |
| UBNT@2011-10-14 | UI | 0.072% | -4.3% | 2307 |
| HEES@2006-01-31 | HEES | 0.068% | -4.0% | 2412 |
| BLNK@2018-02-14 | BLNK | 0.067% | -4.0% | 336 |
| AMZN@2004-01-02 | AMZN | -0.065% | 3.8% | 2517 |
| W@2014-10-02 | W | -0.060% | 3.6% | 1574 |
| ADPT@2014-06-25 | ADPT | -0.059% | 3.5% | 442 |
| SGMS@2004-01-02 | SGMS | 0.059% | -3.5% | 2358 |
| WHR@2004-01-02 | WHR | 0.058% | -3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00198 | 134.8% | 0.2665% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00174 | 146.0% | 0.2537% | -1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00223 | 103.9% | 0.2320% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00197 | 92.7% | 0.1825% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00162 | 112.4% | 0.1821% | -1.1% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00321 | 48.3% | 0.1549% | -0.9% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.00307 | 47.2% | 0.1448% | -0.9% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00247 | -57.4% | -0.1416% | 0.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00203 | 67.9% | 0.1376% | -0.8% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.00384 | -35.6% | -0.1367% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.21 | -0.66 |

## Trials

Trials in this window, every evaluation counted: **19,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
