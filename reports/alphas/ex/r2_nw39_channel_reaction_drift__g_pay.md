# r2_nw39_channel_reaction_drift__g_pay

Single group PAY (buybacks, dividends): +z[k] of a FOC article in the group with |z[k]| >= 0.5, decayed over rows k+1 .. k+10 (variant a; the sign is the drift); sessions with fewer than 10 live names empty.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.22 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.20 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 52% / 69% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.78 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 10.4% |
| cost-model cost a year | 4.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.36 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.07 | 0.11 |
| residual Sharpe after momentum and reversal | 0.22 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.36 |
| rank IC x 100 | 0.03 | 0.02 |
| IC t-stat | 0.78 | 0.49 |
| P&L t-stat, gross, unsmoothed | 0.23 | 0.35 |
| Sharpe, gross, best-net half-life | 0.18 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.21 | **0.22** | 0.10 | -0.08 | 0.02 |
| unsmoothed (h0) | 0.07 | 0.16 | 0.05 | -0.19 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.08 | -0.05 | 0.02 | -0.02 | -0.08 | 0.11 | 0.03 | 0.01 | 0.03 | -0.04 | -0.07 | 0.00 | -0.05 | 0.05 | 0.03 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.07 | -5.09% | 5.27% | 41.8% |
| 2 | -0.49 | 0.20 | -2.61% | 3.43% | 27.2% |
| 5 | -0.34 | 0.21 | -1.45% | 2.08% | 16.5% |
| 10 | -0.29 | 0.18 | -0.95% | 1.31% | 10.4% |
| 20 | -0.29 | 0.12 | -0.78% | 0.84% | 6.7% |
| 40 | -0.36 | 0.05 | -0.70% | 0.54% | 4.3% |
| 60 | -0.34 | 0.06 | -0.59% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.02 | 0.07 | 0.09 | 0.05 | 0.04 | 0.08 | 0.02 | 0.05 | -0.01 | 0.05 | 0.05 | -0.00 | -0.04 | -0.02 | 0.06 | 0.07 | 0.04 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | -0.15 | -0.74 | 0.15 | -1.03 | 0.10 | -0.45 |
| 2013 | 0.18 | 0.48 | -0.15 | 0.73 | -0.66 | 0.71 | 0.12 |
| 2014 | -0.04 | -1.71 | -2.44 | -0.96 | -2.45 | -1.54 | -2.21 |
| 2015 | -0.20 | 0.62 | 0.16 | -0.03 | -1.10 | 0.94 | 0.57 |
| 2016 | -0.01 | -0.82 | -1.50 | -0.58 | -1.89 | -1.06 | -1.66 |
| 2017 | 0.07 | 1.00 | 0.60 | 1.16 | 0.54 | 0.59 | 0.18 |
| 2018 | -0.07 | 1.71 | 0.95 | -0.34 | -1.47 | 1.89 | 1.28 |
| 2019 | 0.16 | 1.45 | 0.80 | -0.99 | -2.18 | 1.67 | 1.14 |
| 2020 | -0.04 | -0.65 | -0.96 | -0.32 | -0.85 | -1.15 | -1.42 |
| 2021 | 0.23 | 0.26 | -0.43 | 1.29 | -0.09 | 0.25 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.21

