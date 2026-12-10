``tz.gettz`` no longer replaces spaces with underscores in the ``TZPATH`` entry
it has joined a key onto, only in the key itself, so a zone is never read from a
directory beside a ``TZPATH`` entry whose name has a space in it. Reported and
fixed by @varun3257
