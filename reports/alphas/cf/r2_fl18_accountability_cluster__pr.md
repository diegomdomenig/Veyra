# r2_fl18_accountability_cluster__pr

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only 5.02 filings with a press-release item (7.01 or 8.01), more often a senior departure than a pay arrangement; held flat for 126 sessions.

Family FL, catalogue idea FL18; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.46** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.46 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.56 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 118% / 41% / 111% |
| rank IC (1 session ahead), mean | -0.0145 |
| IC information ratio, annualised | -1.40 |
| IC t-stat (Newey-West, 10 lags) | -2.23 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.31 |
| Sharpe, net, traded one session later | 1.26 |
| Sharpe, net of the cost model ($100M) | 0.97 |
| annual return, net of 5 bps | 5.69% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -2.16% / 8.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.46 | 1.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.74 | 0.89 |
| residual Sharpe after momentum and reversal | 1.46 | 1.65 |
| Sharpe, gross, returns clipped at ±30% | 1.56 | 1.41 |
| rank IC x 100 | -1.45 | -0.36 |
| IC t-stat | -2.23 | -0.90 |
| P&L t-stat, gross, unsmoothed | 0.92 | 1.09 |
| Sharpe, gross, best-net half-life | 1.46 | 1.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.31 | 1.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.46 | **1.46** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.74 | 0.75 | -0.04 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.18 | -0.08 | -0.07 | -0.19 | -0.03 | -0.02 | -0.09 | 0.15 | 0.04 | 0.09 | 0.17 | 0.11 | -0.02 | 0.10 | 1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 0.74 | 2.92% | 0.71% | 5.6% |
| 2 | 0.61 | 0.77 | 3.22% | 0.58% | 4.6% |
| 5 | 0.63 | 0.78 | 3.29% | 0.54% | 4.2% |
| 10 | 0.61 | 0.76 | 3.10% | 0.50% | 4.0% |
| 20 | 0.76 | 0.91 | 3.69% | 0.47% | 3.8% |
| 40 | 1.10 | 1.26 | 5.00% | 0.45% | 3.6% |
| 60 | 1.31 | 1.46 | 5.69% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.45 | -1.37 | -1.31 | -1.35 | -1.35 | -1.37 | -1.41 | -1.37 | -1.33 | -1.36 | -1.29 | -1.23 | -1.30 | -1.25 | -1.24 | -1.18 | -1.19 | -1.17 | -1.20 | -1.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -2.10 | 1.06 | 0.91 | -0.10 | -0.29 | 1.06 | 0.91 |
| 2023 | -0.79 | 1.99 | 1.82 | 1.52 | 1.34 | 1.99 | 1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.46

- Top 1% of name-days: 118% of the gross P&L (41% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe 1.56 (return a year 6.50% against 6.37%).
- Against the market: long side -2.16% a year (Sharpe -0.58), short side 8.50% (Sharpe 1.46; positive = its names lagged the market); long share -34%. Raw: long -1.27%, short 7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 4.22% | 1.49 | 0.41 |
| mid | 20% | 1.30% | 0.50 | 0.34 |
| high | 13% | 0.85% | 0.38 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 1.686% | 26.5% | 20 |
| CUTR@2004-03-31 | CUTR | 1.336% | 21.0% | 461 |
| PTAC@2020-01-13 | PRCH | 1.190% | 18.7% | 83 |
| DMYI@2021-01-04 | IONQ | 0.941% | 14.8% | 418 |
| APPY@2007-08-28 | RIOT | 0.922% | 14.5% | 421 |
| MCAC@2020-08-31 | PLBY | 0.893% | 14.0% | 168 |
| FMCI@2018-09-12 | TTCF | 0.886% | 13.9% | 189 |
| TGI@2004-01-02 | TGI | -0.793% | -12.4% | 501 |
| SMCI@2007-03-29 | SMCI | -0.739% | -11.6% | 376 |
| SPWRA@2008-09-30 | SPWR | 0.731% | 11.5% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.01977 | 66.5% | -1.3145% | -10.4% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.02294 | -44.3% | 1.0165% | 8.0% |  |
| 2022-10-17 | RICE@2020-12-14 | LFG | -0.01512 | 54.1% | -0.8187% | -6.5% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.02266 | 32.0% | -0.7241% | -5.7% |  |
| 2023-12-21 | TGI@2004-01-02 | TGI | -0.02117 | 32.9% | -0.6970% | -5.5% |  |
| 2022-08-12 | OLO@2021-03-17 | OLO | -0.01688 | -36.4% | 0.6146% | 4.9% |  |
| 2023-08-09 | ARRY@2020-10-15 | ARRY | -0.02452 | 24.0% | -0.5896% | -4.7% |  |
| 2023-09-25 | PSAC@2020-09-02 | FFIE | -0.02295 | -24.2% | 0.5562% | 4.4% |  |
| 2023-09-07 | PSAC@2020-09-02 | FFIE | -0.02248 | -23.7% | 0.5333% | 4.2% |  |
| 2023-12-08 | MDRX@2004-01-02 | MDRX | -0.02356 | -20.0% | 0.4715% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 188% of the gross P&L (49% of the absolute contributions); top 10 names: 137%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 3.69% against 3.88%).
- Against the market: long side -2.92% a year (Sharpe -0.78), short side 6.83% (Sharpe 1.06; positive = its names lagged the market); long share -75%. Raw: long -2.01%, short 5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 124% | 4.83% | 1.32 | 0.41 |
| mid | 21% | 0.81% | 0.26 | 0.34 |
| high | -45% | -1.76% | -0.78 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUTR@2004-03-31 | CUTR | 2.024% | 52.1% | 461 |
| PSAC@2020-09-02 | FFIE | 1.721% | 44.3% | 20 |
| ARQT@2020-01-31 | ARQT | 1.238% | 31.9% | 251 |
| TGI@2004-01-02 | TGI | -1.205% | -31.0% | 501 |
| SMCI@2007-03-29 | SMCI | -1.180% | -30.4% | 376 |
| SPWRA@2008-09-30 | SPWR | 1.155% | 29.7% | 461 |
| ARRY@2020-10-15 | ARRY | -1.071% | -27.6% | 501 |
| PTAC@2020-01-13 | PRCH | 1.044% | 26.9% | 83 |
| DMYI@2021-01-04 | IONQ | 0.836% | 21.5% | 418 |
| APPY@2007-08-28 | RIOT | 0.776% | 20.0% | 421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.02700 | 66.5% | -1.7951% | -23.2% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.02312 | -57.7% | 1.3344% | 17.3% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.02337 | -44.3% | 1.0354% | 13.4% |  |
| 2023-12-21 | TGI@2004-01-02 | TGI | -0.02396 | 32.9% | -0.7889% | -10.2% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.02388 | 32.0% | -0.7630% | -9.9% |  |
| 2023-02-23 | GSHD@2018-04-27 | GSHD | -0.04449 | 16.0% | -0.7118% | -9.2% |  |
| 2023-02-01 | PTON@2019-09-26 | PTON | -0.02509 | 26.5% | -0.6656% | -8.6% |  |
| 2023-11-03 | DOCN@2021-03-24 | DOCN | -0.03950 | 16.6% | -0.6567% | -8.5% |  |
| 2023-11-02 | ADT@2018-01-19 | ADT | -0.03940 | 16.5% | -0.6496% | -8.4% |  |
| 2023-03-03 | LPSN@2004-01-02 | LPSN | -0.03294 | 19.4% | -0.6396% | -8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.71 | -1.17 | -1.07 |

## Trials

Trials in this window, every evaluation counted: **876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
