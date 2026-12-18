# r2_sh26_svr_deretailed_proxy__adev

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10 on a ⟂ the day's deviations of the proxies from the stock's own normal (off-exchange share, log trade size and log volume against their means over the previous 63 sessions, |rr| / sigma, max(rr, 0) / sigma, SIC2 dummies): SH9's a with the day's retail swings taken out.

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.68 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 11% / 9% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.69 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.43 |
| residual Sharpe after momentum and reversal | 0.44 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.60 |
| rank IC x 100 | -0.04 | -0.03 |
| IC t-stat | -0.76 | -0.57 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.42 |
| Sharpe, gross, best-net half-life | 0.37 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.44** | -0.01 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.48 | 0.44 | -0.01 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.15 | 0.02 | -0.02 | 0.02 | 0.04 | -0.09 | -0.11 | -0.08 | 0.03 | -0.02 | -0.01 | -0.06 | -0.04 | 0.01 | 0.09 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.69 | 0.48 | -2.75% | 2.99% | 23.8% |
| 2 | -1.67 | 0.35 | -1.74% | 1.85% | 14.7% |
| 5 | -1.20 | 0.37 | -1.29% | 1.43% | 11.4% |
| 10 | -0.88 | 0.38 | -1.00% | 1.17% | 9.3% |
| 20 | -0.67 | 0.35 | -0.80% | 0.98% | 7.8% |
| 40 | -0.48 | 0.35 | -0.63% | 0.85% | 6.7% |
| 60 | -0.36 | 0.37 | -0.51% | 0.80% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.06 | -0.07 | -0.06 | -0.04 | -0.03 | -0.01 | -0.00 | 0.00 | 0.01 | 0.00 | -0.00 | 0.01 | 0.01 | 0.01 | 0.03 | 0.04 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | 0.45 | -3.44 | 0.45 | -3.44 | 0.73 | -0.17 |
| 2013 | 0.22 | 1.06 | -3.55 | 1.06 | -3.55 | 0.67 | -0.31 |
| 2014 | 0.55 | 2.95 | -0.90 | 2.95 | -0.90 | 1.91 | 1.02 |
| 2015 | 0.16 | 1.03 | -2.40 | 1.03 | -2.40 | -1.21 | -2.02 |
| 2016 | -0.14 | 0.21 | -3.09 | 0.21 | -3.09 | 0.12 | -0.69 |
| 2017 | 0.14 | 1.46 | -2.31 | 1.46 | -2.31 | 0.42 | -0.48 |
| 2018 | -0.47 | -0.28 | -3.44 | -0.28 | -3.44 | 0.77 | -0.04 |
| 2019 | -0.23 | -1.72 | -4.70 | -1.72 | -4.70 | 0.18 | -0.63 |
| 2020 | -0.03 | 0.88 | -1.23 | 0.88 | -1.23 | 0.00 | -0.46 |
| 2021 | -0.27 | -0.47 | -3.02 | -0.47 | -3.02 | 0.69 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.67% against 0.49%).
- Against the market: long side 0.62% a year (Sharpe 0.98), short side -0.14% (Sharpe -0.21; positive = its names lagged the market); long share 129%. Raw: long 8.50%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.06% | 0.09 | 0.32 |
| mid | 50% | 0.25% | 0.36 | 0.33 |
| high | 36% | 0.18% | 0.30 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.044% | -8.9% | 1567 |
| HP@2004-01-02 | HP | 0.034% | 7.0% | 2517 |
| GME@2004-01-02 | GME | 0.033% | 6.7% | 2271 |
| MGNX@2013-10-10 | MGNX | -0.032% | -6.5% | 1735 |
| YELL@2004-01-02 | YRCW | -0.031% | -6.4% | 1379 |
| ZONA@2004-01-02 | RPRX | 0.028% | 5.8% | 667 |
| HEES@2006-01-31 | HEES | 0.028% | 5.7% | 2405 |
| ESPR@2013-06-26 | ESPR | -0.028% | -5.6% | 1755 |
| NVAX@2004-01-02 | NVAX | 0.027% | 5.6% | 957 |
| AERI@2013-10-25 | AERI | 0.027% | 5.5% | 1716 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00115 | 230.9% | -0.2658% | -5.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2120% | -4.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1609% | -3.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1219% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00070 | 171.6% | -0.1204% | -2.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 130.4% | -0.1118% | -2.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00092 | 119.6% | -0.1106% | -2.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00093 | 114.4% | 0.1069% | 2.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00108 | 95.2% | -0.1026% | -2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00085 | 120.1% | -0.1025% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.04 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **64,171**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
