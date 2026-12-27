# Decision Making & Error Prevention

Guide users smoothly toward confident decisions while preventing costly mistakes structurally.

## Choice Architecture

- **Trim & structure choices (`Hick's Law`):** Eliminate rare options, cluster remaining items (`<= 7` per group), and highlight one genuinely recommended tier when appropriate.
- **Search first when intent is known:** Long flat pickers (countries, fonts, command palettes, timezones) should lead with instant search/filter instead of endless scrolling.
- **Ethical defaults (`Tesler's Law`):** Pre-fill safe, private defaults (standard free shipping, data sharing off). Never pre-check paid add-ons or consent opt-ins.
- **Feedforward before commitment:** Preview outcomes dynamically—live font/theme previews on hover (reverting on leave), drop-zone highlights during drag, slider readout updates, and explicit action labels (`"Remove 3 photos"`, never `"OK"`).

## Preventing vs. Recovering from Errors

- **Reversible actions -> Execute immediately + Undo:** Skip *"Are you sure?"* popups for deletes, archives, and list changes; apply immediately and show a `4–10s` (at least `5s`) Undo toast/snackbar before committing destructive deletion to the server. Users click blindly through repetitive confirmation modals.
- **Irreversible actions -> Poka-Yoke:** For deleting an account/repo or sending funds, disable impossible states, label the confirmation button explicitly (`"Delete workspace"`), set `Cancel` as default focus, and require typing the exact resource name before enabling submission.
- **Preserve every keystroke:** Never clear invalid inputs on validation failure; explain plainly what failed and how to fix it right beside the field.
