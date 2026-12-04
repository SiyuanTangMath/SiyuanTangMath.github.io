# Siyuan Tang’s academic homepage

The homepage and paper pages are plain HTML, published from the root of `main` by GitHub Pages. No JavaScript or build step is needed to read them.

## Updating papers

1. Put the full-text PDF beside its HTML abstract page in the site root. Keep existing public PDF URLs stable when updating a manuscript.
2. In the paper’s HTML page, show the title, author, version or publication date, and full author-written abstract near the top, followed by a direct PDF link. Keep the `citation_*` tags in `<head>` in sync with those details. `citation_pdf_url` is the absolute HTTPS URL of the same PDF; `citation_publication_date` is the date or year used to cite the work, not the date a newer PDF was uploaded. Link to an arXiv or journal record separately, without replacing the local `citation_pdf_url`.
3. Link the paper’s page and PDF from [the publications page](publications.html), which is linked from [the homepage](index.html). For new URLs, add the abstract page and PDF to [the sitemap](sitemap.xml).

The old files in `contents/` are not used to render the site. See [Google Scholar’s inclusion guidelines](https://scholar.google.com/intl/en/scholar/inclusion.html). [Google Search Console](https://search.google.com/search-console) can check ordinary Google web-search indexing, not Scholar inclusion. To check Scholar, search for the exact paper title and look under “All versions” for the homepage copy.
