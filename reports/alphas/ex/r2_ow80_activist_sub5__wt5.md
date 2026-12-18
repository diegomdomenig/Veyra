# r2_ow80_activist_sub5__wt5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; book weight w >= 5% (conviction).

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.13 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -951% / 41% / -359% |
| rank IC (1 session ahead), mean | -0.0055 |
| IC information ratio, annualised | -0.91 |
| IC t-stat (Newey-West, 10 lags) | -3.07 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0078 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.41 | -0.23 |
| residual Sharpe after momentum and reversal | -0.19 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.13 | 0.05 |
| rank IC x 100 | -0.55 | -0.04 |
| IC t-stat | -3.07 | -0.23 |
| P&L t-stat, gross, unsmoothed | -1.36 | -0.72 |
| Sharpe, gross, best-net half-life | -0.18 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.18 | **-0.19** | -0.10 | 0.07 | 0.03 |
| unsmoothed (h0) | -0.41 | -0.42 | -0.11 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.10 | 0.06 | -0.05 | 0.07 | -0.16 | -0.08 | -0.10 | 0.04 | 0.06 | 0.14 | 0.16 | 0.16 | -0.05 | 0.08 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.41 | -2.33% | 0.56% | 4.5% |
| 2 | -0.63 | -0.43 | -2.27% | 0.48% | 3.8% |
| 5 | -0.61 | -0.42 | -2.18% | 0.44% | 3.5% |
| 10 | -0.58 | -0.39 | -2.01% | 0.41% | 3.2% |
| 20 | -0.51 | -0.33 | -1.70% | 0.37% | 2.9% |
| 40 | -0.42 | -0.23 | -1.28% | 0.33% | 2.6% |
| 60 | -0.37 | -0.18 | -1.08% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.55 | -0.59 | -0.59 | -0.63 | -0.62 | -0.62 | -0.63 | -0.63 | -0.61 | -0.58 | -0.59 | -0.59 | -0.54 | -0.56 | -0.58 | -0.63 | -0.66 | -0.66 | -0.65 | -0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.69 | -0.56 | -0.78 | -0.84 | -1.08 | -0.56 | -0.78 |
| 2013 | -0.24 | 0.07 | -0.12 | -0.13 | -0.38 | 0.07 | -0.12 |
| 2014 | -0.69 | 0.53 | 0.31 | 0.18 | -0.08 | 0.53 | 0.31 |
| 2015 | -0.82 | -0.81 | -1.04 | -0.48 | -0.75 | -0.81 | -1.04 |
| 2016 | -0.28 | 0.61 | 0.42 | -0.18 | -0.39 | 0.61 | 0.42 |
| 2017 | -0.64 | -0.96 | -1.16 | -0.61 | -0.85 | -0.96 | -1.16 |
| 2018 | -0.67 | -0.22 | -0.41 | -1.37 | -1.60 | -0.22 | -0.41 |
| 2019 | -0.31 | -0.37 | -0.58 | -0.56 | -0.80 | -0.37 | -0.58 |
| 2020 | -0.86 | -0.25 | -0.40 | -0.23 | -0.40 | -0.25 | -0.40 |
| 2021 | -0.32 | 0.03 | -0.15 | -0.17 | -0.38 | 0.03 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.18

- Top 1% of name-days: -951% of the gross P&L (41% of the absolute contributions); top 10 names: -359%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.38% against -0.52%).
- Against the market: long side 0.11% a year (Sharpe 0.03), short side -0.62% (Sharpe -0.44; positive = its names lagged the market); long share -21%. Raw: long 7.96%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | -0.58% | -0.30 | 0.20 |
| mid | 135% | -0.70% | -0.38 | 0.27 |
| high | -146% | 0.76% | 0.33 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.445% | -85.3% | 2517 |
| VG@2006-05-24 | VG | 0.363% | -69.5% | 1490 |
| MGG@2004-01-02 | MGM | 0.357% | -68.3% | 2517 |
| URI@2004-01-02 | URI | 0.297% | -57.0% | 2517 |
| GME@2004-01-02 | GME | -0.295% | 56.5% | 2285 |
| PETD@2004-01-02 | PDCE | 0.284% | -54.4% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.260% | -49.8% | 2266 |
| RYAM@2014-06-30 | RYAM | -0.221% | 42.4% | 881 |
| ACM@2007-05-10 | ACM | 0.192% | -36.8% | 2517 |
| STT@2004-01-02 | STT | 0.191% | -36.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01416 | 92.8% | 1.3139% | -25.2% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.03809 | 27.0% | 1.0283% | -19.7% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.02063 | 43.4% | 0.8965% | -17.2% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.02604 | 33.1% | 0.8622% | -16.5% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.01931 | -44.6% | -0.8619% | 16.5% |  |
| 2013-05-23 | HPQ@2004-01-02 | HPQ | 0.04960 | 17.1% | 0.8481% | -16.3% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.02514 | -33.6% | -0.8451% | 16.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00587 | 134.8% | -0.7916% | 15.2% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.02079 | -36.4% | -0.7566% | 14.5% |  |
| 2020-10-30 | ACHC@2011-11-01 | ACHC | 0.03148 | 23.0% | 0.7245% | -13.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: -267% of the gross P&L (48% of the absolute contributions); top 10 names: -122%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -1.28% against -1.52%).
- Against the market: long side -1.19% a year (Sharpe -0.30), short side -0.34% (Sharpe -0.19; positive = its names lagged the market); long share 78%. Raw: long 6.68%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | -0.89% | -0.40 | 0.21 |
| mid | 93% | -1.42% | -0.51 | 0.28 |
| high | -52% | 0.79% | 0.28 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.358% | -23.5% | 2517 |
| VG@2006-05-24 | VG | 0.317% | -20.9% | 1490 |
| URI@2004-01-02 | URI | 0.301% | -19.8% | 2517 |
| HAR@2004-01-02 |  | 0.299% | -19.7% | 1321 |
| LAZ@2005-05-05 | LAZ | 0.283% | -18.6% | 2517 |
| HPQ@2004-01-02 | HPQ | 0.270% | -17.8% | 2517 |
| USFD@2016-05-26 | USFD | 0.254% | -16.7% | 1155 |
| TEX@2004-01-02 | TEX | -0.242% | 15.9% | 2517 |
| ACM@2007-05-10 | ACM | 0.240% | -15.8% | 2517 |
| RYAM@2014-06-30 | RYAM | -0.231% | 15.2% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.03856 | -42.7% | -1.6475% | 10.9% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.03742 | 40.9% | 1.5288% | -10.1% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.03161 | 43.4% | 1.3734% | -9.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01836 | 74.6% | 1.3697% | -9.0% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.02660 | -48.2% | -1.2831% | 8.5% |  |
| 2020-09-10 | PETD@2004-01-02 | PDCE | 0.05416 | -21.3% | -1.1519% | 7.6% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.03157 | -36.4% | -1.1490% | 7.6% |  |
| 2020-11-09 | USFD@2016-05-26 | USFD | 0.03714 | 28.9% | 1.0752% | -7.1% |  |
| 2016-11-14 | HAR@2004-01-02 | HAR | 0.04013 | 25.2% | 1.0105% | -6.7% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.03712 | 27.0% | 1.0024% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.51 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **71,423**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
