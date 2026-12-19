# Play Sprout on ChatGPT Sites

[Open Sprout on ChatGPT Sites](https://sprout-automation-farm.futurebramble128.chatgpt.site). The Site uses the owner's ChatGPT access. Open it, choose a chapter, and press **Run code** to try the starter program.

Both chapters, all execution modes, challenges, and workshop settings use the same game code as local play. The first visit downloads a roughly 14 MB browser Python runtime and game build. Progress is saved in the browser for that Site address. To move your farm from localhost, choose **Export save** there and **Import save** on the Site.

## Build and preview

Use Python 3.10 or later from the root of the repository:

```sh
python3 -m hosting.build
python3 -m http.server 8002 --bind 127.0.0.1 --directory dist
```

Open [http://127.0.0.1:8002/](http://127.0.0.1:8002/). The builder verifies the pinned Pyodide distribution and license notices, caches them in `.hosting-cache/`, and writes the output to `dist/`. Pass `--cache PATH` to reuse a cache from a different checkout. The build includes the frontend, runtime, game modules, and examples. Keep the cache and build output out of Git.

The hosted transport sends JSON requests to a browser worker, which loads the Python package and calls the same game API as the loopback server. The worker passes player scripts to the bounded interpreter. The hosting service serves static assets, and game state and scripts stay in the browser.

## Publish an update

1. Run the Python and JavaScript regression tests from [Development and tests](../README.md#development-and-tests). Run Home farm's starter, then step a program in The Breadworks and reload to verify progress.
2. Open the existing Sprout Site source with its Sites-managed Git checkout. Keep its current project ID and audience. Its source manifest declares `"static": {"directory": "dist"}`. The Site has a separate source repository from GitHub.
3. Sync the verified `farm/`, `examples/`, `static/`, and `hosting/` sources plus `.gitignore` into that checkout. Build `dist/` there and use Sites to package the build, push the Site source, and deploy the matching version.
4. Wait for the deployment to succeed. Open the published URL and check that the game starts.

See [Creating and using ChatGPT Sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites) for workspace access and sharing.
