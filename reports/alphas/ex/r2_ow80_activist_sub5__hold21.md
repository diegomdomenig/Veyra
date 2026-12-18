# r2_ow80_activist_sub5__hold21

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; only the first 21 sessions after each 13F report.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.85 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.30 / -0.74 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.23 / -0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -807% / 35% / -211% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -0.95 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.39 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / -0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | -0.09 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.85 | -0.88 |
| residual Sharpe after momentum and reversal | -0.30 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.23 | -0.04 |
| rank IC x 100 | -0.24 | -0.30 |
| IC t-stat | -0.95 | -1.41 |
| P&L t-stat, gross, unsmoothed | -2.39 | -2.49 |
| Sharpe, gross, best-net half-life | -0.25 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.27 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.25 | **-0.30** | -0.07 | 0.08 | 0.03 |
| unsmoothed (h0) | -0.85 | -0.74 | -0.05 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.09 | 0.06 | -0.06 | 0.12 | -0.14 | -0.10 | -0.10 | 0.04 | 0.04 | 0.15 | 0.14 | 0.19 | -0.02 | 0.09 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | -0.85 | -3.91% | 1.10% | 8.7% |
| 2 | -0.99 | -0.63 | -2.87% | 0.91% | 7.2% |
| 5 | -0.64 | -0.31 | -1.96% | 0.86% | 6.8% |
| 10 | -0.99 | -0.68 | -3.01% | 0.75% | 6.0% |
| 20 | -0.70 | -0.44 | -2.03% | 0.51% | 4.0% |
| 40 | -0.48 | -0.25 | -1.17% | 0.31% | 2.5% |
| 60 | -0.50 | -0.26 | -1.14% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.31 | -0.34 | -0.46 | -0.34 | -0.41 | -0.10 | -0.29 | -0.17 | -0.36 | -0.41 | -0.23 | -0.13 | -0.10 | -0.19 | -0.32 | -0.30 | -0.41 | -0.43 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.31 | -0.55 | 0.26 | -0.26 | -0.31 | -0.55 |
| 2013 | -0.13 | 1.09 | 0.85 | -0.76 | -1.40 | 1.09 | 0.85 |
| 2014 | -0.33 | -0.35 | -0.64 | -0.91 | -1.42 | -0.35 | -0.64 |
| 2015 | -0.38 | -0.95 | -1.21 | -1.26 | -1.61 | -0.95 | -1.21 |
| 2016 | 0.67 | 0.29 | 0.08 | -1.46 | -1.82 | 0.29 | 0.08 |
| 2017 | -0.20 | -1.38 | -1.63 | -0.11 | -0.48 | -1.38 | -1.63 |
| 2018 | 0.09 | -0.31 | -0.54 | -1.40 | -1.65 | -0.31 | -0.54 |
| 2019 | -0.09 | -0.06 | -0.29 | -1.23 | -1.61 | -0.06 | -0.29 |
| 2020 | -0.84 | -0.89 | -1.08 | -1.30 | -1.57 | -0.89 | -1.08 |
| 2021 | -1.00 | 0.47 | 0.24 | 0.10 | -0.37 | 0.47 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.25

