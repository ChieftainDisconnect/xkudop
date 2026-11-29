# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""Compatibility import: ``marina_rules._contracts`` is ``marina_rules_core._contracts``."""
import sys

import marina_rules_core._contracts

sys.modules[__name__] = marina_rules_core._contracts