- Top 1% of name-days: -10% of the gross P&L (52% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.83% against 0.87%).
- Against the market: long side 0.88% a year (Sharpe 0.24), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 8.24%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 0.72% | 0.31 | 0.23 |
| mid | -69% | -0.60% | -0.22 | 0.27 |
| high | 87% | 0.76% | 0.24 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | VRX | 0.348% | 39.9% | 1520 |
| CTRN@2005-05-18 | CTRN | 0.339% | 38.8% | 492 |
| OZRK@2004-01-02 | OZK | -0.333% | -38.2% | 2172 |
| BC@2004-01-02 | BC | 0.315% | 36.1% | 1742 |
| NOI@2004-01-02 | NOV | -0.289% | -33.2% | 1626 |
| HPQ@2004-01-02 | HPQ | -0.255% | -29.2% | 1744 |
| GMCR@2004-01-02 |  | 0.241% | 27.6% | 916 |
| ANF@2004-01-02 | ANF | 0.236% | 27.1% | 1511 |
| FITB@2004-01-02 | FITB | 0.208% | 23.8% | 2027 |
| AAPL@2004-01-02 | AAPL | -0.205% | -23.5% | 2353 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-01 | CTXS@2004-01-02 | CTXS | -0.13263 | -21.9% | 2.9015% | 33.3% |  |
| 2017-10-26 | BC@2004-01-02 | BC | -0.16896 | -15.4% | 2.6014% | 29.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.02520 | 71.9% | 1.8126% | 20.8% |  |
| 2017-07-21 | COF@2004-01-02 | COF | -0.18505 | 8.6% | -1.5830% | -18.2% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.07051 | 21.4% | -1.5091% | -17.3% |  |
| 2015-10-21 | VRX@2004-01-02 | VRX | -0.07837 | -19.2% | 1.5023% | 17.2% |  |
| 2020-09-08 | ANF@2004-01-02 | ANF | 0.28995 | 4.6% | 1.3432% | 15.4% |  |
| 2013-06-25 | AVD@2004-01-02 | AVD | -0.06697 | -16.4% | 1.0992% | 12.6% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.02193 | -48.7% | -1.0679% | -12.2% |  |
| 2019-10-23 | TXN@2004-01-02 | TXN | -0.13947 | -7.5% | 1.0436% | 12.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 385% of the gross P&L (14% of the absolute contributions); top 10 names: 244%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.37% against 0.35%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 0.35% (Sharpe 0.08; positive = its names lagged the market); long share 1%. Raw: long 3.79%, short -3.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.16% | 0.06 | 0.16 |
| mid | -354% | -1.24% | -0.35 | 0.19 |
| high | 408% | 1.42% | 0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTXS@2004-01-02 | CTXS | 0.378% | 108.5% | 90 |
| AEOS@2004-01-02 | AEO | 0.315% | 90.4% | 63 |
| FITB@2004-01-02 | FITB | 0.312% | 89.6% | 133 |
| BC@2004-01-02 | BC | 0.269% | 77.0% | 63 |
| LEAF@2013-10-16 | OMF | -0.266% | -76.3% | 19 |
| TK@2004-01-02 | TK | -0.259% | -74.2% | 18 |
| NDSN@2004-01-02 | NDSN | 0.255% | 73.2% | 61 |
| KSS@2004-01-02 | KSS | 0.231% | 66.2% | 54 |
| ITT@2004-01-02 | ITT | -0.193% | -55.3% | 91 |
| VMW@2007-08-14 | VMW | -0.191% | -54.8% | 90 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-02-01 | CTXS@2004-01-02 | CTXS | -0.20540 | -21.9% | 4.4937% | 129.0% |  |
| 2017-10-26 | BC@2004-01-02 | BC | -0.15020 | -15.4% | 2.3126% | 66.4% |  |
| 2020-03-09 | FITB@2004-01-02 | FITB | -0.11852 | -17.6% | 2.0821% | 59.8% |  |
| 2015-08-21 | NDSN@2004-01-02 | NDSN | -0.17138 | -11.9% | 2.0401% | 58.6% |  |
| 2020-04-14 | KORS@2011-12-15 | CPRI | 0.17018 | 10.6% | 1.8024% | 51.7% |  |
| 2020-03-11 | WYNw@2006-07-19 | WYND | -0.08548 | -19.7% | 1.6849% | 48.4% |  |
| 2021-01-06 | BANR@2004-01-02 | BANR | 0.15545 | 10.0% | 1.5545% | 44.6% |  |
| 2020-03-18 | ESGR@2004-01-02 | ESGR | -0.04907 | -31.6% | 1.5508% | 44.5% |  |
| 2020-03-19 | BKU@2011-01-28 | BKU | -0.08343 | 18.1% | -1.5091% | -43.3% |  |
| 2021-01-19 | ACLS@2004-01-02 | ACLS | 0.12578 | 11.7% | 1.4660% | 42.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.07 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **76,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
