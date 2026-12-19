# dx_sp500_queue

S&P 500 eligibility queue: universe non-members passing size (>= 10th pct of members' cap) and GAAP-profit (TTM and latest quarter > 0) proxies: size rank among them x exp(-sessions since becoming eligible / 126); 0 otherwise [k=126, rank].

Family D, catalogue idea F1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.28 / -0.62 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.24 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -491% / 34% / -470% |
| rank IC (1 session ahead), mean | -0.0075 |
| IC information ratio, annualised | -0.94 |
| IC t-stat (Newey-West, 10 lags) | -3.05 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0257 / 0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.83 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.58% / -0.06% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.22 | **-0.28** | -0.03 | 0.07 | 0.01 |
| unsmoothed (h0) | -0.55 | -0.62 | -0.03 | 0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.07 | 0.10 | -0.21 | 0.13 | -0.05 | -0.02 | -0.10 | -0.07 | -0.05 | 0.12 | 0.11 | 0.07 | 0.05 | -0.02 | 0.08 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | -0.55 | -3.31% | 1.31% | 10.4% |
| 2 | -0.73 | -0.43 | -2.24% | 0.65% | 5.1% |
| 5 | -0.59 | -0.35 | -1.78% | 0.46% | 3.6% |
| 10 | -0.48 | -0.27 | -1.44% | 0.37% | 2.9% |
| 20 | -0.42 | -0.23 | -1.22% | 0.31% | 2.5% |
| 40 | -0.41 | -0.22 | -1.16% | 0.28% | 2.2% |
| 60 | -0.41 | -0.23 | -1.16% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.75 | -0.71 | -0.75 | -0.76 | -0.78 | -0.80 | -0.84 | -0.81 | -0.78 | -0.72 | -0.78 | -0.78 | -0.85 | -0.78 | -0.82 | -0.86 | -0.88 | -0.86 | -0.84 | -0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.28 | 0.09 | -0.54 | -0.79 | 0.28 | 0.09 |
| 2013 | -0.15 | -0.62 | -0.79 | -0.82 | -1.04 | -0.62 | -0.79 |
| 2014 | -1.91 | -1.31 | -1.50 | -1.40 | -1.74 | -1.31 | -1.50 |
| 2015 | -1.34 | 0.38 | 0.22 | -0.11 | -0.52 | 0.38 | 0.22 |
| 2016 | 0.67 | 1.63 | 1.46 | 1.24 | 1.00 | 1.63 | 1.46 |
| 2017 | -1.12 | -1.42 | -1.59 | -1.50 | -1.79 | -1.42 | -1.59 |
| 2018 | -0.38 | -0.09 | -0.29 | -0.18 | -0.50 | -0.09 | -0.29 |
| 2019 | -0.97 | -0.33 | -0.51 | -0.07 | -0.34 | -0.33 | -0.51 |
| 2020 | -0.52 | -1.38 | -1.57 | -1.78 | -2.57 | -1.38 | -1.57 |
| 2021 | -1.44 | 0.80 | 0.54 | -0.42 | -2.12 | 0.80 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.22

- Top 1% of name-days: -491% of the gross P&L (34% of the absolute contributions); top 10 names: -470%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.69% against -0.64%).
- Against the market: long side -0.58% a year (Sharpe -0.17), short side -0.06% (Sharpe -0.02; positive = its names lagged the market); long share 91%. Raw: long 7.29%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -175% | 1.11% | 0.52 | 0.21 |
| mid | 189% | -1.20% | -0.81 | 0.17 |
| high | 86% | -0.54% | -0.19 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KFT@2004-01-02 | MDLZ | 1.180% | -185.8% | 2517 |
| T@2004-01-02 | T | 0.836% | -131.6% | 2517 |
| PCS@2007-04-19 | TMUS | 0.556% | -87.6% | 2517 |
| Q@2013-05-09 | IQV | 0.501% | -78.9% | 1932 |
| DPS@2008-05-07 | KDP | 0.314% | -49.4% | 2517 |
| DOW@2004-01-02 | DD | -0.160% | 25.2% | 2517 |
| STRP@2013-08-01 |  | -0.145% | 22.9% | 565 |
| CBE@2004-01-02 |  | 0.125% | -19.6% | 251 |
| BHI@2004-01-02 | BKR | -0.116% | 18.3% | 2517 |
| CHTR@2010-09-14 | CHTR | -0.103% | 16.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | DPS@2008-05-07 | KDP | 0.05833 | 22.1% | 1.2920% | -20.4% |  |
| 2013-04-19 | KFT@2004-01-02 | MDLZ | 0.19938 | 5.3% | 1.0499% | -16.6% |  |
| 2020-03-09 | BHI@2004-01-02 | BKR | 0.04711 | -22.3% | -1.0488% | 16.5% |  |
| 2020-03-16 | DPS@2008-05-07 | KDP | 0.05825 | -16.5% | -0.9605% | 15.1% |  |
| 2015-04-29 | KFT@2004-01-02 | MDLZ | 0.18486 | 5.2% | 0.9544% | -15.0% |  |
| 2014-05-07 | KFT@2004-01-02 | MDLZ | 0.11285 | 8.2% | 0.9228% | -14.5% |  |
| 2020-03-24 | BHI@2004-01-02 | BKR | 0.04413 | 20.6% | 0.9082% | -14.3% |  |
| 2020-03-13 | BHI@2004-01-02 | BKR | 0.04560 | 19.0% | 0.8651% | -13.6% |  |
| 2016-10-24 | PCS@2007-04-19 | TMUS | 0.09076 | 9.5% | 0.8620% | -13.6% |  |
| 2020-03-18 | Q@2013-05-09 | IQV | 0.05046 | -16.5% | -0.8345% | 13.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: -86% of the gross P&L (36% of the absolute contributions); top 10 names: -137%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -1.80% against -1.75%).
- Against the market: long side -1.69% a year (Sharpe -0.46), short side -0.08% (Sharpe -0.03; positive = its names lagged the market); long share 96%. Raw: long 5.80%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -54% | 0.94% | 0.43 | 0.21 |
| mid | 48% | -0.85% | -0.55 | 0.17 |
| high | 105% | -1.85% | -0.58 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KFT@2004-01-02 | MDLZ | 0.823% | -47.0% | 2441 |
| PCS@2007-04-19 | TMUS | 0.565% | -32.3% | 2441 |
| Q@2013-05-09 | IQV | 0.482% | -27.5% | 1917 |
| T@2004-01-02 | T | 0.470% | -26.8% | 2441 |
| DPS@2008-05-07 | KDP | 0.412% | -23.5% | 2441 |
| DOW@2004-01-02 | DD | -0.215% | 12.3% | 2441 |
| BHI@2004-01-02 | BKR | -0.191% | 10.9% | 2441 |
| STRP@2013-08-01 |  | -0.161% | 9.2% | 565 |
| MTB@2004-01-02 | MTB | 0.109% | -6.2% | 2441 |
| PCG@2004-01-02 | PCG | 0.100% | -5.7% | 2441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-04-19 | KFT@2004-01-02 | MDLZ | 0.28875 | 5.3% | 1.5205% | -8.7% |  |
| 2020-03-09 | BHI@2004-01-02 | BKR | 0.05640 | -22.3% | -1.2556% | 7.2% |  |
| 2013-02-14 | KFT@2004-01-02 | MDLZ | 0.28883 | -4.3% | -1.2282% | 7.0% |  |
| 2020-03-19 | DPS@2008-05-07 | KDP | 0.05430 | 22.1% | 1.2028% | -6.9% |  |
| 2013-03-22 | KFT@2004-01-02 | MDLZ | 0.29012 | 4.1% | 1.1885% | -6.8% |  |
| 2020-03-24 | BHI@2004-01-02 | BKR | 0.05586 | 20.6% | 1.1495% | -6.6% |  |
| 2016-02-05 | PCS@2007-04-19 | TMUS | 0.13557 | -7.9% | -1.0649% | 6.1% |  |
| 2015-03-06 | KFT@2004-01-02 | MDLZ | 0.29977 | -3.5% | -1.0592% | 6.1% |  |
| 2020-03-16 | DPS@2008-05-07 | KDP | 0.06229 | -16.5% | -1.0271% | 5.9% |  |
| 2020-11-09 | MTB@2004-01-02 | MTB | 0.03915 | 25.1% | 0.9825% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.72 | -0.58 | -0.51 |

## Trials

Trials in this window, every evaluation counted: **91,317**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
