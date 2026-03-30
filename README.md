# Improving NPC Dialogue with LLMs: Separating Narrative Flow from Dialogue Generation

This repo contains the source code associated with the paper _Improving NPC Dialogue with LLMs: Separating Narrative Flow from Dialogue Generation_, where I replicated the game [Facade](https://www.playablstudios.com/facade) using GPT-4o, ElevenLabs, Audio2Face, Unreal Engine 5, and a Flask Python server. 

📁 **The complete src folder with the complete Unreal 5 project can be found [here](https://e.pcloud.link/publink/show?code=XZEx6CZJjrCAft1rohTltQVr92cn81LPcY7).** 📁

📹 A trailer of this game can be found [here](https://drive.google.com/file/d/1phJvLcm62Q0z8fDLZr3g4dqnZZ1ELMVm/view?usp=sharing)! 📹

**Figures** related to the research presented in the paper can be found in the [figures](./figures/) folder.

**Prompts** mentioned in the paper for the Game Manager and the Dialogue Agent can be found in the [speechserver](./src/metahuman-speechserver/speechserver/speechserver/autogen_chat.py) folder.

In this repo, the complete code for the server and the Audio2Face files can be found in the [metahuman-speechserver folder](./src/metahuman-speechserver/). The Unreal Engine project could not be uploaded to due the project size. Explanations on the code/UE project and how to run the game can be found in the [src README file](./src/README.md).

The master's thesis associated with this work can be found in the [ETH Research Collection](https://www.research-collection.ethz.ch/handle/20.500.11850/695280). 

## Abstract

Non-Player Characters (NPCs) drive narrative progression in video games, but conventional dialogue systems built on fixed dialogue trees offer little flexibility and fail to respond meaningfully to open-ended player input. In this work, we investigate a system where multiple independent LLMs separately manage narrative flow and generate responsive dialogue in a game inspired by Façade. We implemented a proof-of-concept demo and conducted a user study with 28 participants. The majority rated the LLM-driven dialogue as more consistent, realistic, engaging, and interactive than a pre-scripted baseline. Our results suggest that separating story control from dialogue generation significantly enhances player-NPC interactions.