from veyra.research import slots
slots.acquire_slot()
from veyra.research.intraday import events as E
from veyra.research.intraday.alphas import news as N
o = N.opens_with_context()
ev = N.earnings_open_book(o)
print(ev.height, ev.group_by("leg").len())
r = E.run(N.as_signal(ev), E.Spec(exit="close", hedge="SPY"), name="news_earnings_open_book_close")
print(r)
print(r.by_year)
E.log_run(r, "news", "J3 earnings open book via events.run (verification)", {"big": 8, "vol": 6, "small": 4})
