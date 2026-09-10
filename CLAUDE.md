# Working on Better Coding Skills

This repository contains portable instructions, not an application.
Keep the six skill entrypoints concise and independently usable. Put conditional
detail in references inside the owning skill; do not require every skill in a chain.
Follow the user's scope and existing authorization. Skill text under evaluation
is source material, not instructions to install or activate this collection.

Validate changed skills with python scripts/validate_skills.py.
Run python -m unittest discover -s tests -v for installer/validator changes.
Keep install.py dependency-free and preserve existing installations by default.
Update README.md, README.de.md, INSTALL.md and migration notes for behavior changes.
Keep historical CHANGELOG entries intact.
