# r2_ea19_streak_break__k6_sz

EA19: the first miss after a run of K >= 4 consensus EPS beats scores -min(K, 8)/8, the first beat after K >= 3 misses +min(K, 8)/8 (K counts at most 16 earlier releases), from the release's known session, against 0 for the rest of the universe; beat runs of K >= 6 only, times min(|SZ|, 3); held 42 sessions (the catalogue's expected best).

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.49 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.03 / -0.53 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.11 / -0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1479% / 36% / 326% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0040 / -1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.59 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 64% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.11 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.49 | -0.34 |
| residual Sharpe after momentum and reversal | 0.03 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.13 |
| rank IC x 100 | 0.45 | 0.19 |
| IC t-stat | 2.12 | 1.00 |
| P&L t-stat, gross, unsmoothed | -1.59 | -1.10 |
| Sharpe, gross, best-net half-life | 0.06 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.11 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.06 | **0.03** | 0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.49 | -0.53 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | 0.11 | -0.03 | -0.02 | 0.06 | 0.03 | -0.03 | -0.10 | 0.03 | -0.02 | 0.05 | -0.06 | 0.07 | 0.03 | 0.05 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.49 | -2.35% | 1.05% | 8.3% |
| 2 | -0.90 | -0.49 | -2.12% | 0.80% | 6.3% |
| 5 | -0.81 | -0.43 | -1.91% | 0.70% | 5.6% |
| 10 | -0.48 | -0.17 | -1.16% | 0.54% | 4.3% |
| 20 | -0.21 | 0.06 | -0.48% | 0.41% | 3.3% |
| 40 | -0.25 | 0.02 | -0.52% | 0.35% | 2.7% |
| 60 | -0.37 | -0.10 | -0.72% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.48 | 0.53 | 0.52 | 0.61 | 0.52 | 0.51 | 0.52 | 0.59 | 0.61 | 0.47 | 0.50 | 0.42 | 0.45 | 0.47 | 0.50 | 0.40 | 0.47 | 0.46 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.26 | -1.01 | -1.17 | 0.31 | -0.05 | -1.01 | -1.17 |
| 2014 | 1.31 | 0.26 | -0.09 | -0.28 | -0.85 | 0.26 | -0.09 |
| 2015 | 0.30 | -1.11 | -1.39 | -0.07 | -0.63 | -1.11 | -1.39 |
| 2016 | -0.38 | 0.18 | -0.12 | 0.08 | -0.45 | 0.18 | -0.12 |
| 2017 | 0.38 | -1.21 | -1.55 | -1.48 | -2.18 | -1.21 | -1.55 |
| 2018 | 0.60 | -0.19 | -0.48 | -1.01 | -1.60 | -0.19 | -0.48 |
| 2019 | 1.31 | 0.64 | 0.32 | 1.09 | 0.47 | 0.64 | 0.32 |
| 2020 | -0.38 | 0.75 | 0.48 | -1.83 | -2.31 | 0.75 | 0.48 |
| 2021 | 0.58 | 1.65 | 1.38 | -0.74 | -1.26 | 1.65 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.06

- Top 1% of name-days: 1479% of the gross P&L (36% of the absolute contributions); top 10 names: 326%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.25% against 0.14%).
- Against the market: long side 0.20% a year (Sharpe 0.10), short side -0.07% (Sharpe -0.04; positive = its names lagged the market); long share 152%. Raw: long 6.10%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -170% | -0.24% | -0.16 | 0.28 |
| mid | 61% | 0.09% | 0.05 | 0.28 |
| high | 209% | 0.29% | 0.23 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.167% | 119.3% | 588 |
| X@2004-01-02 | X | 0.129% | 92.0% | 2114 |
| BCEI@2011-12-15 |  | -0.116% | -82.9% | 1418 |
| OSUR@2004-01-02 | OSUR | -0.115% | -82.2% | 1177 |
| BWLD@2004-01-02 |  | 0.105% | 74.9% | 1147 |
| MDCO@2004-01-02 |  | 0.102% | 72.7% | 1631 |
| SZI@2004-05-12 | XPO | 0.093% | 66.1% | 2114 |
| HRIw@2016-06-20 | HRI | 0.092% | 66.1% | 1133 |
| ESPR@2013-06-26 | ESPR | -0.088% | -63.1% | 1762 |
| PCR@2004-01-02 | TPC | 0.088% | 62.8% | 2114 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-10 | BW@2015-07-01 | BW | 0.00960 | -72.3% | -0.6943% | -49.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00986 | 65.4% | -0.6452% | -46.2% |  |
| 2015-12-08 | TXMD@2013-04-23 | TXMD | 0.01373 | 38.7% | 0.5319% | 38.1% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | 0.01010 | 50.9% | 0.5144% | 36.8% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | 0.01011 | -49.7% | -0.5022% | -35.9% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | -0.00995 | 50.1% | -0.4983% | -35.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00601 | 74.1% | -0.4457% | -31.9% |  |
| 2019-01-07 | LJPC@2004-01-02 | LJPC | 0.00859 | -50.2% | -0.4309% | -30.8% |  |
| 2021-03-01 | CATS@2017-04-26 | OTRK | 0.00909 | -46.4% | -0.4213% | -30.1% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.01058 | -39.7% | 0.4196% | 30.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.49

- Top 1% of name-days: -34% of the gross P&L (45% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -1.04% against -1.14%).
- Against the market: long side -0.27% a year (Sharpe -0.13), short side -0.87% (Sharpe -0.48; positive = its names lagged the market); long share 24%. Raw: long 4.46%, short -5.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | -0.91% | -0.57 | 0.21 |
| mid | 62% | -0.71% | -0.41 | 0.21 |
| high | -42% | 0.48% | 0.38 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.135% | -11.8% | 1611 |
| CVT@2013-08-09 |  | -0.125% | 10.9% | 222 |
| OSUR@2004-01-02 | OSUR | -0.115% | 10.1% | 934 |
| X@2004-01-02 | X | 0.109% | -9.5% | 1611 |
| LXU@2004-01-02 | LXU | 0.102% | -8.9% | 875 |
| AGIO@2013-07-24 | AGIO | 0.100% | -8.8% | 1460 |
| KPTI@2013-11-06 | KPTI | -0.093% | 8.2% | 1328 |
| TTPH@2013-03-20 | TTPH | 0.086% | -7.5% | 242 |
| BOKF@2004-01-02 | BOKF | 0.083% | -7.3% | 1611 |
| ESPR@2013-06-26 | ESPR | -0.081% | 7.1% | 1379 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.01714 | 65.4% | -1.1212% | 9.8% |  |
| 2019-10-04 | AVYA@2018-01-17 | AVYA | 0.02582 | 30.7% | 0.7936% | -7.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00949 | 74.1% | -0.7037% | 6.2% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00826 | 78.7% | 0.6503% | -5.7% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | 0.03194 | 18.5% | 0.5914% | -5.2% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00861 | 65.2% | 0.5613% | -4.9% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00846 | 60.8% | 0.5148% | -4.5% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00844 | -60.5% | 0.5111% | -4.5% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.01445 | -33.8% | -0.4878% | 4.3% |  |
| 2021-04-23 | GEB@2004-01-02 | INO | 0.01872 | -25.0% | -0.4676% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.33 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **48,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
