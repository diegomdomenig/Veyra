# r2_in35_no_sell_into_strength__vs_z1p75

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.75 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known in the last 40 sessions, -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.75 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.71 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 22% / 9% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 5.9% |
| cost-model cost a year | 3.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.29% / 0.08% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 37% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.67 | 0.67 |
| residual Sharpe after momentum and reversal | 0.75 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.73 |
| rank IC x 100 | 0.08 | 0.16 |
| IC t-stat | 1.01 | 1.96 |
| P&L t-stat, gross, unsmoothed | 2.03 | 2.23 |
| Sharpe, gross, best-net half-life | 0.65 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.46 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.71 | **0.75** | -0.04 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.73 | -0.03 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.10 | -0.03 | -0.04 | 0.03 | -0.02 | -0.08 | 0.01 | -0.09 | 0.01 | 0.08 | 0.02 | 0.06 | 0.01 | -0.04 | 0.04 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.67 | -0.84% | 2.69% | 21.4% |
| 2 | 0.23 | 0.71 | 0.74% | 1.43% | 11.4% |
| 5 | 0.02 | 0.38 | 0.08% | 1.06% | 8.4% |
| 10 | 0.21 | 0.49 | 0.75% | 0.90% | 7.2% |
| 20 | 0.39 | 0.65 | 1.40% | 0.74% | 5.9% |
| 40 | -0.19 | 0.05 | -0.62% | 0.58% | 4.6% |
| 60 | -0.51 | -0.25 | -1.31% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.11 | 0.04 | 0.17 | 0.14 | 0.04 | 0.09 | 0.05 | 0.01 | -0.08 | -0.07 | -0.04 | -0.04 | 0.02 | 0.04 | 0.04 | -0.02 | -0.11 | -0.13 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.54 | -0.92 | -0.77 | -1.51 | -1.01 | -1.29 |
| 2013 | 0.11 | 0.40 | -0.01 | 0.60 | -0.48 | 1.19 | 1.00 |
| 2014 | -0.14 | 0.11 | -0.55 | 0.61 | -0.73 | 1.81 | 1.48 |
| 2015 | 0.10 | 2.00 | 1.41 | 1.82 | 0.47 | 1.90 | 1.59 |
| 2016 | 0.09 | 0.82 | 0.37 | -0.34 | -1.34 | 0.59 | 0.29 |
| 2017 | 0.55 | 1.13 | 0.67 | 2.07 | 1.31 | 0.31 | 0.05 |
| 2018 | 0.10 | 1.70 | 1.17 | 0.76 | -0.25 | 1.77 | 1.50 |
| 2019 | 0.14 | 0.99 | 0.45 | 1.30 | 0.09 | 0.01 | -0.24 |
| 2020 | -0.15 | -0.76 | -1.07 | -0.20 | -0.78 | -1.25 | -1.45 |
| 2021 | 0.13 | 1.24 | 0.77 | 1.05 | 0.39 | 0.50 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.71

