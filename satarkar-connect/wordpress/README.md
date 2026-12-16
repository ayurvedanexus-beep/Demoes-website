# WordPress build data

`wp_export.py` turns the static preview into `elementor-export.json`: one Elementor container per section
(header, each page section, footer), each holding an HTML widget, plus the site CSS (scoped to `.sc`) and site.js.

Run: `python3 satarkar-connect/wordpress/wp_export.py satarkar-connect/wordpress/elementor-export.json`

On the site: pages are Elementor Canvas drafts (home 11, about 12, rules 13, initiatives 14, join 15, contact 16);
the CSS lives in Appearance > Customize > Additional CSS; colours and fonts are in Elementor Site Settings.
Internal links use `/?page_id=N` so drafts can be previewed; WordPress redirects them to pretty URLs once published.
