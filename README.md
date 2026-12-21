Install the stable macOS release of [Rex](https://www.superlogical.com/rex/download) with Homebrew.

```sh
brew install --cask chungweileong94/tap/rex
```

The cask pins a versioned DMG and its SHA-256. The updater reads the vendor's
stable Sparkle appcast, verifies the appcast and the DMG with Rex's Ed25519 key,
and refuses downgrades or checksum changes for a published build.

## Skills Sync

Manage agent skills and sync reviewed revisions between machines with [Skills Sync](https://github.com/chungweileong94/skills-sync).

```sh
brew install chungweileong94/tap/skills-sync
skills-sync doctor
```

Both `skills-sync` and `ss` use Homebrew's keg-only Node 24. The Skills Sync
release workflow updates the npm tarball URL and SHA-256 after publication.

To refresh the formula manually, run `python3 scripts/update_skills_sync.py 0.5.0`
from the tap checkout, replacing `0.5.0` with the published npm version.
The updater rejects downgrades and checksum changes for the same version.
