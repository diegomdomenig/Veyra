# Notebook: holders (who holds, buys, sells and shorts a stock)

Newest cycle last. Gross, neutral to industry, beta, volatility and size, close to close, unless said. "Own scorer" = my copy of the lab's steps (`hs.py`, scratch folder `round1/holders`), flat costs of 3.5 bp a side plus borrowing (0.5% a year, 4% for stocks with short interest of 15% of the shares or 10 days of volume, known from 2018). "09-11" are the years before the lab's window, October 2009 to 2011: nobody has looked at them, so they are a small fresh test.

## What I believe now

(filled in at the end of each cycle)

## Cycle 1: do they trade because they want to, or because they must?

**Before the start.** #377 (shift to hedge funds) uses holdings 48 days after the quarter. In February 2015 the last day for filing fell on a Tuesday after a holiday, and half of the hedge funds (306 of 687) are missing with that rule: the "shift" of two quarters is an artefact there. With 50 days all are in. I use 50 days and, for every change, only filers present in both quarters, without lines marked as suspect or larger than half of the company.

**Question.** A fund that gets money buys more of what it has; one that loses money sells what it has. Nobody has an opinion then. The rest of its trades are chosen. Are chosen trades followed by prices, and forced ones undone?
**How.** For each filer: flow = net purchases in the quarter over the value held before (bounded at 50%). Forced trade in a stock = flow times what it held. Chosen = the change of its shares less the forced part. Summed over the filers of a kind, over the shares all institutions held before. Kinds as known at the time: hedge and private funds (HF), advisers of mutual funds (MF), other advisers (OT), no adviser matched, mostly banks, insurers, the giants (NA). "Fast": above the median of turnover over its last four quarters.
**Expected.** (1) HF chosen 0.8 or more, HF forced zero or below. (2) What all are forced to do is undone: sold, 0.4, strongest in MF. (3) Chosen trades of MF and OT: nothing. (4) Fast funds' choices say more than slow ones'.
**Wrong if** HF forced is as good as HF chosen: then it is not knowledge but the style of stock such funds own.

