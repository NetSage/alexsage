# alexsage.com

Source for https://alexsage.com, built with [Zola](https://www.getzola.org/)
and deployed by GitHub Actions on every push to `main`.

## Licenses

- **Code: MIT** ([LICENSE](LICENSE)). Covers `templates/`, `sass/`, `static/`,
  `config.toml`, `.github/`, `deploy.sh`.
- `extra/alexsage-light.json` is derived from VS Code's Light+ colour theme,
  © Microsoft Corporation, MIT. `extra/make-light-theme.py` (MIT) rebuilds it.
- `static/js/fuse.basic.min.js` is [Fuse.js](https://fusejs.io/) 7.5.0,
  © Kiro Risk, Apache-2.0 ([static/js/fuse.LICENSE.txt](static/js/fuse.LICENSE.txt)).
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

## IndieWeb

Pages carry microformats2: the home page's about column is the site's h-card,
posts and notes are h-entries, and the Blog and Notes lists are h-feeds.

- `rel_me` in `config.toml` `[extra]` lists profiles elsewhere that link back
  here (`<link rel="me">` on every page). IndieLogin.com uses them to sign in
  to webmention.io and other IndieWeb tools.
- `webmention_username` turns on webmentions through
  [webmention.io](https://webmention.io/): the endpoint link on every page,
  and a Mentions section under posts and notes. Mentions are fetched at build
  time (no JavaScript). The deploy workflow also runs daily, so new ones
  appear within a day. Empty = off.

- Outgoing webmentions: after each push, the deploy workflow runs
  `scripts/send-webmentions.py` (Python standard library only) on the posts
  and notes the push added or changed, and notifies every page linked from
  their body that accepts webmentions.
- `indieweb_webring = true` shows the IndieWeb webring's previous/next links
  in the footer.

## Sharing and link previews

Posts and notes end with a line of share links: Email, Copy link, Bluesky,
Mastodon (through [Share₂Fedi](https://s2f.kytta.dev/), which asks for the
reader's instance), Reddit, Hacker News, and More… (the device's share sheet).
They're plain links with no third-party scripts; Copy link and More… need JS
and hide without it. Turn sharing off for one page with `share = false` under
`[extra]` in its front matter.

Every page has Open Graph tags, so shared links show a title and description.
To add a preview image to a post or note, put the image in its folder and set:

    [extra]
    image = "cover.jpg"
    image_alt = "What the image shows"

It's published as a 1200×630 JPEG crop (one small file per post that sets it).

## Manual deploy (if Actions is unavailable)

    NFSN_USER=... bash deploy.sh
