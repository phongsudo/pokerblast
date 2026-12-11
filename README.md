# Poker Blast website

Static site for the Poker Blast game, published with GitHub Pages at
https://phongsudo.github.io/pokerblast/

| Page | What it is |
|---|---|
| `index.html` | Game landing page |
| `privacy-policy.html` | Privacy policy (English, Tiếng Việt, 中文). Generated from the game's `data/policy_content.gd` by `tools/build_policy.py` |
| `terms.html` | Terms of use |
| `delete.html` | How to delete game data (for the store's data-deletion URL) |
| `ads-config.json` | Ad settings the game downloads on launch (`autoload/remote_config.gd`) |
| `ads-admin.html` | Form to edit `ads-config.json` and commit it through the GitHub API |
| `app-ads.txt` | AdMob authorized sellers |

Rebuild the privacy policy after changing the game's policy text:

```sh
python tools/build_policy.py ../../pokerblast/data/policy_content.gd privacy-policy.html
```

`.github/workflows/static.yml` deploys every push to `main`.

Note: AdMob looks for `app-ads.txt` at the root of the developer website's domain. On a project
site (`phongsudo.github.io/pokerblast/`) the root is `phongsudo.github.io`, so the file must also be
served from a `phongsudo.github.io` repository or a custom domain for AdMob to find it.

Fonts: Coiny and Lexend, SIL Open Font License (`assets/fonts/OFL-*.txt`).
