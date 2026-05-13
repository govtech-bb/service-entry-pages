# How to push this to GovTechBB

This file is for the initial push. Once the repo is live on GitHub, you can delete it.

## 1. Create the empty repo on GitHub

The fastest way is the `gh` CLI:

```sh
gh repo create GovTechBB/service-entry-pages \
  --public \
  --description "Citizen-facing entry pages for every Government of Barbados form. Tells you what you need before you start." \
  --homepage "https://govtechbb.github.io/service-entry-pages/"
```

If you don't have `gh` installed, create it manually in the GitHub UI under [GovTechBB](https://github.com/organizations/GovTechBB/repositories/new):
- Name: `service-entry-pages`
- Visibility: Public
- Don't initialise with a README, .gitignore or LICENSE – we already have them.

## 2. Initialise and push from this folder

```sh
cd "$(pwd)"  # this should be /Users/abisola/Documents/Public Digital/GovTech/forms/service-entry-pages

git init -b main
git add .
git commit -m "Initial commit: 95 entry pages, working draft"
git remote add origin git@github.com:GovTechBB/service-entry-pages.git
git push -u origin main
```

## 3. Enable GitHub Pages

In the repo settings on GitHub:

1. Go to **Settings → Pages**.
2. Under **Build and deployment**, set **Source** to **GitHub Actions**.
3. The first push to `main` will trigger `.github/workflows/deploy.yml`. After it finishes (~2 minutes), the site will be live at:

   <https://govtechbb.github.io/service-entry-pages/>

## 4. (Optional) Branch protection

Once the team is happy with the layout:

1. **Settings → Branches → Add rule** for `main`.
2. Require pull requests, at least 1 reviewer, status checks must pass.
3. This makes the CI workflow in `.github/workflows/ci.yml` block merges that break the build.

## 5. Delete this file

```sh
git rm PUSH.md
git commit -m "Drop push instructions"
git push
```
