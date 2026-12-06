Fixed a cached ``rruleset`` reporting no occurrences at all after a call to
``rrule``, ``rdate``, ``exrule`` or ``exdate`` made while one of its iterators
was still partway through. Such an iterator marked the new, empty cache as
complete and stored the length of the set as it was before the change.
Reported and fixed by @varun3257
