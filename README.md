<h1 align="center">
  <img align="top" width="44" src="https://raw.githubusercontent.com/TerminusDeus/exodus-linux-release/refs/heads/main/assets/logo44.png">
  <span>Exodus Wallet Linux Releases</span>
</h1>


<p align="center">
  <a href="https://github.com/TerminusDeus/exodus-linux-release/releases/latest" target="_blank"><img alt="release" src="https://img.shields.io/github/v/release/TerminusDeus/exodus-linux-release?label=release&labelColor=%231e1e2e&color=%2300D4AA"></a>
  <span> </span>
  <a href="https://github.com/TerminusDeus/exodus-linux-release/actions/workflows/release.yml" target="_blank"><img alt="downloads" src="https://img.shields.io/github/actions/workflow/status/TerminusDeus/exodus-linux-release/release.yml?branch=main&labelColor=%231e1e2e&color=%2300D4AA"></a>
  <span> </span>
</p>

## Overview

GitHub Action to fetch the latest **Exodus Wallet** Linux `x86_64` build from [exodus.com/download](https://www.exodus.com/download/), convert it into an [AnyLinux AppImage](https://github.com/pkgforge-dev/Anylinux-AppImages), and publish a GitHub release.

## Why?

Exodus on Linux:
- ❌ Doesn't auto-update
- ❌ Doesn't provide a fixed versioned download URL
- ✅ Has a direct download link for each Linux `x86_64` release (`.zip` / `.deb`)

This makes it hard for Linux users to keep Exodus up to date, so this action solves that by:
- Fetching the latest version from the official [Exodus download page](https://www.exodus.com/download/)
- Checking if that version already exists as a GitHub release
- If not, downloading the original upstream `exodus-linux-x64-<VERSION>.zip`, converting it to a zero-dependency AnyLinux AppImage with [`quick-sharun`](https://github.com/pkgforge-dev/Anylinux-AppImages), generating SHA256 checksums, and publishing a release

Linux users can then update via GitHub releases, scripts, or AppImage managers using a consistent URL.

## Available Downloads

Each release includes:
- **x86_64 AppImage**: `Exodus-<VERSION>-x86_64.AppImage` (converted with `quick-sharun`, bundles its own runtime)
- **Original upstream archive**: `exodus-linux-x64-<VERSION>.zip`
- **SHA256 checksums**: `Exodus-<VERSION>-x86_64.AppImage.sha256`, `exodus-linux-x64-<VERSION>.zip.sha256`, and a combined `SHA256SUMS.txt`

> Only Linux `x86_64` builds are published. ARM64 and ARMv7 are not supported.

## Install with `bin`

Install and track the latest Exodus AppImage via the [`bin`](https://github.com/marcosnils/bin) CLI:

```bash
bin install -a https://github.com/TerminusDeus/exodus-linux-release
bin update exodus.appimage
```

## Install with `eget`

Grab the AppImage (or the original upstream archive) with [`eget`](https://github.com/efigence/eget):

```bash
# AppImage only
eget TerminusDeus/exodus-linux-release --asset AppImage

# Original upstream .zip archive
eget TerminusDeus/exodus-linux-release --asset zip

# Everything (AppImage + zip + checksums)
eget TerminusDeus/exodus-linux-release --all
```

## Setup Auto Updates with Gear Lever

To automate updates for your Exodus AppImage on Linux, use [Gear Lever](https://github.com/mijorus/gearlever). It supports update sources like GitHub releases and static URLs.

- **x86_64 (AppImage)**
  ```
  https://github.com/TerminusDeus/exodus-linux-release/releases/download/*/Exodus-*-x86_64.AppImage
  ```

This URL will allow automatic fetching of the latest releases. For more detailed instructions, refer to the [update guide](https://mijorus.it/posts/gearlever/update-url-info/).

## Linux Runtime Notes

- The AppImage is `x86_64` only.
- The AnyLinux AppImage bundles its own `uruntime`, so **no host `libfuse2` or newer glibc is required** on most distributions.
- If you run the original upstream `.zip`/`.deb` instead, standard Electron dependencies may apply.
- If FUSE is unavailable on your system, run the AppImage with `--appimage-extract-and-run`.
- If you encounter sandbox issues on some distributions, launch with `--no-sandbox`.

## 📅 Release Status
- **⏳ Last Released On**: 2026-12-31 21:04:45 UTC
- **🔄 Last Run**: 2027-01-01 23:14:25 UTC
