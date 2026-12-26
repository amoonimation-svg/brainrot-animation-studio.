# Animation Studio — Collaboration instructions

## Owner's goals
Create original, entertaining, short-form 3D stories about absurd fictional worlds, with quirky original blocky characters, a clear narrative, escalating surprises and a punchline. The owner wants to review watchable MP4 previews and give creative feedback, not use the command line or manually animate. Use Blender 4.x and Python for reusable animation production. Do not copy existing game assets, specific creators' characters, storylines, or music.

## Current milestone
The $1 Pet prototype: 12 seconds, vertical 540×960. A tiny cube is adopted, eats a cookie, grows, eats the couch, then puts the owner in a pet playpen. The owner thought it was a good start and specifically wants AUDIO, much BETTER animation and a richer visual experience.

- `blender/pet_cube_story.py`: editable Blender scene source, adapted from tested prototype with portable render output path. Blender 4.3 executed successfully, 144 frames at 12 fps.
- `blender/pet_cube_captions.ass`: captions used in the silent MP4 prototype; timed for V1.
- `blender/first_animation.py`: older six-second test, not the current story.
- `PROJECT_PLAN.md`: high-level workflow.

## Next task: The $1 Pet V2
Do not overwrite V1. Create `blender/pet_cube_v2.py` and related reusable modules as appropriate. Aim for 15–20 seconds, 24 fps, 9:16; low-resolution draft renders and 1080×1920 final target. Retain the concept and the original characters' identity while improving the execution:
1. Visuals: furnished cheerful room, appealing toy-like characters, expressive eyes, eyebrows, mouth shapes, good lighting and clearly framed action. Use original assets.
2. Acting: anticipation, weight, smooth walk/hand gestures, eye tracking, squash/stretch, visible surprise, and a clear reveal of the cube swallowing the sofa. Avoid static poses.
3. Cinematography: use intentional camera cuts, low and close angles for the growth, reaction shot, and a punchline reveal. Keep captions and subjects inside vertical safe areas.
4. Storytelling: fast, understandable opening; escalating visual beats; obvious payoff. Allow time for speech and action, without dead air.
5. Audio design: produce an editable cue sheet with narration lines and exact timing, and placeholders for original foley such as footsteps, bite, growth, couch slide, cage clang. ChatGPT can generate the final narration and effects in a later pass. Do not source copyrighted music; do not require a voice provider or API key in the repository.
6. Rendering: output a portable Blender script, clear instructions, and test scene creation/frames if Blender is available in your environment. Do not claim the render was tested if Blender is unavailable. Do not require the owner to install packages or run terminal commands.

Suggested narration (adapt timing to the final animation):
- "I adopted a tiny cube for one dollar."
- "I thought one cookie would be enough."
- "Then it ate my entire couch."
- "And now... I'm the pet."

## Shared workflow
- Use a separate feature branch (e.g. `claude/pet-cube-v2`) and open a pull request.
- Preserve the working main branch and existing scripts. Leave short, specific notes about changes, what was tested, and any limitations in the PR.
- The owner may ask ChatGPT to review the branch and render a video. Share PR URL or branch name.
- Don't commit secrets, raw videos, generated frame sequences, or huge binary assets. Keep the render/export process reproducible.
