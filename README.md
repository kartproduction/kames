# Kames

Classic and Nepali games from Kart Production: Bagh-chal, Chungi, Guccha, Keshey, Ludo, chess and Tic-Tac-Toe. Play with friends, against the computer or on your own. Everything runs on your device and works offline.

**Official source (the only one):** this repository, https://github.com/kartproduction/kames, and the website https://kartproduction.github.io/kames/. Copies elsewhere are not from Kart Production.

Kames used to be part of [Kauncher](https://kartproduction.github.io/kauncher/) and is now its own app.

## Get it

| Where | How |
|---|---|
| **Web** | https://kartproduction.github.io/kames/ . Open it, then use **Install from Browser** (or your browser's install button) to add it like an app. |
| **Android** | [Download Kames.apk](https://github.com/kartproduction/kames/releases/latest/download/Kames.apk), open it and allow "install unknown apps" when asked. |
| **Windows** | [Download Kames-Windows.exe](https://github.com/kartproduction/kames/releases/latest/download/Kames-Windows.exe). If Smart App Control blocks it (the file is not code-signed), use **Install from Browser** in Microsoft Edge instead. |

## How it is built

Every push to `main` runs **Actions → Build Kames** (you can also run it by hand):

1. **web** publishes the website to GitHub Pages.
2. **apk** builds the Android app with Capacitor, publishes `Kames.apk` to the **latest** release and saves `Kames.aab` (for Google Play) under the run’s **Artifacts**. The AAB needs the signing secrets.
3. **windows** builds the Windows app with Electron and adds `Kames-Windows.exe` to the same release.

During the build, `scripts/build-css.py` compiles the styles when it can, and `scripts/localize.py` saves Tailwind, the fonts and the icons inside the app, so the Android and Windows apps work without internet. If either step fails, the app still works online.

One-time setup:

- **Settings → Pages → Source: GitHub Actions.**
- **Signed APK (recommended):** add the repository secrets `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS` and `KEY_PASSWORD`, and always use the same key. Without them the workflow publishes a debug-signed APK, and Android will not update an app over one signed with a different key.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole app (all games inside) |
| `sw.js`, `manifest.webmanifest`, `icon.svg`, `icon-192.png`, `icon-512.png` | Offline cache and install-to-home-screen files |
| `assets/` | Source images for the Android launcher icon |
| `capacitor.config.json`, `package.json`, `patch_android.py` | Android build |
| `desktop/` | Windows app (Electron) |
| `scripts/build-css.py`, `scripts/localize.py` | Compile the styles and save the libraries for offline use |
| `.github/workflows/build.yml` | The build |

## When you change the app

After editing `index.html`, raise the cache version at the top of `sw.js` (for example `kames-v1` to `kames-v2`), so people who already opened the web app get the new files.

## License

Copyright (c) 2026 Kart Production. All rights reserved. See [LICENSE](LICENSE).
