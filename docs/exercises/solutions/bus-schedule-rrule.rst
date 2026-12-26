:orphan:

Constructing a bus schedule: Solution
=====================================

The two rules cover different days but share a starting date. An
``rruleset`` combines them into a single ordered schedule.

For the service change, first collect the departures within that day.
Calling ``exdate()`` for those departures changes only that date, not every
Wednesday. Calling ``rdate()`` then adds the replacement departure.

.. include:: bus_schedule_solution.py
   :code: python3

Return to the :ref:`bus schedule exercise <bus-schedule-exercise>`.

This exercise is adapted from the bus schedule example in the ``rruleset``
section of `Paul Ganssle's PyGotham slides
<https://pganssle.github.io/pygotham-2016-dateutil-talk/>`_.
