# Website visitor counter setup

The homepage includes a public visitor-count panel powered by GoatCounter.

## One-time setup

1. Create a free GoatCounter site at https://www.goatcounter.com/.
2. Choose a site code. For example, if the site URL is `research-observatory.goatcounter.com`, the code is `research-observatory`.
3. In GoatCounter, open **Settings → Site settings** and enable **Allow adding visitor counts on your website**. GoatCounter disables public visitor counts by default.
4. Edit `analytics-config.js` and set the public site code:

   ```js
   window.RESEARCH_ANALYTICS = { goatCounterCode: "research-observatory" };
   ```

5. Commit and push the change. GitHub Pages will deploy it automatically.

The code is a public site identifier, not an API key. Never put a GoatCounter API key or other secret in this repository.

## What is counted

The homepage loads GoatCounter's privacy-friendly tracking script and displays the root page's public visitor count. The counter reports unique visits as defined by GoatCounter's session model, not a count of every reload. Public visitor-count access must be enabled in the GoatCounter settings.

Until a site code is configured, the counter panel remains visible and displays a setup message. No visitor analytics are sent while the code is empty.

See the official documentation:
- https://www.goatcounter.com/help/visitor-counter
- https://www.goatcounter.com/help/js
