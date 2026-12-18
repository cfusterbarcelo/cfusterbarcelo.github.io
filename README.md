# Caterina Fuster-Barceló

This is my academic website, built with Jekyll and hosted on GitHub Pages.

## Edit the website

- The homepage is in `_pages/about.md`. The three research highlights come from `_data/selected_outputs.yml`. Recent talks and teaching are pulled from the collections automatically.
- Navigation lives in `_data/navigation.yml`. The Teaching & outreach menu and the links on those pages use the same list.
- Add a Markdown file to `_publications`, `_software`, `_talks`, `_teaching`, `_events` or `_portfolio`. Keep existing permalinks stable when updating records. The archives and full online CV read these files directly.
- Each publication has a `topic` for grouping and a `category` for filtering. Use the existing topic names when applicable. Adjust their order in `_pages/publications.html`. Set `featured: true` to put a paper first within its topic. If a journal article has a different year from its original preprint date, set `publication_year` for display.
- Set `image` to a path relative to `images/` or use a `diagram` key from `_includes/paper-diagram.html`. Credit images in `images/research/credits.txt`. Software logos are keyed by URL slug in `_data/software_logos.yml`.
- For a new location on a talk or event map, add coordinates to `_data/map_locations.yml`. Use `map_location` to match a city if the display location includes a venue.
- Site typography and colours are in `assets/css/site.css`, with publication styles in `assets/css/publications.css`. The self-hosted Montserrat and IBM Plex Sans variable fonts are WOFF2 conversions from [Google Fonts](https://github.com/google/fonts) with their licenses in `assets/fonts/`.

## Update the CVs

The short web profile is in `_pages/cv.md`. Keep the detailed appointments, awards, degrees, service and training lists in `_pages/cv-full.md`. The PDF generator reads the full page’s Markdown headings and bullet lists, plus the six collections. The one-page PDF has an editorial selection in `short_cv()` in `_scripts/build_cv.py`.

After changing these records, regenerate the downloads with Python 3.10+ and include the PDFs from `files/` in the same commit.

```sh
python3 -m pip install reportlab fonttools brotli PyYAML
python3 _scripts/build_cv.py
```

## Update the publication statistics

1. Update the entries in `_publications/`. For a paper that appears on Google Scholar, set its `scholar_id` to the article ID after the colon in the paper’s `citation_for_view` URL parameter. Authorship counts follow the order in the website’s `authors` field.
2. Open [the public Google Scholar profile in English](https://scholar.google.com/citations?user=zHebeGsAAAAJ&hl=en&pagesize=100), expand **Show more** until all articles are visible, and save the page as HTML.
3. Run `bundle exec ruby _scripts/publication_snapshot.rb YYYY-MM-DD /path/to/scholar.html` with the date the profile was observed. The script also accepts a JSON file matching the `scholar` object in a previous snapshot.
4. Commit the new file under `_data/publication_history/` with any catalogue edits. The publications page shows the newest snapshot and keeps older dates in its update history.

## Preview locally

With Ruby and Bundler installed, run the following from the project root.

```sh
bundle install
bundle exec jekyll serve --config _config.yml,_config.dev.yml
```

Open [the local site](http://localhost:4000/). Use `JEKYLL_ENV=production bundle exec jekyll build` for a production build.

## Credits

Originally based on [AcademicPages](https://github.com/academicpages/academicpages.github.io), a fork of [Minimal Mistakes](https://github.com/mmistakes/minimal-mistakes) by Michael Rose. See [LICENSE](LICENSE).
