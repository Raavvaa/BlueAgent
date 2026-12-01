# Publishing the technical r2 source

The single distribution restore in [README.md](README.md) produces the complete audited project at `5e7da548d025a969f3ca8821dbf4a873f96c4585`, including tag `technical-audit-2026-12-01.2`, the source and its original history. The SHA-256 of the resulting bundle is `6b0ec6b7b068e3cbc9f793274a0eb5712360080248e8759e2a84ea06d07efaa1`. This is the same complete bundle included in the r2 technical release ZIP.

The release retains the earlier GitHub main commit `75855a608a65aea5e27dd9d325b149993a7cf38f` as an ancestor. For a native publication, follow `docs/PUBLISH.md` in the restored project with owner-authorized Git push credentials. Fetch the current main and inspect any later changes before a fast-forward push. The later link-only GitHub main commit `22d4e958885d8e21a623966fb74fb9cffba7a80c` was published after this bundle. To promote the source to main, reconcile both histories before pushing.

[The original r1 distribution](https://github.com/Raavvaa/BlueAgent/tree/eb56c9bc250af361b114b5b28e31692db494b761) and [the intermediate documentation join](https://github.com/Raavvaa/BlueAgent/tree/77459dc71590eea5384489921a40f76053cca3e6) remain available at their immutable commits. Their assembly instructions and additional join bundle apply to those versions.

The companion PDF records checks performed before the r2 CI lint correction. Each [GitHub Actions run](https://github.com/Raavvaa/BlueAgent/actions) identifies its own commit and check result.