- Top 1% of name-days: -807% of the gross P&L (35% of the absolute contributions); top 10 names: -211%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.55% against -0.60%).
- Against the market: long side -0.08% a year (Sharpe -0.03), short side -0.52% (Sharpe -0.47; positive = its names lagged the market); long share 14%. Raw: long 7.78%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | -0.73% | -0.46 | 0.21 |
| mid | 75% | -0.45% | -0.31 | 0.29 |
| high | -97% | 0.59% | 0.32 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.297% | -49.3% | 2517 |
| VG@2006-05-24 | VG | 0.232% | -38.6% | 1476 |
| MGG@2004-01-02 | MGM | 0.227% | -37.7% | 2517 |
| PETD@2004-01-02 | PDCE | 0.211% | -35.1% | 2517 |
| GME@2004-01-02 | GME | -0.182% | 30.3% | 2249 |
| ACHC@2011-11-01 | ACHC | 0.172% | -28.5% | 2246 |
| URI@2004-01-02 | URI | 0.167% | -27.8% | 2517 |
| BK@2004-01-02 | BK | 0.161% | -26.7% | 2517 |
| RYAM@2014-06-30 | RYAM | -0.157% | 26.1% | 871 |
| AIZ@2004-02-05 | AIZ | 0.144% | -24.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01477 | 92.8% | 1.3698% | -22.8% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.02612 | 27.0% | 0.7051% | -11.7% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01372 | 43.4% | 0.5961% | -9.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00410 | 134.8% | -0.5526% | 9.2% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.01251 | -43.6% | -0.5457% | 9.1% |  |
| 2013-05-23 | HPQ@2004-01-02 | HPQ | 0.03161 | 17.1% | 0.5405% | -9.0% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.01628 | 33.1% | 0.5392% | -9.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00706 | 74.6% | 0.5263% | -8.8% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.01549 | -33.6% | -0.5205% | 8.7% |  |
| 2012-08-17 | CKP@2004-01-02 | CKP | 0.02386 | 21.5% | 0.5133% | -8.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.85

- Top 1% of name-days: 10% of the gross P&L (47% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe -0.84 (return a year -2.65% against -2.69%).
- Against the market: long side -3.18% a year (Sharpe -0.93), short side 0.50% (Sharpe 0.37; positive = its names lagged the market); long share 119%. Raw: long 0.62%, short -3.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -0.54% | -0.30 | 0.11 |
| mid | 52% | -1.39% | -0.62 | 0.14 |
| high | 28% | -0.76% | -0.40 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DECK@2004-01-02 | DECK | -0.602% | 22.4% | 1213 |
| SC@2014-01-23 | SC | -0.346% | 12.9% | 756 |
| PKw@2016-12-13 | PK | -0.346% | 12.9% | 432 |
| PETD@2004-01-02 | PDCE | -0.342% | 12.7% | 1213 |
| BHE@2004-01-02 | BHE | -0.275% | 10.2% | 1213 |
| PCG@2004-01-02 | PCG | -0.225% | 8.4% | 1213 |
| AAP@2004-01-02 | AAP | -0.188% | 7.0% | 1213 |
| HPQ@2004-01-02 | HPQ | 0.180% | -6.7% | 1213 |
| TGTX@2013-05-30 | TGTX | 0.168% | -6.3% | 686 |
| MGG@2004-01-02 | MGM | -0.166% | 6.2% | 1213 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-13 | DECK@2004-01-02 | DECK | 0.40301 | -5.4% | -2.1713% | 8.1% |  |
| 2015-11-11 | DECK@2004-01-02 | DECK | 0.37604 | -5.4% | -2.0222% | 7.5% |  |
| 2015-11-13 | DECK@2004-01-02 | DECK | 0.36833 | -5.0% | -1.8553% | 6.9% |  |
| 2020-03-19 | SC@2014-01-23 | SC | 0.40204 | -4.6% | -1.8442% | 6.9% |  |
| 2018-04-26 | BHE@2004-01-02 | BHE | 0.18747 | -9.5% | -1.7796% | 6.6% |  |
| 2017-08-01 | TIVO@2004-01-02 | TIVO | 0.27998 | -5.6% | -1.5713% | 5.9% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | 0.04965 | -30.7% | -1.5231% | 5.7% |  |
| 2017-01-30 | THC@2004-01-02 | THC | 0.28787 | -5.0% | -1.4322% | 5.3% |  |
| 2018-05-16 | TIVO@2004-01-02 | TIVO | 0.16962 | 7.6% | 1.2953% | -4.8% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.02722 | 40.9% | 1.1122% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | -0.55 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **71,493**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
