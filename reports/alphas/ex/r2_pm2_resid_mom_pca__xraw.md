# r2_pm2_resid_mom_pca__xraw

Main with raw 12-1 momentum T-stat regressed out each day.

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.22 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.20 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 144% / 13% / -16% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.49% / 0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.24 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.34 | -0.50 |
| residual Sharpe after momentum and reversal | -0.22 | -0.39 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | -0.31 |
| rank IC x 100 | -0.01 | -0.39 |
| IC t-stat | -0.11 | -2.72 |
| P&L t-stat, gross, unsmoothed | -1.08 | -1.62 |
| Sharpe, gross, best-net half-life | -0.18 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.18 | **-0.22** | -0.01 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.34 | -0.33 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.10 | 0.16 | -0.08 | 0.04 | 0.04 | -0.01 | -0.11 | -0.13 | 0.00 | 0.03 | 0.04 | 0.02 | -0.04 | -0.00 | 0.08 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.34 | -2.25% | 1.22% | 9.7% |
| 2 | -0.69 | -0.32 | -1.59% | 0.59% | 4.7% |
| 5 | -0.60 | -0.31 | -1.39% | 0.44% | 3.5% |
| 10 | -0.54 | -0.27 | -1.23% | 0.36% | 2.9% |
| 20 | -0.46 | -0.21 | -1.04% | 0.32% | 2.5% |
| 40 | -0.43 | -0.18 | -0.94% | 0.29% | 2.3% |
| 60 | -0.42 | -0.18 | -0.93% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.03 | -0.02 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.02 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.59 | -0.93 | -0.81 | -1.74 | -0.47 | -0.81 |
| 2013 | -0.31 | -1.03 | -1.40 | -0.43 | -1.39 | -1.25 | -1.61 |
| 2014 | -0.03 | 0.11 | -0.26 | -0.43 | -1.29 | 0.04 | -0.32 |
| 2015 | -0.05 | -0.99 | -1.31 | -1.25 | -2.01 | -0.67 | -0.98 |
| 2016 | -0.22 | -0.71 | -0.95 | -0.98 | -1.58 | -0.63 | -0.87 |
| 2017 | 0.60 | 1.17 | 0.89 | 1.15 | 0.32 | 1.08 | 0.81 |
| 2018 | 0.40 | 0.30 | -0.05 | 0.64 | -0.44 | 0.31 | -0.02 |
| 2019 | -0.53 | -1.09 | -1.44 | -1.34 | -2.26 | -1.09 | -1.44 |
| 2020 | -0.24 | -0.97 | -1.15 | -1.42 | -1.78 | -1.10 | -1.28 |
| 2021 | 0.40 | 1.12 | 0.96 | 0.98 | 0.57 | 1.19 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.18

- Top 1% of name-days: 144% of the gross P&L (13% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.42% against -0.40%).
- Against the market: long side -0.46% a year (Sharpe -0.33), short side 0.07% (Sharpe 0.06; positive = its names lagged the market); long share 119%. Raw: long 7.38%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | -0.31% | -0.29 | 0.32 |
| mid | -30% | 0.12% | 0.12 | 0.33 |
| high | 53% | -0.21% | -0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.036% | -9.0% | 1257 |
| OIS@2004-01-02 | OIS | -0.035% | 8.7% | 2075 |
| EXXI@2007-08-01 | EXXI | 0.034% | -8.6% | 733 |
| PTC@2004-01-02 | PAR | -0.033% | 8.3% | 442 |
| BCEI@2011-12-15 |  | 0.032% | -8.0% | 1416 |
| CLF@2004-01-02 | CLF | 0.030% | -7.6% | 2223 |
| NVDA@2004-01-02 | NVDA | 0.030% | -7.5% | 2517 |
| IACI@2004-01-02 | IAC | -0.030% | 7.5% | 2495 |
| BOOT@2014-10-30 | BOOT | -0.029% | 7.3% | 1398 |
| PTCT@2013-06-20 | PTCT | 0.029% | -7.2% | 1734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00317 | 66.2% | 0.2098% | -5.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00134 | 146.0% | -0.1954% | 4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1801% | 4.5% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00318 | -52.9% | -0.1680% | 4.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00122 | 119.6% | 0.1464% | -3.7% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00313 | -44.4% | -0.1389% | 3.5% |  |
| 2020-03-09 | OKE@2004-01-02 | OKE | 0.00342 | -37.8% | -0.1290% | 3.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00178 | 69.2% | 0.1231% | -3.1% |  |
| 2020-03-19 | OKE@2004-01-02 | OKE | 0.00320 | 33.3% | 0.1066% | -2.7% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00163 | -64.9% | 0.1058% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 114% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.78% against -0.78%).
- Against the market: long side -0.64% a year (Sharpe -0.47), short side -0.13% (Sharpe -0.11; positive = its names lagged the market); long share 83%. Raw: long 7.19%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.27% | -0.24 | 0.32 |
| mid | 10% | -0.08% | -0.08 | 0.33 |
| high | 55% | -0.43% | -0.40 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OIS@2004-01-02 | OIS | -0.038% | 4.8% | 2075 |
| IACI@2004-01-02 | IAC | -0.034% | 4.4% | 2495 |
| CLF@2004-01-02 | CLF | 0.034% | -4.4% | 2223 |
| NVDA@2004-01-02 | NVDA | 0.034% | -4.3% | 2517 |
| EXXI@2007-08-01 | EXXI | 0.033% | -4.2% | 733 |
| SM@2004-01-02 | SM | -0.031% | 4.0% | 2307 |
| BCEI@2011-12-15 |  | 0.030% | -3.9% | 1416 |
| MOV@2004-01-02 | MOV | 0.030% | -3.8% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.029% | -3.8% | 1734 |
| ARIA@2004-01-02 |  | 0.029% | -3.8% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00181 | 146.0% | -0.2647% | 3.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00287 | 66.2% | 0.1900% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1779% | -2.3% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | 0.00305 | -52.9% | -0.1614% | 2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1529% | 2.0% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00285 | -44.4% | -0.1268% | 1.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00145 | 84.4% | 0.1226% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00108 | 108.0% | 0.1162% | -1.5% |  |
| 2020-03-09 | OKE@2004-01-02 | OKE | 0.00300 | -37.8% | -0.1133% | 1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00100 | 112.2% | -0.1117% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.13 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **3,082**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
