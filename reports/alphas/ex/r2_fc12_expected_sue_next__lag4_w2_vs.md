# r2_fc12_expected_sue_next__lag4_w2_vs

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 2; sized by inverse volatility.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.90 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 27% / 14% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0045 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -2.13 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 16.9% |
| cost-model cost a year | 7.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 1.19% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.95 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.78 | 0.71 |
| residual Sharpe after momentum and reversal | 0.90 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.94 |
| rank IC x 100 | 0.17 | 0.12 |
| IC t-stat | 2.24 | 1.45 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.32 |
| Sharpe, gross, best-net half-life | 0.88 | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.09 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.88 | **0.90** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.78 | 0.78 | 0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.02 | -0.02 | 0.01 | -0.01 | 0.03 | 0.03 | -0.03 | 0.05 | 0.02 | 0.03 | -0.01 | 0.02 | -0.02 | 0.01 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.78 | -1.33% | 3.93% | 31.2% |
| 2 | -0.03 | 0.88 | -0.07% | 2.13% | 16.9% |
| 5 | -0.31 | 0.59 | -0.62% | 1.66% | 13.1% |
| 10 | -0.42 | 0.47 | -0.82% | 1.54% | 12.2% |
| 20 | -0.40 | 0.40 | -0.70% | 1.16% | 9.2% |
| 40 | -0.95 | -0.40 | -1.23% | 0.46% | 3.7% |
| 60 | -0.97 | -0.45 | -1.26% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.03 | 0.03 | 0.02 | -0.00 | 0.04 | -0.10 | -0.07 | 0.02 | -0.09 | -0.09 | 0.03 | 0.09 | 0.07 | 0.02 | 0.04 | -0.06 | -0.10 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 1.40 | 0.73 | 1.32 | 0.43 | 1.40 | 0.73 |
| 2013 | -0.28 | 1.19 | 0.17 | -0.53 | -1.76 | 1.19 | 0.17 |
| 2014 | -0.10 | -0.12 | -1.16 | -0.56 | -2.01 | -0.12 | -1.16 |
| 2015 | 0.21 | 1.34 | 0.28 | 2.33 | 1.08 | 1.34 | 0.28 |
| 2016 | 0.14 | 2.12 | 1.14 | 0.46 | -0.78 | 2.12 | 1.14 |
| 2017 | 0.76 | 1.94 | 0.81 | 1.91 | 0.59 | 1.94 | 0.81 |
| 2018 | -0.31 | 0.69 | -0.15 | -0.42 | -1.66 | 0.69 | -0.15 |
| 2019 | 0.36 | 1.67 | 0.64 | 1.38 | 0.21 | 1.67 | 0.64 |
| 2020 | 0.15 | -0.31 | -0.99 | 1.12 | 0.12 | -0.31 | -0.99 |
| 2021 | 0.49 | -0.11 | -1.14 | 0.88 | -0.08 | -0.11 | -1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.88

- Top 1% of name-days: 106% of the gross P&L (27% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.15% against 2.16%).
- Against the market: long side 0.95% a year (Sharpe 0.40), short side 1.19% (Sharpe 0.56; positive = its names lagged the market); long share 45%. Raw: long 4.54%, short -2.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.21% | 0.82 | 0.12 |
| mid | 18% | 0.39% | 0.27 | 0.13 |
| high | 26% | 0.56% | 0.36 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UVV@2004-01-02 | UVV | 0.158% | 7.3% | 353 |
| ASPS@2009-08-10 | ASPS | -0.154% | -7.2% | 486 |
| CRM@2004-06-23 | CRM | 0.134% | 6.2% | 111 |
| HIBB@2004-01-02 | HIBB | 0.128% | 5.9% | 47 |
| TJX@2004-01-02 | TJX | 0.121% | 5.6% | 129 |
| FL@2004-01-02 | FL | 0.103% | 4.8% | 101 |
| SCVL@2004-01-02 | SCVL | -0.093% | -4.3% | 12 |
| DY@2004-01-02 | DY | -0.093% | -4.3% | 80 |
| QSII@2004-01-02 | NXGN | -0.093% | -4.3% | 619 |
| NTNX@2016-09-30 | NTNX | 0.087% | 4.0% | 32 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-26 | CRM@2004-06-23 | CRM | 0.05782 | 26.0% | 1.5058% | 7.0% |  |
| 2018-05-24 | UVV@2004-01-02 | UVV | 0.04288 | 29.7% | 1.2744% | 5.9% |  |
| 2020-08-28 | NTNX@2016-09-30 | NTNX | 0.03083 | 29.2% | 0.8993% | 4.2% |  |
| 2013-08-21 | SPLS@2004-01-02 | SPLS | 0.05145 | -15.3% | -0.7867% | -3.7% |  |
| 2018-11-21 | FL@2004-01-02 | FL | 0.04956 | 14.9% | 0.7387% | 3.4% |  |
| 2018-05-25 | QSII@2004-01-02 | QSII | -0.05031 | 12.9% | -0.6485% | -3.0% |  |
| 2018-11-20 | JEC@2004-01-02 | JEC | -0.05824 | -10.8% | 0.6293% | 2.9% |  |
| 2018-11-20 | TGT@2004-01-02 | TGT | 0.05732 | -10.4% | -0.5983% | -2.8% |  |
| 2020-05-27 | BOOT@2014-10-30 | BOOT | -0.03838 | 15.3% | -0.5863% | -2.7% |  |
| 2020-05-26 | VSAT@2004-01-02 | VSAT | -0.04193 | 13.2% | -0.5551% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 13% of the gross P&L (18% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.68% against 2.68%).
- Against the market: long side 0.91% a year (Sharpe 0.30), short side 1.75% (Sharpe 0.58; positive = its names lagged the market); long share 34%. Raw: long 4.30%, short -1.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 2.09% | 0.86 | 0.10 |
| mid | 5% | 0.14% | 0.06 | 0.11 |
| high | 17% | 0.46% | 0.24 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.240% | -8.9% | 123 |
| AVII@2004-01-02 | SRPT | -0.177% | -6.6% | 98 |
| NMBL@2013-12-13 | NMBL | 0.157% | 5.9% | 2 |
| PRAA@2004-01-02 | PRAA | -0.149% | -5.5% | 128 |
| UVV@2004-01-02 | UVV | 0.145% | 5.4% | 76 |
| DKS@2004-01-02 | DKS | -0.140% | -5.2% | 15 |
| FOSL@2004-01-02 | FOSL | -0.138% | -5.1% | 89 |
| TJX@2004-01-02 | TJX | 0.122% | 4.5% | 32 |
| XRAY@2004-01-02 | XRAY | 0.120% | 4.5% | 139 |
| OFIX@2004-01-02 | OFIX | 0.117% | 4.4% | 99 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.03451 | 46.3% | 1.5969% | 6.0% |  |
| 2020-08-26 | CRM@2004-06-23 | CRM | 0.05782 | 26.0% | 1.5058% | 5.6% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.04227 | -35.0% | 1.4799% | 5.5% |  |
| 2018-05-24 | UVV@2004-01-02 | UVV | 0.04288 | 29.7% | 1.2744% | 4.8% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.02147 | -54.9% | 1.1779% | 4.4% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.01824 | -64.0% | -1.1677% | -4.4% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.02905 | 40.0% | -1.1617% | -4.3% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.03877 | -28.4% | -1.1012% | -4.1% |  |
| 2019-03-01 | XRAY@2004-01-02 | XRAY | 0.05826 | 17.6% | 1.0282% | 3.8% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.01925 | 50.9% | -0.9797% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | -0.00 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **62,834**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
