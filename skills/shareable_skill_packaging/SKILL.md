# Shareable Skill Packaging

Use when Jesse wants to share one of his custom skills — or a skill/rule hybrid — with another person for use with their Muse agent.

## Build the install file

- One install file per skill, in `~/workspace/your_files/`, named `<skill-name>-install.md`.
- Generalize the skill text: replace Jesse's name and personal examples with "the user," and remove anything specific to his setup, projects, or other agents that the recipient does not share. Keep the procedure, checks, and boundaries intact.
- Use an existing Muse skill category, never an invented one. Carry over the `include_in_prompt` choice and say why: true when nothing else triggers the skill, false when a standing rule in `AGENTS.md` is the trigger.
- If the skill is a hybrid, include the standing rule text for the recipient's `AGENTS.md` as its own section.
- Put an install prompt at the top of the file naming the skill, category, and `include_in_prompt` value, and asking the receiving agent to adapt names/pronouns, verify discoverability, and confirm when done.

## Include the recipient's own message

- The prompt inside the file is not the recipient's instruction. A file uploaded without a message can be stopped at a safety check, correctly.
- Always give Jesse a short message for the recipient to send in their own words with the file: that they read it, who it is from, what they want installed, and to adapt it to them and verify.
- Never script the recipient to claim they read something they have not; the message works because it is genuinely their request.

## Read back before delivering

- Read the finished install file back and verify: install prompt present at the top, category is an existing one, no personal names or examples left, hybrid rule included when there is one.
- Deliver the file as an attachment with the recipient message, not as a path the recipient has to hunt for.

## Confirm the install

- The package worked when the recipient's agent installs it, adapts names/examples to the recipient, and verifies the skill is discoverable.
- Record the outcome only after that confirmation; a delivered file is not an installed skill.
- Note any adaptation the receiving agent made that improves the original, and propose it back to Jesse rather than silently diverging.

## Test standard

Packaging worked if the recipient can install from the file plus their own message without Jesse explaining anything else, nothing personal leaked into the shared copy, and the receiving agent confirms the skill is saved and discoverable.
