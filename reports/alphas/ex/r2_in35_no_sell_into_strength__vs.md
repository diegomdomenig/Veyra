# r2_in35_no_sell_into_strength__vs

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; doubt test: traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known in the last 40 sessions, -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 16% / 11% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.86 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 10.1% |
| cost-model cost a year | 6.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.34% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 56% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.52 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.52 |
| residual Sharpe after momentum and reversal | 0.64 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.52 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.84 | 0.93 |
| P&L t-stat, gross, unsmoothed | 1.86 | 1.74 |
| Sharpe, gross, best-net half-life | 0.35 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.08 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.64** | -0.04 | -0.05 | 0.00 |
| unsmoothed (h0) | 0.59 | 0.64 | -0.04 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.11 | -0.02 | -0.00 | 0.01 | -0.02 | -0.07 | 0.03 | -0.02 | 0.03 | 0.05 | 0.01 | 0.04 | 0.00 | -0.06 | 0.03 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.59 | -2.31% | 4.49% | 35.6% |
| 2 | -0.24 | 0.37 | -0.94% | 2.25% | 17.9% |
| 5 | -0.20 | 0.23 | -0.81% | 1.56% | 12.4% |
| 10 | 0.01 | 0.35 | 0.05% | 1.27% | 10.1% |
| 20 | -0.05 | 0.24 | -0.18% | 0.77% | 6.1% |
| 40 | -0.30 | -0.04 | -0.91% | 0.55% | 4.3% |
| 60 | -0.58 | -0.34 | -1.68% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.01 | 0.06 | 0.03 | 0.07 | 0.07 | 0.06 | 0.00 | -0.10 | -0.08 | -0.06 | -0.07 | 0.01 | -0.01 | 0.00 | 0.02 | -0.01 | -0.02 | -0.11 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | -0.08 | -1.30 | -0.08 | -1.30 | 0.13 | -0.23 |
| 2013 | -0.10 | -0.00 | -1.26 | -0.00 | -1.26 | -0.19 | -0.51 |
| 2014 | -0.07 | -0.31 | -1.77 | -0.31 | -1.77 | 1.71 | 1.26 |
| 2015 | 0.10 | 0.90 | -0.86 | 0.90 | -0.86 | 0.64 | 0.18 |
| 2016 | 0.04 | 1.23 | -0.07 | 1.23 | -0.07 | 0.84 | 0.42 |
| 2017 | 0.15 | 1.37 | -0.03 | 1.37 | -0.03 | 0.81 | 0.38 |
| 2018 | 0.18 | 1.05 | -0.28 | 1.05 | -0.28 | 1.60 | 1.31 |
| 2019 | -0.07 | 0.64 | -0.22 | 0.64 | -0.22 | -1.18 | -1.48 |
| 2020 | 0.10 | 0.50 | -0.10 | 0.50 | -0.10 | 0.35 | 0.14 |
| 2021 | 0.21 | 0.85 | -0.16 | 0.85 | -0.16 | -0.82 | -1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 45% of the gross P&L (16% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 2.29% against 2.29%).
- Against the market: long side -0.90% a year (Sharpe -0.21), short side 3.24% (Sharpe 0.77; positive = its names lagged the market); long share -39%. Raw: long 2.41%, short -0.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.59% | 0.62 | 0.10 |
| mid | -10% | -0.22% | -0.08 | 0.13 |
| high | 40% | 0.92% | 0.33 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NEOG@2004-01-02 | NEOG | 0.385% | 16.8% | 138 |
| CMN@2004-01-02 | CMD | 0.246% | 10.7% | 47 |
| FRX@2004-01-02 | FRX | 0.237% | 10.3% | 43 |
| ASBC@2004-01-02 | ASB | -0.229% | -10.0% | 8 |
| HUM@2004-01-02 | HUM | -0.227% | -9.9% | 36 |
| CBU@2004-01-02 | CBU | 0.225% | 9.8% | 102 |
| TDSC@2004-01-02 | DDD | -0.203% | -8.9% | 56 |
| BLL@2004-01-02 | BLL | 0.186% | 8.1% | 63 |
| CRZO@2004-01-02 | CRZO | -0.181% | -7.9% | 18 |
| BABY@2004-01-02 | NTUS | -0.181% | -7.9% | 53 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-24 | NEOG@2004-01-02 | NEOG | -0.31925 | -11.5% | 3.6820% | 16.1% |  |
| 2017-10-02 | CMN@2004-01-02 | CMD | 0.35797 | 5.4% | 1.9387% | 8.5% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.09749 | 17.9% | 1.7488% | 7.6% |  |
| 2020-06-11 | ASBC@2004-01-02 | ASB | 0.17937 | -8.8% | -1.5761% | -6.9% |  |
| 2017-06-09 | RNG@2013-09-27 | RNG | 0.20542 | -7.6% | -1.5554% | -6.8% |  |
| 2020-03-02 | AAPL@2004-01-02 | AAPL | 0.16486 | 9.3% | 1.5349% | 6.7% |  |
| 2016-09-29 | DKS@2004-01-02 | DKS | -0.35209 | -4.3% | 1.5244% | 6.7% |  |
| 2020-06-11 | FITB@2004-01-02 | FITB | 0.12671 | -11.8% | -1.4990% | -6.5% |  |
| 2013-01-02 | NTLI@2004-01-02 | VMED | 0.43098 | 3.5% | 1.4894% | 6.5% |  |
| 2019-07-15 | FANG@2012-10-12 | FANG | -0.32198 | -4.0% | 1.2841% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.13 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **74,041**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
