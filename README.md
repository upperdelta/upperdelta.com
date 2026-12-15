# Upper Delta

Static portfolio and consultancy website for [upperdelta.com](https://upperdelta.com).
The original Upper Delta logo is preserved. The design pairs blue and charcoal
with upright typography and a white background. Space Grotesk is
self-hosted; its Open Font License is included in `assets/fonts/`.

## Build and preview

Requires Python 3.9 or newer. No packages, theme, or frontend tooling to install.

```sh
make serve
```

Open `http://localhost:8000` (or use `make serve PORT=8080`). `make build`
builds without starting a server, and `make clean` removes the output.
The build recreates `dist/`, which contains only
publishable files. All pages work without JavaScript; JavaScript adds project
filtering on the homepage.

## Editing

- `data/projects.json`: descriptions, results, technologies, attribution, and
  case-study content. Each entry generates a portfolio card and a project page.
- `templates/home.html`: introduction, services, biography, and contact.
- `data/clients.json`: shared company descriptions, official website links, and
  logo provenance. `client_id` connects each named engagement to its client.
- `assets/clients/`: official client logos downloaded from their websites.
- `data/integrations.json` and `assets/integrations/`: service names, website
  links, roles, and locally stored brand logos. Project integration sections
  select the relevant services and explain how they were used.
- `templates/page.html`: shared metadata, navigation, and footer.
- `templates/project.html`: project-page layout.
- `assets/style.css` and `assets/site.js`: styling and progressive enhancement.
- `assets/logo.png` and `assets/logo-mark.png`: unchanged original logos.

Run the build after editing. `dist/` is generated and ignored by Git.

## GitHub Pages

In the repository’s **Settings → Pages**, select **GitHub Actions** as the source.
The included workflow builds and deploys after a push to `master` or `main`, or
when run manually. Set the custom domain to `upperdelta.com` in Pages settings;
the existing `CNAME` is also included in the output. Existing domain DNS should
continue to point at GitHub Pages.

For deployment from a `gh-pages` branch instead, publish the **contents** of
`dist/` at that branch’s root and select that branch in Pages settings. The
output includes `.nojekyll`, `CNAME`, a sitemap, a custom 404, and a redirect for
the former `/use-cases/1-dialer/` URL. No server runtime is required.

## Content provenance

The portfolio is based on João Rafael’s CV and the former `showcase.pdf` and
`upperdelta_strategic.pdf` documents. Their substantive project results have
been captured in the project data and corresponding case-study pages before
retiring the obsolete PDFs:

| Historical source | Preserved project pages and results |
| --- | --- |
| Project briefing, 13 February 2020, page 3 | Telecom product recommendations: 28% higher **incremental** ARPU; device recommendations: 2.3× conversion for selected clients; contact timing: 15% higher client reach |
| Project briefing, page 4 | Churn: highest-risk 10% had 3× churn likelihood over 10 months; service quality: 98% of surveyed flagged customers confirmed issues |
| Strategic Dialing case study, pages 2–3 | Call-center optimization: 32% fewer failed attempts, 15% more clients reached, 33% higher end-to-end sales; contact inputs, optimization constraints, daily call lists/API, and operational integration |

These are historical project-specific results, not promises of future results.
The 28% figure refers to incremental ARPU, not total ARPU. The churn result
concerns risk identification, not a reduction in churn. Where only the briefing
date is known, the website says “Reported February 2020.”

The Strategic Dialing case study preserves the deployment metrics published
under Upper Delta. Public copy presents the consultancy and its services;
personal CV references are retained only here as internal content provenance.

The former address, phone number, maps, dated PDFs, and legacy Hugo theme are
not part of the site or its deployment output.
