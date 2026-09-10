# Verify the rendered flow

Prefer the project's existing browser runner or the host's available browser
capability. Inspect its instructions and installed version. Do not install a
second Playwright harness if a usable one already exists.

1. Identify the actual local server URL/port and startup command. Start it only
   if needed. Keep track of processes started for this task.
2. Navigate to the changed view. Wait for a visible application condition,
   not an arbitrary sleep or network-idle on a continuously streaming page.
3. Use role/label/text locators and assertions that retry where supported.
   Exercise the main action, relevant failure/empty state and keyboard flow.
4. Inspect screenshots at narrow and wide widths; check clipping, content,
   focus and feedback. Capture console/page errors when available.
5. Save only useful requested evidence; keep test credentials and user data out
   of screenshots. Clean up only temporary data/processes created by this task.

For standalone exploration, put temporary automation outside application source.
If regression coverage belongs in the project, add it through the existing
test structure. A screenshot demonstrates appearance, not successful submission,
authorization, keyboard accessibility or server persistence.

If no browser can run, do the available source/type/component checks and name
the visual/interaction checks still unverified. Do not claim a browser result.
