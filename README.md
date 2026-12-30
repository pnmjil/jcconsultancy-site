# JC Consultancy Services: website (jcconsultancy.co.ke)

A static website built from `content.json` by `build_site.py`. The finished site is in `site/`.

    content.json        all guides (P) and service lists (S)
    build_site.py       the generator (needs Python 3 and Pillow)
    assets_src/         styles, scripts, logo, font
    site/               generated website (this is what gets published)
    .github/workflows/  rebuilds site/ automatically when content changes

## What is on the site
Apple-style layout: a slim bar with the menu spread across it, stacked home panels, a guides carousel, a sticky sub-navigation bar on service pages and a directory footer. Two NCA tools are built in: a class checker (`/tools/nca-class-checker/`) and a comparison table (`/tools/compare-nca-classes/`). Their data (marks, value limits, fees) is the `CL` list in `build_site.py`; update it if NCA changes its criteria or fees.

## One-time setup

### 1. Put it on GitHub
    cd jcconsultancy-site
    git init -b main
    git add .
    git commit -m "Initial website"
    git remote add origin https://github.com/pnmjil/jcconsultancy-site.git
    git push -u origin main
Create the empty repository `jcconsultancy-site` on github.com/pnmjil first (private or public both work). Turn on two-factor authentication on your GitHub account.

### 2. Publish with Cloudflare Pages (free)
1. Cloudflare dashboard -> Workers & Pages -> Create -> Pages -> Connect to Git -> choose the repository.
2. Production branch: `main`. Framework preset: None. Build command: leave empty. Build output directory: `site`.
3. Deploy. You get a `*.pages.dev` address to preview the site.
4. In the project: Custom domains -> add `jcconsultancy.co.ke` and `www.jcconsultancy.co.ke`. Cloudflare creates the DNS records and the HTTPS certificate.
5. Send www to the main address: Rules -> Redirect Rules -> redirect `www.jcconsultancy.co.ke/*` to `https://jcconsultancy.co.ke/${1}` (301).
6. SSL/TLS -> Edge Certificates: turn on "Always Use HTTPS".

### 3. Business email (free)
Cloudflare dashboard -> Email -> Email Routing -> create `info@jcconsultancy.co.ke` and `philip@jcconsultancy.co.ke`, forwarding to your Gmail. To reply from these addresses in Gmail, use Settings -> Accounts -> Send mail as. When it works, set `JC_EMAIL` in `.github/workflows/build.yml` (and when building locally) so the site shows the new address.

### 4. Get found
Add `https://jcconsultancy.co.ke` in Google Search Console, submit `https://jcconsultancy.co.ke/sitemap.xml`, and create a Google Business Profile that links to the site.

## Everyday use
Add a guide: open `content.json` on GitHub, press the pencil icon, add an entry to the `P` list, and commit.

    {"id":"my-new-guide","tag":"NCA Services","title":"Title","date":"2 Jan 2027","ex":"One-line summary.","body":"<p>Paragraph.</p><h2>Heading</h2><p>More.</p>"}

`id` becomes the address (`/guides/my-new-guide/`). Use a valid JSON string and write any double quote inside the text as `\"`. GitHub then rebuilds `site/` automatically (the "Build site" action) and Cloudflare publishes it within a minute or two. Check the Actions tab if a change does not appear.

Preview on your computer:

    pip install pillow
    JC_DOMAIN=jcconsultancy.co.ke python3 build_site.py
    cd site && python3 -m http.server 8080

## Notes
- The contact form opens WhatsApp or email with the details filled in; the site stores nothing.
- Guides quote NCA and BRS documents. Check fees and requirements against the source before you publish or update a guide.
- The privacy and terms pages are drafts; have them reviewed.
- The font Poppins (SIL Open Font License) is used only to draw the social-share image.
