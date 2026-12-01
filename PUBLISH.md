# Publishing the audited Git history

The complete 58-commit research checkout and its tags are in the [verified source distribution](https://github.com/Raavvaa/BlueAgent/tree/eb56c9bc250af361b114b5b28e31692db494b761). Its restored HEAD is `123b307ae1e051d46740e6fdaae4eb33590513de`. An additional documentation commit on GitHub main links the public distribution. This small incremental bundle joins that documentation to the archived sources and keeps the original commit IDs.

From a full restored checkout, run the commands below with the path of this distribution checkout. Both the restored archive and this directory are needed. The signer-in must own Raavvaa/BlueAgent. The bundle SHA-256 is `d749f66bdd0b307c52511c8ee843b93f378f3eb9cc59ec9d35e3bdc177fc21a7`.

```sh
git bundle verify ../distribution/publish-ready.bundle
git fetch ../distribution/publish-ready.bundle refs/heads/publication/with-public-readme:refs/heads/publication/with-public-readme
git switch publication/with-public-readme
git rev-parse HEAD
```

Expected publication HEAD: `b3a65b3a001bf24ff85f63a8a3f0f7af5eb3fbb4`. This tree differs from the audited release only in README.md and docs/PUBLICATION_STATUS.md. Follow docs/PUBLISH.md after authenticating with GitHub CLI as Raavvaa. Fetch the current GitHub main first and verify it is an ancestor of the publication HEAD. Stop on divergence and inspect the new work. The release tag stays on the audited revision.
