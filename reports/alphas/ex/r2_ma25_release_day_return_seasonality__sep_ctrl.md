# r2_ma25_release_day_return_seasonality__sep_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (FOMC meetings with projections only: the last 12 of them within 750 sessions (at least 8), on their eves).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.34 / -0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.14 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 11% / -36% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.25 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | -0.25 | -0.45 |
| residual Sharpe after momentum and reversal | -0.34 | -0.32 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | -0.23 |
| rank IC x 100 | -0.03 | -0.03 |
| IC t-stat | -0.46 | -0.43 |
| P&L t-stat, gross, unsmoothed | -0.83 | -1.55 |
| Sharpe, gross, best-net half-life | -0.21 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.56 |
| best-net half-life | 60 | 5 |
| style R² | 0.12 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.21 | **-0.34** | 0.06 | 0.02 | 0.05 |
| unsmoothed (h0) | -0.25 | -0.43 | 0.06 | 0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.21 | 0.06 | -0.08 | 0.10 | 0.20 | -0.06 | 0.12 | 0.04 | -0.15 | -0.13 | -0.13 | -0.12 | 0.18 | 0.12 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.43 | -0.25 | -5.06% | 4.60% | 36.5% |
| 2 | -0.65 | -0.22 | -0.80% | 0.28% | 2.3% |
| 5 | -0.65 | -0.22 | -0.79% | 0.27% | 2.1% |
| 10 | -0.66 | -0.24 | -0.79% | 0.25% | 2.0% |
| 20 | -0.67 | -0.25 | -0.80% | 0.24% | 1.9% |
| 40 | -0.65 | -0.24 | -0.77% | 0.23% | 1.9% |
| 60 | -0.62 | -0.21 | -0.73% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.08 | 0.01 | -0.04 | -0.05 | -0.00 | -0.03 | -0.03 | -0.04 | -0.04 | -0.01 | -0.03 | 0.00 | -0.04 | -0.04 | -0.03 | -0.01 | 0.04 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.70 | -1.17 | -1.31 | -5.77 | -0.70 | -1.17 |
| 2013 | 0.09 | -0.42 | -0.91 | 0.67 | -4.34 | -0.42 | -0.91 |
| 2014 | -0.12 | 0.64 | 0.19 | -0.44 | -5.47 | 0.64 | 0.19 |
| 2015 | -0.10 | -0.25 | -0.72 | -0.62 | -5.73 | -0.25 | -0.72 |
| 2016 | -0.35 | 0.24 | -0.15 | -0.74 | -4.97 | 0.24 | -0.15 |
| 2017 | -0.14 | -1.51 | -1.98 | -0.95 | -5.70 | -1.51 | -1.98 |
| 2018 | 0.02 | -0.24 | -0.69 | 0.68 | -4.45 | -0.24 | -0.69 |
| 2019 | -0.17 | -0.19 | -0.60 | -1.07 | -5.28 | -0.19 | -0.60 |
| 2020 | 0.44 | 0.61 | 0.26 | 0.35 | -2.44 | 0.61 | 0.26 |
| 2021 | 0.13 | -0.82 | -1.16 | 0.26 | -3.46 | -0.82 | -1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.21

- Top 1% of name-days: 79% of the gross P&L (11% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.16% against -0.25%).
- Against the market: long side 0.27% a year (Sharpe 0.34), short side -0.52% (Sharpe -0.47; positive = its names lagged the market); long share -111%. Raw: long 8.14%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 121% | -0.30% | -0.45 | 0.32 |
| mid | 100% | -0.25% | -0.34 | 0.33 |
| high | -121% | 0.30% | 0.41 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.044% | -17.7% | 2149 |
| ENPH@2012-03-30 | ENPH | 0.040% | -16.1% | 758 |
| FTNT@2009-11-18 | FTNT | 0.039% | -15.9% | 2339 |
| PHM@2004-01-02 | PHM | -0.037% | 15.2% | 2517 |
| AMD@2004-01-02 | AMD | 0.036% | -14.5% | 1532 |
| INCY@2004-01-02 | INCY | -0.033% | 13.5% | 2517 |
| IMMU@2004-01-02 |  | -0.033% | 13.5% | 470 |
| UBNT@2011-10-14 | UI | 0.033% | -13.5% | 1835 |
| MNK@2013-07-01 | MNK | 0.033% | -13.4% | 808 |
| AYI@2004-01-02 | AYI | -0.032% | 13.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00115 | 170.8% | 0.1970% | -8.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00132 | 130.0% | -0.1716% | 7.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00133 | 124.5% | 0.1652% | -6.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 130.4% | -0.1335% | 5.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00111 | 119.6% | 0.1326% | -5.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00129 | 99.8% | -0.1288% | 5.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00120 | 98.0% | -0.1176% | 4.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00108 | -92.8% | -0.0997% | 4.1% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00057 | 171.6% | 0.0972% | -4.0% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | -0.00125 | 73.1% | -0.0915% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -22% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.26% against -0.28%).
- Against the market: long side 0.24% a year (Sharpe 0.36), short side -0.52% (Sharpe -0.54; positive = its names lagged the market); long share -87%. Raw: long 5.58%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | -0.22% | -0.37 | 0.24 |
| mid | 102% | -0.28% | -0.44 | 0.25 |
| high | -81% | 0.22% | 0.34 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.035% | -12.7% | 1637 |
| CONN@2004-01-02 | CONN | 0.031% | -11.2% | 1505 |
| IMMU@2004-01-02 |  | -0.031% | 11.1% | 355 |
| DKS@2004-01-02 | DKS | -0.030% | 11.0% | 1916 |
| ISIS@2004-01-02 | IONS | 0.029% | -10.4% | 1916 |
| XLRN@2013-09-19 |  | -0.028% | 10.2% | 946 |
| DDS@2004-01-02 | DDS | -0.028% | 10.0% | 1916 |
| PLUG@2004-01-02 | PLUG | 0.028% | -10.0% | 286 |
| RUN@2015-08-05 | RUN | 0.027% | -9.8% | 617 |
| PHM@2004-01-02 | PHM | -0.027% | 9.7% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00108 | 170.8% | 0.1848% | -6.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00128 | 130.0% | -0.1661% | 6.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00121 | 124.5% | 0.1508% | -5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1449% | -5.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00091 | 130.4% | -0.1181% | 4.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00116 | 99.8% | -0.1155% | 4.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1145% | -4.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00102 | 98.0% | -0.1003% | 3.6% |  |
| 2015-07-27 | RJET@2004-05-27 | RJET | 0.00167 | -55.6% | -0.0931% | 3.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00075 | 121.7% | 0.0911% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.00 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **54,378**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