- Top 1% of name-days: 32% of the gross P&L (22% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.28% against 2.27%).
- Against the market: long side 0.21% a year (Sharpe 0.05), short side 2.13% (Sharpe 0.54; positive = its names lagged the market); long share 9%. Raw: long 2.47%, short -0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.25% | 0.14 | 0.08 |
| mid | 33% | 0.76% | 0.32 | 0.11 |
| high | 56% | 1.27% | 0.53 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LGND@2004-01-02 | LGND | 0.348% | 15.3% | 83 |
| AAPL@2004-01-02 | AAPL | -0.255% | -11.2% | 248 |
| CXO@2007-08-03 | CXO | 0.243% | 10.7% | 137 |
| APA@2004-01-02 | APA | 0.222% | 9.8% | 28 |
| PJC@2004-01-02 | PJC | 0.212% | 9.4% | 59 |
| TDSC@2004-01-02 | DDD | -0.204% | -9.0% | 85 |
| AET@2004-01-02 | AET | 0.197% | 8.7% | 49 |
| WPI@2004-01-02 | ACT | -0.194% | -8.6% | 123 |
| FAST@2004-01-02 | FAST | -0.181% | -8.0% | 10 |
| POWI@2004-01-02 | POWI | -0.179% | -7.9% | 218 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-08-11 | ZBRA@2004-01-02 | ZBRA | -0.09171 | -23.8% | 2.1870% | 9.6% |  |
| 2013-09-18 | AFOP@2004-01-02 | AFOP | -0.10972 | 13.6% | -1.4907% | -6.6% |  |
| 2015-01-16 | XEC@2004-01-02 | XEC | -0.17977 | 7.7% | -1.3812% | -6.1% |  |
| 2020-03-12 | AAPL@2004-01-02 | AAPL | 0.13983 | -9.9% | -1.3808% | -6.1% |  |
| 2020-03-13 | AAPL@2004-01-02 | AAPL | 0.11440 | 12.0% | 1.3706% | 6.0% |  |
| 2016-01-21 | APA@2004-01-02 | APA | 0.17016 | 7.6% | 1.2931% | 5.7% |  |
| 2020-03-13 | CHCO@2004-01-02 | CHCO | 0.11509 | 11.0% | 1.2652% | 5.6% |  |
| 2016-01-28 | PXD@2004-01-02 | PXD | -0.21754 | 5.4% | -1.1669% | -5.1% |  |
| 2013-01-02 | NTLI@2004-01-02 | VMED | 0.33374 | 3.5% | 1.1533% | 5.1% |  |
| 2016-01-26 | PXD@2004-01-02 | PXD | -0.21373 | 5.4% | -1.1485% | -5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 18% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.92% against 1.92%).
- Against the market: long side -0.98% a year (Sharpe -0.26), short side 2.95% (Sharpe 0.82; positive = its names lagged the market); long share -50%. Raw: long 2.29%, short -0.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.96% | 0.63 | 0.05 |
| mid | 40% | 0.77% | 0.36 | 0.07 |
| high | 10% | 0.19% | 0.08 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAPL@2004-01-02 | AAPL | -0.278% | -14.5% | 70 |
| CBU@2004-01-02 | CBU | 0.206% | 10.7% | 70 |
| CDIS@2004-01-02 | HLX | 0.199% | 10.3% | 12 |
| CBSH@2004-01-02 | CBSH | -0.178% | -9.3% | 77 |
| IEX@2004-01-02 | IEX | -0.169% | -8.8% | 136 |
| IPAR@2004-01-02 | IPAR | 0.162% | 8.5% | 40 |
| NVDA@2004-01-02 | NVDA | -0.162% | -8.4% | 64 |
| PXD@2004-01-02 | PXD | 0.159% | 8.3% | 55 |
| RNG@2013-09-27 | RNG | -0.155% | -8.0% | 5 |
| CXO@2007-08-03 | CXO | 0.154% | 8.0% | 71 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-16 | XEC@2004-01-02 | XEC | -0.22332 | 7.7% | -1.7158% | -8.9% |  |
| 2017-06-09 | RNG@2013-09-27 | RNG | 0.22293 | -7.6% | -1.6880% | -8.8% |  |
| 2020-03-12 | AAPL@2004-01-02 | AAPL | 0.14567 | -9.9% | -1.4385% | -7.5% |  |
| 2020-06-10 | CFR@2004-01-02 | CFR | -0.20094 | -7.1% | 1.4177% | 7.4% |  |
| 2021-12-17 | CERN@2004-01-02 | CERN | 0.09872 | 12.9% | 1.2767% | 6.7% |  |
| 2016-01-15 | APA@2004-01-02 | APA | 0.27733 | -4.6% | -1.2732% | -6.6% |  |
| 2020-03-12 | CHCO@2004-01-02 | CHCO | 0.14853 | -8.4% | -1.2548% | -6.5% |  |
| 2020-06-10 | SIVB@2004-01-02 | SIVB | -0.21996 | -5.3% | 1.1734% | 6.1% |  |
| 2020-04-29 | ETN@2004-01-02 | ETN | -0.35071 | 3.2% | -1.1311% | -5.9% |  |
| 2018-03-22 | IEX@2004-01-02 | IEX | 0.33677 | -3.3% | -1.1117% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.14 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **74,692**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
