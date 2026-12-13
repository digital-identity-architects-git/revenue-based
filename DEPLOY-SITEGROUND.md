# Deploying this repo to SiteGround

Two ways to get files from GitHub to SiteGround. Both are already in `.github/workflows/`:

| Workflow | Protocol | Runs | Use it when |
|---|---|---|---|
| `deploy.yml` | FTPS (FTP over SSL/TLS, port 21) | Automatically on every push to `main` | Default. Simple, password-based. |
| `deploy-ssh.yml` | SSH + rsync (port 18765) | Manually, from the Actions tab | Faster, compares files on the server, can delete stale files. |

Set up one or both. Nothing is deployed until the secrets below exist. Markdown files, `.github/` and `.git*` are never uploaded.

> **Before the first deploy:** if the site already has files in `public_html`, back them up first: Site Tools → Security → Backups → Create. Neither workflow deletes server files unless you tick "delete remote" on the SSH workflow, but files with the same name will be overwritten.

---

## Option A: FTPS (automatic on push to `main`)

### 1. Create an FTP account in SiteGround

1. Log in to SiteGround → **Websites** → **Site Tools** for the domain.
2. Go to **Site → FTP Accounts**.
3. Create an account:
   - **Username:** e.g. `deploy` (SiteGround makes it `deploy@yourdomain.com`)
   - **Path:** `/public_html` (recommended, so the account can only touch this site)
   - **Password:** use the generator; save it somewhere safe.
4. In the account's **⋮ menu → FTP Credentials**, note the **Hostname** (your domain or a server name like `gvamXXXX.siteground.biz`) and the port (**21**).

### 2. Check it works (optional, recommended)

In FileZilla: Protocol **FTP**, Encryption **Require explicit FTP over TLS**, host/user/password from above, port 21. Note what folder you land in:

- You see `index.html`, `.htaccess`, etc. directly → the account is rooted at `public_html`, so the server dir is `./`
- You see a folder per domain → the server dir is `/yourdomain.com/public_html/`

### 3. Add the GitHub secrets

GitHub → this repo → **Settings → Secrets and variables → Actions → New repository secret**:

| Secret | Value |
|---|---|
| `FTP_HOST` | Hostname from step 1.4 |
| `FTP_USERNAME` | Full username, e.g. `deploy@yourdomain.com` |
| `FTP_PASSWORD` | The account password |
| `FTP_SERVER_DIR` | `./` or `/yourdomain.com/public_html/`, from step 2 (must end in `/`) |

### 4. Deploy

Push to `main`, or go to **Actions → Deploy to SiteGround (FTPS) → Run workflow**. The first run uploads everything; later runs upload only changed files.

**Common FTPS errors**

- *Timeout / connection refused:* `FTP_HOST` is wrong. Use the hostname from FTP Credentials, not `https://...`.
- *530 Login incorrect:* username must include `@yourdomain.com`.
- *Files land in the wrong folder:* fix `FTP_SERVER_DIR`, then delete `.revenue-based-deploy-state.json` from the wrong folder on the server and re-run.
- *Files changed on the server by hand don't get overwritten:* the action trusts its state file. Delete `.revenue-based-deploy-state.json` on the server to force a full re-upload.

---

## Option B: SSH + rsync (manual)

SiteGround SSH is **key-only** (no passwords) on **port 18765**.

### 1. Make a deploy key (on your computer)

```bash
ssh-keygen -t ed25519 -C "github-deploy-revenue-based" -f ~/.ssh/siteground_revenue_based -N ""
```

This makes two files: `siteground_revenue_based` (private, goes to GitHub) and `siteground_revenue_based.pub` (public, goes to SiteGround). No passphrase, because GitHub Actions can't type one; that's why this key should be used for nothing else.

### 2. Add the public key to SiteGround

1. Site Tools → **Devs → SSH Keys Manager** → **Import** tab.
2. Name: `github-deploy`. Paste the contents of `siteground_revenue_based.pub`:
   ```bash
   cat ~/.ssh/siteground_revenue_based.pub
   ```
3. Click **Import**, then on the key's **⋮ menu → SSH Credentials** note **Hostname**, **Username** (looks like `u1234-abcdefghijkl`) and **Port** (`18765`).

### 3. Test from your computer

```bash
ssh -i ~/.ssh/siteground_revenue_based -p 18765 USERNAME@HOSTNAME "ls ~/www"
```

You'll see one folder per domain. The site lives at `www/yourdomain.com/public_html/`.

### 4. Add the GitHub secrets

| Secret | Value |
|---|---|
| `SSH_HOST` | Hostname from step 2.3 |
| `SSH_USERNAME` | Username from step 2.3 |
| `SSH_PORT` | `18765` |
| `SSH_REMOTE_DIR` | `www/yourdomain.com/public_html/` (must end in `/`) |
| `SSH_PRIVATE_KEY` | Entire contents of `~/.ssh/siteground_revenue_based`, including the `-----BEGIN` and `-----END` lines |

Print the private key to copy it:

```bash
cat ~/.ssh/siteground_revenue_based
```

### 5. Deploy

**Actions → Deploy to SiteGround (SSH / rsync) → Run workflow.** It defaults to **dry run**, which only lists what would change. Check the log, then run again with dry run unticked. Tick **delete remote** only if you want files on the server that aren't in the repo removed.

---

## SSL certificate and HTTPS

Separate from deploying, but needed for the site to load on `https://`.

1. Point the domain at SiteGround (nameservers or A record) and wait until it resolves. Let's Encrypt can't issue until it does.
2. Site Tools → **Security → SSL Manager** → Select domain → **Let's Encrypt** → **Get**. Include `www` if the site uses it. It renews automatically.
3. Site Tools → **Security → HTTPS Enforce** → turn **on**. This redirects all `http://` traffic to `https://` without editing `.htaccess`.
4. Check `https://yourdomain.com` and `https://www.yourdomain.com` both load with a padlock. If one shows a warning, the certificate is missing that hostname: reissue in SSL Manager including it.
5. If the page loads but the padlock says "not fully secure", some file links to `http://`. Change those links to `https://` or relative paths (`/img/logo.png`).

If you'd rather force HTTPS in the repo instead of step 3, add this to `.htaccess` at the site root:

```apache
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
```

---

## Security notes

- Secrets are only readable by workflows; the logs show their lengths, never their values.
- The FTP account and SSH key give write access to the site. If either leaks, delete it in Site Tools and create a new one, then update the GitHub secret.
- Use a dedicated FTP account and key for GitHub, not your main SiteGround login.

---

## Editing the site

Pages are generated. Edit the content in `_build/content_*.py` (shared layout in `_build/build.py`, styles in `assets/site.css`), then rebuild:

```bash
python3 _build/build.py
```

Commit the regenerated HTML with your edits. `_build/` and Markdown files are never uploaded to the server.
