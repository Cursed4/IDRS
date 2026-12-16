# Switching on the chat in the ask box (optional)

The ask box already works without this: it searches the site in the visitor's browser. Follow this guide only if you want it to answer in sentences using Claude. You will need about 20 minutes, a Cloudflare account (free) and a Claude API key (paid by use; you set the spending limit).

Nothing in this guide puts a password or key into the repository. **Never paste your API key into any file in this project.**

Button names on the Cloudflare and Claude websites change from time to time. If a label below is slightly different on your screen, look for the closest match.

## Part 1. Get a Claude API key

1. Go to https://docs.claude.com and follow its link to the Claude Console (the developer site where API keys are made). Sign in or create an account.
2. Open the billing page and add a small amount of credit. Set a monthly spending limit you are comfortable with.
3. Open the API keys page and create a key. Name it `idrs-ask`.
4. Copy the key somewhere private for the next ten minutes. You will not be able to see it again.

## Part 2. Create the worker

1. Go to https://dash.cloudflare.com and sign in or create a free account.
2. In the left menu choose **Workers & Pages**, then **Create**, then create a Worker starting from the "Hello World" example.
3. Name it `idrs-ask` and press **Deploy**.
4. Press **Edit code**. Delete everything in the editor.
5. Open `worker/worker.js` from this repository on GitHub, press the **Copy raw file** button, and paste it into the editor.
6. Press **Deploy**.

## Part 3. Give the worker a place to count questions

The worker limits each visitor to 10 questions an hour and stops altogether at 1,500 questions a month. It needs a small store to keep those counts.

1. In the left menu choose **Storage & Databases**, then **KV**, then **Create**. Name it `idrs-limits`.
2. Go back to **Workers & Pages** and open `idrs-ask`.
3. Open **Bindings** (it may be under **Settings**), press **Add binding**, choose **KV namespace**.
4. Variable name: `LIMITS` (capital letters, exactly). Namespace: `idrs-limits`. Save and deploy.

## Part 4. Add the settings and the key

1. In `idrs-ask`, open **Settings**, then **Variables and Secrets**.
2. Add these, one at a time:

| Type | Name | Value |
|---|---|---|
| Text | `SITE_ORIGIN` | `https://cursed4.github.io` |
| Text | `SITE_BASE` | `https://cursed4.github.io/IDRS/` |
| **Secret** | `ANTHROPIC_API_KEY` | the key from Part 1 |

3. Optional: add Text `MONTHLY_LIMIT` with a number if you want a ceiling other than 1500.
4. Save and deploy. You can now delete your private copy of the key.

If you later move the site to your own domain, change `SITE_ORIGIN` to `https://yourdomain` and `SITE_BASE` to `https://yourdomain/`.

## Part 5. Point the site at the worker

1. On the worker's overview page, copy its address. It looks like `https://idrs-ask.yourname.workers.dev`.
2. On GitHub, open `docs/assets/config.js` in this repository and press the pencil icon.
3. Put the address between the quotes so the line reads, for example:
   `window.CHAT_ENDPOINT = "https://idrs-ask.yourname.workers.dev";`
4. Press **Commit changes**. The scheduled builds never overwrite this file.

## Part 6. Check it

1. Wait two minutes, open the site and ask a question in the box.
2. You should get a short answer with links to the pieces it used. If the worker has a problem the box quietly falls back to the built-in search, so the site never looks broken.
3. To see errors, open the worker in Cloudflare and look at **Logs**.

## Switching it off

Edit `docs/assets/config.js` again and make the line `window.CHAT_ENDPOINT = "";`.

## What the worker does and does not do

- It answers only requests that come from the site's own address.
- It refuses questions longer than 300 characters.
- It sends Claude only the question and up to five passages from the site's published `search-index.json`, with an instruction to answer from those passages alone and to say so when the site does not cover the question.
- It does not store questions or visitors' addresses. The per-visitor counter is kept under a scrambled value that expires after an hour.
- The model is `claude-haiku-5-5`, the fastest and lowest-priced model in the Claude documentation when this was written (16 December 2026). To change it, add a Text variable `MODEL`.
