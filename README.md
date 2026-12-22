Install the stable macOS release of [Rex](https://www.superlogical.com/rex/download) with Homebrew.

```sh
brew install --cask chungweileong94/tap/rex
```

The cask pins a versioned DMG and its SHA-256. The updater reads the vendor's
stable Sparkle appcast, verifies the appcast and the DMG with Rex's Ed25519 key,
and refuses downgrades or checksum changes for a published build.
