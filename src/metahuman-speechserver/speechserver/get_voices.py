# SPDX-License-Identifier: MIT
# © 2024-2026 ETH Zurich and other contributors, see AUTHORS.txt for details

from speechserver import elevenlabs_wrapper as el

# Standalone test:
if __name__ == '__main__':
    el.get_voices()
