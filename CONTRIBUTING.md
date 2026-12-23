# Contributing

Use short branches such as feature/g1-32-memory. Submit related contract, implementation and test changes together. Include the profile ID, revision, affected paths and evidence type in the pull request.

Every pull request closes an issue in this repository: open the issue first, then write `Fixes #<number>` in the pull request description. [pr-policy.yml](.github/workflows/pr-policy.yml) checks this. A link to an issue in another repository does not count.

Edit the JSON file for a mix change and update the README matrix. A new target also needs an explicit roadmap entry in tools/profiles.py. Run both checks in the quick start. Keep prior releases accessible using Git tags such as v0.1.0. Record hardware revisions separately from release tags.

Keep generated build outputs, private keys and restricted hardware design files outside Git. Contributions are accepted under the repository's MIT license (see [LICENSE](LICENSE)).

- Do not add GitHub Actions workflow files. This repository may only have the workflow files listed in governance/workflows.json in embeddedos-org/.github (ci.yml, pr-policy.yml, codeql.yml, scorecard.yml, scheduled.yml, release.yml, docs.yml). Add a job to one of those files; CI's workflow-guard job fails on any other file.
