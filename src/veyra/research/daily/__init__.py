"""The slow daily book, frozen on 2012-2023: ten scores, their plain mean, three ways to hold it.

- ``scores``: the members of the book, as functions of the context of a decision at 15:30 or 15:45, and
  their list (``scores.VERSIONS``);
- ``book``: how they are prepared and mixed, and the books P0 (``Full``), P5 (``Few``) and P6 (``Band``);
- ``market``: prices, costs, what can be borrowed;
- ``simulate``: a book traded on past sessions;
- ``run``: all of it: ``python -m veyra.research.daily history``, ``today`` and ``holdout``.

The rule, its numbers and what counts as support or failure later: docs/alpha_research/daily1/book_freeze.md.
"""
