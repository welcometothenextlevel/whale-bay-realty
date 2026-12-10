# Whale Bay Realty website

Static website for **Whale Bay Realty**, Hervey Bay QLD 4655. Director: Trudy Leedham.

Plain HTML, CSS and vanilla JavaScript. No frameworks and no build step needed to publish. It works on GitHub Pages at
`https://welcometothenextlevel.github.io/whale-bay-realty/` and on a custom domain later, because every path is relative.

## Files

```
index.html          Home
appraisal.html      Sell: free property appraisal form (reads ?suburb=)
listings.html       Buy: listings with photo gallery and lightbox
about.html          About Trudy
hervey-bay.html     Hervey Bay area and suburb guide
contact.html        Contact details, map and message form
css/style.css       All styles (mobile first)
js/listings.js      THE LISTINGS. Edit this file to add, change or remove a property
js/main.js          Menu, forms (mailto), gallery, lightbox, scroll reveals
img/logo.svg        Logo for light backgrounds (text converted to outlines)
img/logo-white.svg  Logo for dark backgrounds
img/favicon.svg     Whale tail mark only (also favicon-32.png, apple-touch-icon.png)
img/mark.svg        Whale tail mark with waves, any size
img/og-image.jpg    1200 x 630 social share image
img/trudy.jpg       Trudy's photo (plus trudy.webp, trudy-520.webp, trudy-square.webp)
img/listing-1/      Photos for the current listing
sitemap.xml, robots.txt
_build/             Generator scripts (not needed to run the site, ignored by GitHub Pages)
```

## Placeholders still to fill

Search all files for these and replace them:

| Placeholder | Where | Notes |
|---|---|---|
| `[EMAIL]` | every page (header bar, footer, forms, JSON-LD) and `js/main.js` (`CONFIG.email`) | One find-and-replace across the project. The forms send to this address. |
| `[QLD LICENCE NUMBER]` | footer of every page, plus the business details table on About and Contact | Shown as "Trudy Leedham, Licensed Real Estate Agent, Licence …" |
| `[LISTING ADDRESS]` | `js/listings.js` | Street address |
| `[PRICE]` | `js/listings.js` | Shown exactly as typed, e.g. "Offers over $650,000" |
| `[BEDS]`, `[BATHS]`, `[CARS]` | `js/listings.js` | Numbers |
| `[DESCRIPTION]` | `js/listings.js` | Paragraphs separated by a blank line |
| Listing suburb | `js/listings.js` | Currently "Hervey Bay"; change to the real suburb |
| Listing photos | `img/listing-1/photo-1.jpg` … `photo-6.jpg` | **Placeholder stock photos.** Replace with the real property photos (see below). |

If you change `_build/build.py` instead of the HTML, run `python3 _build/build.py` to regenerate the pages.
The same placeholders are set at the top of that file.

## Business details and client reviews

**Business details** (footer, About, Contact, JSON-LD) come from the ASIC business name extract dated 11 December 2026:
business name Whale Bay Realty, registered 6 November 2026, held by Trudy Michelle Leedham, ABN 35 746 434 179,
principal place of business Urangan QLD 4655. They are set at the top of `_build/build.py`
(`HOLDER`, `REGISTERED`, `BASE`, `ABN`).

- The site says "based in Urangan" and shows a map of Urangan. **No street address is published.** The ASIC extract only
  lists a street address for service of documents, which may be a home address. Add one only if Trudy asks for it.

**Reviews** (home page and About) come from Trudy's public RateMyAgent profile, linked from the section:
<https://www.ratemyagent.com.au/real-estate-agent/trudy-leedham-bz607/sales/overview>

