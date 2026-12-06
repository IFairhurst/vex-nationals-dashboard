# Knox VEX Nationals 2026 – Live Team & Alliance Dashboard

A self-updating dashboard for Knox's 2076 and 1940 teams at the VEX Robotics
Australian National Championships (Adelaide, 5–7 December 2026).

* **Website:** GitHub Pages serves `index.html`.
* **Live data:** a GitHub Actions workflow (`.github/workflows/vex-live-data.yml`)
  reads matches, rankings and skills from the official VEX Events API every
  30 seconds and saves them to the `live-data` branch as `data.json`.
  The page checks for new data every 30 seconds. No AI is involved.
* **Security:** the VEX API token is stored as a GitHub secret (`VEX_TOKEN`).
  It is never in the website or the repository.
* **Privacy:** this public version shows team numbers and names only – no
  student names.
* The workflow stops itself after 8 pm Monday 7 December 2026 (Sydney time).

## Setup (about 10 minutes)

1. **Create the repository** in the `knox-grammar` organisation:
   *New repository* → name `vex-nationals-dashboard` → **Public** → Create.
2. **Upload the files:** *Add file → Upload files* → drag in `index.html`,
   `README.md` and the `scripts` folder → *Commit changes*.
3. **Add the workflow file** (hidden folders are often skipped when you drag
   and drop): *Add file → Create new file* → name it
   `.github/workflows/vex-live-data.yml` → paste the contents of that file →
   *Commit changes*.
4. **Add the VEX token as a secret:** *Settings → Secrets and variables →
   Actions → New repository secret* → Name `VEX_TOKEN` → paste the token from
   events.vex.com/api/v2 → *Add secret*.
5. **Allow the workflow to save data:** *Settings → Actions → General →
   Workflow permissions* → **Read and write permissions** → Save.
6. **Turn on the website:** *Settings → Pages* → Source **Deploy from a
   branch** → Branch **main**, folder **/ (root)** → Save.
7. **Start the live updates now:** *Actions* tab → **VEX live data** →
   **Run workflow**. After that it restarts by itself every hour.

The site will be at **https://knox-grammar.github.io/vex-nationals-dashboard/**.
Within about a minute the status line should turn green and say
"Live (auto-update) · VEX results as at …".

## If something goes wrong

* **Status stays "Waiting for the first live update":** open the *Actions* tab
  and check the latest *VEX live data* run. A red ❌ next to "Refresh results"
  usually means the `VEX_TOKEN` secret is missing or was pasted incorrectly.
* **"push failed" in the run log:** repeat step 5 (Read and write permissions).
* **After the event:** delete the token at events.vex.com/api/v2 → Access
  Tokens, and archive or delete this repository.
