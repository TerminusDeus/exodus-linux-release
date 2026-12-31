# Exodus Wallet Linux Release Rules

- Target `TerminusDeus/exodus-linux-release` to automate Linux `x86_64` releases of **Exodus Wallet** (`https://www.exodus.com/download/`).
- Publish **both** the converted **AnyLinux AppImage** (`Exodus-<VERSION>-x86_64.AppImage`) **and** the original upstream Linux archive (`exodus-linux-x64-<VERSION>.zip`), along with `.sha256` checksum files.
- Publish releases with standard `v<VERSION>` tags (non-prerelease) so both `bin` and `eget` detect and update releases automatically.
- Check `gh release view "v${VERSION}"` before downloading or building to avoid duplicate runs.
- Use `${{ secrets.GITHUB_TOKEN }}` inside workflows and never hardcode credentials.