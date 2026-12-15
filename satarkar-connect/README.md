# सातारकर कनेक्ट (Satarkar Connect): website preview

A static, multi-page preview of the Satarkar Connect NGO website. It is the approved design reference for the WordPress + Elementor build.

## Pages
| File | WordPress page |
|---|---|
| index.html | मुख्यपृष्ठ (Home) |
| about.html | आमच्याविषयी (About) |
| rules.html | नियमावली (Rules) |
| initiatives.html | उपक्रम (Initiatives) |
| join.html | सामील व्हा (Join), a WPForms form |
| contact.html | संपर्क (Contact) with FAQ, a WPForms form |

The header and footer become Elementor Theme Builder templates. The tokens in `assets/style.css` (`--ink`, `--navy`, `--red`, `--saffron`, `--gold`, `--green`) become Elementor Global Colors, and the fonts (Tiro Devanagari Marathi, Anek Devanagari) become Global Fonts.

## Edit
Pages are generated from shared partials. Change `src/build.py`, then run:

    python3 src/build.py

## Patterns borrowed from leading nonprofit sites
- A local interactive map that ties the mission to the visitor's own area (taluka explorer).
- Separate paths for different audiences: living in Satara, living outside, volunteers.
- Verified facts instead of invented impact numbers. District stats come with their source.
- A focused navigation with four items plus one clear call to action.
- Transparency: the full rules, an admin team section and an FAQ answered from the rules.

Yellow dashed boxes are placeholders for facts the NGO still has to confirm. Nothing in them is made up.
