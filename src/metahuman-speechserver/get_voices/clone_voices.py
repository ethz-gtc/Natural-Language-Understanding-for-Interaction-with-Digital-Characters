# SPDX-License-Identifier: MIT
# © 2024-2026 ETH Zurich and other contributors, see AUTHORS.txt for details

from elevenlabs.client import ElevenLabs
from elevenlabs import save

client = ElevenLabs(
  api_key="ELEVEN_API_KEY", # Defaults to ELEVEN_API_KEY
)

voice = client.clone(
    name="Grace",
    description="The female voice from Facade, bright and pleasant.", # Optional
    files=["audiofiles here"],
)

print("*** The generated voice: ***")
print(voice)

audio = client.generate(text="Hi! I'm a cloned voice!", voice=voice)

#play(audio)
# saves audio to file
save(audio, "grace-sample-file.mp3")
