# free signals: https://194-242-56-10.sslip.io/m/gh
"""Compatibility import: ``marina_rules._tracking`` is ``marina_rules_core._tracking``."""
import sys

import marina_rules_core._tracking

sys.modules[__name__] = marina_rules_core._tracking
