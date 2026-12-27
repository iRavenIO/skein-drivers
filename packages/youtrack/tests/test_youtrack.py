"""The contract suite over the fake."""

import functools

from skein.testing import contract_suite

from skein_drivers_youtrack import ScriptedYouTrack, YouTrack

# contract_suite returns a test class; pytest collects it by its name.
TestYouTrack = contract_suite(YouTrack, functools.cache(lambda: ScriptedYouTrack(empty=True)))
