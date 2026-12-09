# alexsage.com

Source for https://alexsage.com, built with [Zola](https://www.getzola.org/)
and deployed by GitHub Actions on every push to `main`.

## Licenses

- **Code: MIT** ([LICENSE](LICENSE)). Covers `templates/`, `sass/`, `static/`,
  `config.toml`, `.github/`, `deploy.sh`.
- **Content: CC BY 4.0** ([LICENSE-CONTENT](LICENSE-CONTENT)). Covers `content/`
  (posts and the images stored with them).

## Local preview

Requires the Zola version pinned as `ZOLA_VERSION` in
`.github/workflows/deploy.yml`.

    zola serve

## Editing in the browser (/admin)

https://alexsage.com/admin/ runs [Sveltia CMS](https://sveltiacms.app/), loaded
from unpkg (major version 5). Sign-in goes through a Cloudflare Worker running
[sveltia-cms-auth](https://github.com/sveltia/sveltia-cms-auth) and a GitHub App
installed on this repo only. Config: `static/admin/config.toml`. Every save
commits to `main`, which deploys. New entries start as drafts.

Images uploaded there are converted to WebP (max 1600 px) and stored in the
post's folder. Insert them with the Image component, which writes the
`site.img` shortcode; plain Markdown images won't show on the site.

## Comments

Posts and notes get a comments section from
[FastComments](https://fastcomments.com/) (Flex plan, guest commenting on).
It's off until `fastcomments_tenant_id` is set in `config.toml` `[extra]`.
Nothing loads from FastComments until a reader presses "Show comments". Turn
comments off for one page with `comments = false` under `[extra]` in its front
matter. Comments are tied to the page's path, so renaming a post's slug
detaches its comments. Moderate in the FastComments dashboard.

## Manual deploy (if Actions is unavailable)

    NFSN_USER=... bash deploy.sh
