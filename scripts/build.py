#!/usr/bin/env python3
"""Build the static site using only the Python standard library."""

from datetime import datetime
from html import escape
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
SITE = "https://upperdelta.com/"


def render(template, values):
    source = (ROOT / "templates" / template).read_text()
    return re.sub(r"\{\{(\w+)\}\}", lambda match: str(values[match[1]]), source)


def page(path, title, description, body, prefix=""):
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    canonical = SITE + (path.removesuffix("index.html") if path != "404.html" else path)
    target.write_text(render("page.html", {
        "title": escape(title), "description": escape(description),
        "canonical": escape(canonical), "prefix": prefix,
        "body": body, "year": datetime.now().year,
        "body_class": "homepage" if path == "index.html" else "",
        "theme_color": "#ffffff",
    }))


def paragraphs(items):
    return "\n".join(f"<p>{escape(item)}</p>" for item in items)


def tags(project):
    return "".join(f"<li>{escape(tag)}</li>" for tag in project["tags"])


def related_project_paragraph(project, projects_by_id):
    related = project.get("related_project")
    if not related:
        return ""
    target = projects_by_id[related["id"]]
    return (
        f'<p>{escape(related["before"])}'
        f'<a href="../{escape(target["id"])}/">{escape(target["title"])}</a>'
        f'{escape(related["after"])}</p>'
    )


def client_profile(project, clients):
    if not project.get("client_id"):
        return f'<p>{escape(project["client"])}</p>'
    client = clients[project["client_id"]]
    name = escape(client["name"])
    url = escape(client["url"])
    logo = escape(client["logo"])
    domain = client["url"].removeprefix("https://").removesuffix("/")
    return f'''<div class="client-profile">
          <a class="client-logo" href="{url}" aria-label="Visit {name} website"><img src="../../{logo}" alt="{name}" width="{client['logo_width']}" height="{client['logo_height']}" loading="lazy"></a>
          <p>{escape(client["description"])}</p>
          <a class="client-website" href="{url}">{escape(domain)} <span aria-hidden="true">↗</span></a>
        </div>'''


def integration_section(project, services):
    integration = project.get("integrations")
    if not integration:
        return ""
    items = []
    for service_id in integration["services"]:
        service = services[service_id]
        dark = " integration-mark--dark" if service.get("dark_background") else ""
        items.append(f'''<li><a class="integration-link" href="{escape(service['url'])}">
            <span class="integration-mark{dark}"><img src="../../{escape(service['logo'])}" alt="" width="{service['logo_width']}" height="{service['logo_height']}" loading="lazy"></span>
            <span class="integration-name">{escape(service['name'])}</span>
            <span class="integration-role">{escape(service['role'])}</span>
          </a></li>''')
    content = (
        paragraphs(integration["description"])
        + f'<ul class="integration-grid" aria-label="Integrated services">{"".join(items)}</ul>'
    )
    if integration.get("placement") == "work":
        return content
    return f'<section class="case-section"><h2>Integrations</h2><div>{content}</div></section>'


def main():
    projects = json.loads((ROOT / "data/projects.json").read_text())
    clients = json.loads((ROOT / "data/clients.json").read_text())
    integrations = json.loads((ROOT / "data/integrations.json").read_text())
    ids = [project["id"] for project in projects]
    projects_by_id = {project["id"]: project for project in projects}
    if len(set(ids)) != len(ids):
        raise ValueError("Project IDs must be unique")
    for project in projects:
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", project["id"]):
            raise ValueError(f"Invalid project ID: {project['id']}")
        categories = [project["category"], *project.get("additional_categories", [])]
        if not set(categories).issubset({"agents", "predictive", "data", "research", "recommendations"}):
            raise ValueError(f"Unknown categories: {categories}")

    # Only the generated output is cleared; source files are never modified.
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "assets", OUT / "assets")
    for filename in ["CNAME", ".nojekyll", "favicon.ico", "robots.txt"]:
        shutil.copyfile(ROOT / filename, OUT / filename)

    cards = []
    for index, project in enumerate(projects, 1):
        value = {key: escape(str(item)) for key, item in project.items()}
        categories = escape(" ".join([project["category"], *project.get("additional_categories", [])]))
        cards.append(f'''          <article class="project" id="{value['id']}" data-category="{categories}">
            <div class="project-meta"><span><span class="project-index">{index:02d}</span>{value['sector']}</span></div>
            <h3><a href="projects/{value['id']}/">{value['title']}</a></h3>
            <p class="project-description">{value['description']}</p>
            <p class="project-result">{value['result']}</p>
            <div class="project-footer"><ul class="tags" aria-label="Project specialties">{tags(project)}</ul>
              <a class="text-link" href="projects/{value['id']}/">Read the case study <span aria-hidden="true">↗</span><span class="sr-only">: {value['title']}</span></a>
            </div>
          </article>''')
        integration_html = integration_section(project, integrations)
        integration_in_work = project.get("integrations", {}).get("placement") == "work"
        detail = render("project.html", {
            **value, "project_title": value["title"], "tags": tags(project),
            "client_profile": client_profile(project, clients),
            "integrations": "" if integration_in_work else integration_html,
            "approach": (
                paragraphs(project["approach"])
                + related_project_paragraph(project, projects_by_id)
                + (integration_html if integration_in_work else "")
            ),
            "outcomes": paragraphs(project["outcomes"]),
            "note": f'<p class="context-note">{value["note"]}</p>' if project.get("note") else "",
        })
        page(f"projects/{project['id']}/index.html", f"{project['title']} | Upper Delta", project["description"], detail, "../../")

    page("index.html", "Upper Delta | AI & Machine Learning Consultancy",
         "Upper Delta provides AI and machine learning consulting, predictive modeling, data engineering, and production support for business applications.",
         render("home.html", {"projects": "\n".join(cards), "count": len(projects)}))

    page("contact/index.html", "Contact | Upper Delta", "Discuss your AI, machine learning, or data engineering project with Upper Delta.",
         '''<section class="simple-page"><p class="eyebrow">Get in touch</p><h1>Discuss your project</h1><p>Contact Upper Delta about your AI, machine learning, or data engineering requirements. We support project assessment, implementation, and production operations.</p><a class="email-link" href="mailto:hello@upperdelta.com">hello@upperdelta.com <span aria-hidden="true">↗</span></a></section>''', "../")
    page("404.html", "Page not found | Upper Delta", "This page could not be found. Explore Upper Delta’s portfolio or get in touch.",
         '''<section class="simple-page"><p class="eyebrow">404 / Page not found</p><h1>A fresh start?</h1><p>This page may have moved during our website update.</p><a class="button" href="https://upperdelta.com/">Explore Upper Delta <span aria-hidden="true">↗</span></a></section>''', SITE)

    # Keep the former case-study URL useful after the Hugo migration.
    legacy = OUT / "use-cases/1-dialer/index.html"
    legacy.parent.mkdir(parents=True)
    legacy.write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Call center optimization | Upper Delta</title><link rel="canonical" href="https://upperdelta.com/projects/call-center-optimization/"><meta http-equiv="refresh" content="0;url=../../projects/call-center-optimization/"></head><body><p>The case study has moved. <a href="../../projects/call-center-optimization/">Read about call center optimization.</a></p></body></html>''')
    urls = [SITE, SITE + "contact/", *[SITE + "projects/" + project["id"] + "/" for project in projects]]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(f"  <url><loc>{escape(url)}</loc></url>" for url in urls) + '\n</urlset>\n')
    print(f"Built {len(projects)} case studies, homepage, contact page, and legacy redirect in {OUT}")


if __name__ == "__main__":
    main()
