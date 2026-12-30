# Kids’ shooting gear: UK fabric guide

This repository includes a Streamlit educational article with an interactive clothing fabric selector, and a separate static HTML edition of the guide. Two locally bundled AI-generated illustrative images are included. They are not actual photographs of products from the linked retailer.

## Deploy to Streamlit Community Cloud

1. Create a public GitHub repository named `kids-shooting-gear` (or choose another name).
2. Upload the contents of this project folder, not the ZIP itself, to the root of your repository. Preserve the `static/` and `.streamlit/` folders. Verify that `app.py`, `requirements.txt`, and `content.json` appear at repository root. GitHub's web uploader may omit hidden files; create `.streamlit/config.toml` and `.nojekyll` manually if necessary.
3. Commit the files to the `main` branch.
4. At https://share.streamlit.io/new, select the option to deploy a public app from GitHub.
5. Select your repository, branch `main`, and main file path `app.py`. Choose an available app subdomain if prompted.
6. Deploy. Open the generated Streamlit URL and verify the article, both images, and the selection helper.
7. Updates to committed project files are picked up by Streamlit automatically.

## Static HTML edition (optional)

Streamlit is a Python application host. It does not automatically publish root-level files such as robots.txt or sitemap.xml from your repository. Use conventional static hosting for a standard HTML site. GitHub Pages supports static HTML, subject to its usage limits and terms.

Before publishing the static edition, open `site-url.txt` and replace the example URL with the exact public URL of your actual static site, including a trailing slash. For example, a GitHub project Pages site often uses `https://your-username.github.io/kids-shooting-gear/`. Do **not** set this to the Streamlit app URL unless that URL serves the static HTML page and relevant files.

To regenerate index.html, sitemap.xml, robots.txt, llms.txt and llm.txt from the actual URL:

```bash
python build_site.py
```

Alternatively, manually replace every instance of `https://YOUR-GITHUB-USERNAME.github.io/kids-shooting-gear/` with your actual static-site URL in those five generated files as well as site-url.txt. Update and commit the files.

For GitHub Pages: repository Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save. Verify the URL reported by GitHub.

Check these URLs on the static host:
- Your public article URL.
- sitemap.xml
- llms.txt
- llm.txt (compatibility copy)
- static/outdoor-layers.png
- static/fabric-detail.png

Crawler note: robots.txt is only effective at the origin root (e.g. https://your-username.github.io/robots.txt), not a subdirectory such as /kids-shooting-gear/robots.txt. A project-level robots.txt may be accessible but will not control crawling. Use an origin-root site or custom domain if you need control of that file. The sitemap includes the static article URL only. llms.txt is an optional convention; it does not guarantee AI discovery, rankings or indexing. Standard crawler files are not configurable at the root of a typical Streamlit Community Cloud deployment.

If you control and can verify the static publication in Google Search Console, you can submit its sitemap and request inspection. Indexing is not guaranteed.

## Local testing

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

For static preview, run `python -m http.server 8000` from this folder and open http://localhost:8000/.

## Content and responsible promotion

The article uses British English and includes the supplied anchor text and destination once. The promotional link is disclosed and marked sponsored/nofollow. Avoid creating duplicate sites or artificial backlink networks solely to manipulate rankings; search engines may discount such links. Publish only where the relevant hosting terms permit your content. No author identity, product certification or business affiliation is asserted.