- The profile has three verified reviews, all from her years selling in Adelaide's southern suburbs.
- The three cards are **summaries in our own words**, not quotes. Only the large pull quote is verbatim (seven words from
  the Christies Beach sellers' review). No star ratings are shown or invented.
- They live in `QUOTE` and `REVIEWS` at the top of `_build/build.py`.
- **To show a client's full wording:** each entry in `REVIEWS` ends with an empty pair of triple quotes. Paste that
  client's review between them (copied from the RateMyAgent profile, blank line between paragraphs) and run
  `python3 _build/build.py`. The card then shows their words in quote marks instead of the summary, and once all three
  are filled the note under the section changes from "Summarised from…" to "Verified reviews, as published on
  RateMyAgent." The reviews were written by Trudy's clients and published on RateMyAgent, so it is Trudy who should
  confirm she is happy to republish them (RateMyAgent also has its own share tools in her account).
- When she collects Hervey Bay reviews, add them the same way (who, where, text).
- "Including Christies Beach" in the About page career text comes from that same profile. Check it with Trudy.

## Adding or changing a listing

Open `js/listings.js`. Each property is one `{ ... }` block. Instructions are at the top of the file.

1. Put the photos in a new folder, e.g. `img/listing-2/`, named `photo-1.jpg`, `photo-2.jpg` and so on.
   Landscape photos around 1400 x 1050 px, saved as JPG at about 75% quality, keep the page fast.
2. Copy an existing block, paste it below (with a comma between blocks) and update the details and the photo paths.
3. The **first** listing in the file is featured on the home page.
4. To mark a property sold, change `status` to `"Sold"`, or delete its block.

Each listing has its own link: `listings.html#listing-1` (the `id` field).

## Forms

There is no server, so the appraisal and contact forms open the visitor's own email app with a prefilled email to `[EMAIL]`.
After sending, a success note appears with a **Copy details** button (for visitors without an email app) and a call button.

Suburb links such as `appraisal.html?suburb=Urangan` preselect the suburb in the appraisal form.

To receive submissions without relying on the visitor's email app, a form service (Formspree, Netlify Forms, Web3Forms)
can be added later in `js/main.js`.

## Images and credits

- `img/trudy.jpg` is cropped from Trudy's own promotional artwork. Replace it with an original portrait when available
  (portrait 4:5, at least 700 x 875 px). If the image is missing, a navy "TL" block shows instead.
- Coastal photographs are from Unsplash (free licence, no attribution required; credited here as courtesy):
  - `hb-sunrise`, `hb-wharf`: Timber Foster, sunrise in Hervey Bay
  - `hb-jetty`: Simon Mumenthaler, jetty in Hervey Bay
  - `hb-island`: Leon Andov, Hervey Bay
  - `hb-whale`: Sue Rump, humpback whale in Hervey Bay
  - `kgari-lake`: Lake McKenzie, K'gari (Unsplash, @kitkatlandscapes)
  - `kgari-tree`: Duncan McNab, K'gari
- **Listing photos in `img/listing-1/` are placeholders** (Unsplash interiors and exteriors, not the actual property).
  They must be replaced with the real photos before the listing is promoted.

## SEO

- Unique title and meta description per page, one H1 per page.
- `RealEstateAgent` JSON-LD on every page (name, founder, phone, email, ABN, founding date, Urangan locality, areas served).
- Open Graph and Twitter tags with `img/og-image.jpg`.
- `sitemap.xml` and `robots.txt` use `https://welcometothenextlevel.github.io/whale-bay-realty/`.
  **When moving to a custom domain**, change `SITE` at the top of `_build/build.py` and run it, or find and replace the
  old address in all HTML files, `sitemap.xml` and `robots.txt`.

## Logo

`_build/logo.py` draws the logo: a gold whale tail rising from turquoise waves, "WHALE BAY" in Cormorant Garamond
SemiBold and "REALTY" in Inter Medium, both converted to outlines. Colours: navy `#0F2A44`, gold `#C9A24B`,
turquoise `#2BA3B8`.

## Publishing

GitHub Pages serves the `main` branch root. Push changes and the site updates within a few minutes.
After CSS or JS changes, bump `V` in `_build/build.py` (or the `?v=` number in the HTML) so browsers fetch the new files.
