# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Compatibility import: ``marina_rules._lookup`` is ``marina_rules_core._lookup``."""
import sys

import marina_rules_core._lookup

sys.modules[__name__] = marina_rules_core._lookup
