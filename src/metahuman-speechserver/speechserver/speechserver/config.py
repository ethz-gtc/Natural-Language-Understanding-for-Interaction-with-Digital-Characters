# SPDX-License-Identifier: MIT
# © 2024-2026 ETH Zurich and other contributors, see AUTHORS.txt for details

from dotmap import DotMap
import json

config = None
with open('./config.json') as f:
    config = DotMap(json.loads(f.read()))
