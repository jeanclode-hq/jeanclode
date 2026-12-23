# Changelog

## [1.15.1](https://github.com/jeanclode-hq/jeanclode/compare/v1.15.0...v1.15.1) (2026-12-23)


### Bug Fixes

* end LLM failover when the rate limit resets ([#131](https://github.com/jeanclode-hq/jeanclode/issues/131)) ([6994fb7](https://github.com/jeanclode-hq/jeanclode/commit/6994fb7bd88f67bc9af17d18957eeab509842b0f))

## [1.15.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.14.4...v1.15.0) (2026-12-21)


### Features

* **cli:** bump claude-agent-sdk to 0.2.201 for Opus 5.6 ([#119](https://github.com/jeanclode-hq/jeanclode/issues/119)) ([3359485](https://github.com/jeanclode-hq/jeanclode/commit/3359485b2866ab29ebd44764ba33faef5b19ed12))

## [1.14.4](https://github.com/jeanclode-hq/jeanclode/compare/v1.14.3...v1.14.4) (2026-12-21)


### Bug Fixes

* **frontend:** skip install scripts in the image build ([#117](https://github.com/jeanclode-hq/jeanclode/issues/117)) ([7112e11](https://github.com/jeanclode-hq/jeanclode/commit/7112e116807ac8e8f21764e4734abb270cb083cf))

## [1.14.3](https://github.com/jeanclode-hq/jeanclode/compare/v1.14.2...v1.14.3) (2026-12-21)


### Bug Fixes

* **frontend:** reveal scrollbar on hover with scrollbar-color ([#115](https://github.com/jeanclode-hq/jeanclode/issues/115)) ([8657cf6](https://github.com/jeanclode-hq/jeanclode/commit/8657cf63e56f4fd9dfb920fc07a195b8e1d083fe))

## [1.14.2](https://github.com/jeanclode-hq/jeanclode/compare/v1.14.1...v1.14.2) (2026-12-21)


### Bug Fixes

* **frontend:** show namespace picker scrollbar on hover ([#113](https://github.com/jeanclode-hq/jeanclode/issues/113)) ([e5c21dc](https://github.com/jeanclode-hq/jeanclode/commit/e5c21dca83e35c586a63603e3185ea1104b8ea52))

## [1.14.1](https://github.com/jeanclode-hq/jeanclode/compare/v1.14.0...v1.14.1) (2026-12-17)


### Bug Fixes

* **frontend:** drop direct @nuxt/icon dep so SSR resolves @iconify/utils ([#110](https://github.com/jeanclode-hq/jeanclode/issues/110)) ([f25a8ba](https://github.com/jeanclode-hq/jeanclode/commit/f25a8ba255d574091fe5dbbc26da8822a71e9a80))

## [1.14.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.13.2...v1.14.0) (2026-12-16)


### Miscellaneous Chores

* release 1.14.0 ([#108](https://github.com/jeanclode-hq/jeanclode/issues/108)) ([417bf39](https://github.com/jeanclode-hq/jeanclode/commit/417bf3962cd65825cc8539fd69384eabb6771fe9))

## [1.13.2](https://github.com/jeanclode-hq/jeanclode/compare/v1.13.1...v1.13.2) (2026-10-14)


### Bug Fixes

* **backend:** stop the stale reaper failing respond executions queued behind another ([#91](https://github.com/jeanclode-hq/jeanclode/issues/91)) ([92a0f20](https://github.com/jeanclode-hq/jeanclode/commit/92a0f206985bc0db9310f6fbefa843f0766258cf))

## [1.13.1](https://github.com/jeanclode-hq/jeanclode/compare/v1.13.0...v1.13.1) (2026-10-14)


### Bug Fixes

* **security-proxy:** a bare allowlist entry no longer shadows an oauth2 upstream ([#89](https://github.com/jeanclode-hq/jeanclode/issues/89)) ([77510bd](https://github.com/jeanclode-hq/jeanclode/commit/77510bd1e79e112d90e1bc8901ff33f50b3a832b))

## [1.13.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.12.3...v1.13.0) (2026-10-13)


### Features

* org-level network allowlist with an aggregated view, demo browser through the proxy ([#83](https://github.com/jeanclode-hq/jeanclode/issues/83)) ([4bcb788](https://github.com/jeanclode-hq/jeanclode/commit/4bcb7886113785e50dbaacafd84b4873fea0c239))
* **review:** run the analyzers and fact-checker at xhigh effort ([#87](https://github.com/jeanclode-hq/jeanclode/issues/87)) ([76864a0](https://github.com/jeanclode-hq/jeanclode/commit/76864a0d5e3f61aab8302b4aa0e2687b8ee30c42))


### Bug Fixes

* **backend:** keep /health free of database and Redis checks ([#86](https://github.com/jeanclode-hq/jeanclode/issues/86)) ([e9f8fc4](https://github.com/jeanclode-hq/jeanclode/commit/e9f8fc45641eb7f69841c0ed43e8a50c90328427))
* **cli:** respond reads every comment of a GitLab issue, glab shows only 20 by default ([#84](https://github.com/jeanclode-hq/jeanclode/issues/84)) ([e70c266](https://github.com/jeanclode-hq/jeanclode/commit/e70c266c9985bfdd7c777a1090fdc2d0ddfdd107))

## [1.12.3](https://github.com/jeanclode-hq/jeanclode/compare/v1.12.2...v1.12.3) (2026-10-08)


### Bug Fixes

* **k8s:** raise worker memory limit to 8Gi ([#80](https://github.com/jeanclode-hq/jeanclode/issues/80)) ([ac39306](https://github.com/jeanclode-hq/jeanclode/commit/ac39306ec7d0ac6a1a8cad13cd0f054d21cf5d72))

## [1.12.2](https://github.com/jeanclode-hq/jeanclode/compare/v1.12.1...v1.12.2) (2026-10-06)


### Bug Fixes

* **cli:** make demo videos readable with a cursor and an annotation layer ([#76](https://github.com/jeanclode-hq/jeanclode/issues/76)) ([81dc59a](https://github.com/jeanclode-hq/jeanclode/commit/81dc59aabffb6db356fd0e614da716aa870b526d))

## [1.12.1](https://github.com/jeanclode-hq/jeanclode/compare/v1.12.0...v1.12.1) (2026-10-06)


### Bug Fixes

* **cli:** survive oversized tool results and report workflow errors in the status note ([#75](https://github.com/jeanclode-hq/jeanclode/issues/75)) ([f5339af](https://github.com/jeanclode-hq/jeanclode/commit/f5339af3fd4a3ce815aa797927d0e78f15468e37))

## [1.12.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.11.0...v1.12.0) (2026-10-06)


### Features

* **security-proxy:** placeholder secrets and cookies so agents can log in to web apps ([#70](https://github.com/jeanclode-hq/jeanclode/issues/70)) ([2d4203e](https://github.com/jeanclode-hq/jeanclode/commit/2d4203e52b1a34ac8ce7da8bf280da751730705d))

## [1.11.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.10.0...v1.11.0) (2026-10-05)


### Features

* **issue-resolve:** demo gate records UI fixes before review ([#65](https://github.com/jeanclode-hq/jeanclode/issues/65)) ([5c989e5](https://github.com/jeanclode-hq/jeanclode/commit/5c989e512e7dfc1de9a453358baf00cc0659196d))
* **website:** show the demo gate on the landing page ([#66](https://github.com/jeanclode-hq/jeanclode/issues/66)) ([966d372](https://github.com/jeanclode-hq/jeanclode/commit/966d3725111dd60794bfa35d4a78f67710bfb0f8))

## [1.10.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.9.0...v1.10.0) (2026-10-04)


### Features

* **plugins:** support any GitHub/GitLab skill source and every git-based marketplace plugin source ([#61](https://github.com/jeanclode-hq/jeanclode/issues/61)) ([36981a1](https://github.com/jeanclode-hq/jeanclode/commit/36981a167548a73798d92bf8cd2bb4dcdd1340fe))

## [1.9.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.8.1...v1.9.0) (2026-10-01)


### Features

* **ci-watch:** give long pipelines room to finish ([#59](https://github.com/jeanclode-hq/jeanclode/issues/59)) ([e371fcf](https://github.com/jeanclode-hq/jeanclode/commit/e371fcf5879cb1abf3059ec5f9e54f903741ba64))

## [1.8.1](https://github.com/jeanclode-hq/jeanclode/compare/v1.8.0...v1.8.1) (2026-09-30)


### Bug Fixes

* **status-comment:** only match comments that start with the status marker ([0343533](https://github.com/jeanclode-hq/jeanclode/commit/034353386dc7b5c52303f1f2dfe6c79e91374ef9))

## [1.8.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.7.0...v1.8.0) (2026-09-29)


### Features

* pick Claude models by family alias, bump to Sonnet 5.5 and GPT-6 ([#56](https://github.com/jeanclode-hq/jeanclode/issues/56)) ([884831b](https://github.com/jeanclode-hq/jeanclode/commit/884831b7afc4eb5318ad8d205ba59c702d113512))

## [1.7.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.6.0...v1.7.0) (2026-09-28)


### Features

* bump claude-agent-sdk to 0.2.160 for Opus 5.5 ([1f6599a](https://github.com/jeanclode-hq/jeanclode/commit/1f6599abca655f96a7e38551e600fe4c8bd33b22))

## [1.6.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.5.1...v1.6.0) (2026-09-28)


### Features

* **issue-resolve:** let triage pick the base branch ([#53](https://github.com/jeanclode-hq/jeanclode/issues/53)) ([464e36d](https://github.com/jeanclode-hq/jeanclode/commit/464e36d9d76ba9db75c0cd1c3cd94de912a6c415))

## [1.5.1](https://github.com/jeanclode-hq/jeanclode/compare/v1.5.0...v1.5.1) (2026-09-28)


### Bug Fixes

* **webhooks:** scope repository lookup by provider and host ([#51](https://github.com/jeanclode-hq/jeanclode/issues/51)) ([ea7789c](https://github.com/jeanclode-hq/jeanclode/commit/ea7789ce739dcd4711baeb354da53d4cc34240aa))

## [1.5.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.4.0...v1.5.0) (2026-09-26)


### Features

* daily memory curator with soft delete and tighter write rules ([1a0f261](https://github.com/jeanclode-hq/jeanclode/commit/1a0f261715ba56da342d0775696b94f1aac5487a))
* **memory:** curate every due entry in one run ([4b5f7a6](https://github.com/jeanclode-hq/jeanclode/commit/4b5f7a6bb0842c4b001672b68cb07adf2ba8d52f))


### Bug Fixes

* **security-proxy:** stream repo archive downloads ([#48](https://github.com/jeanclode-hq/jeanclode/issues/48)) ([d6f6577](https://github.com/jeanclode-hq/jeanclode/commit/d6f6577200369148bc0141bfa1b7863abc3d96fc))

## [1.4.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.3.2...v1.4.0) (2026-09-25)


### Features

* let triage choose the fixer's LLM credential and model tier ([#44](https://github.com/jeanclode-hq/jeanclode/issues/44)) ([3a2291a](https://github.com/jeanclode-hq/jeanclode/commit/3a2291a886818ea10feef8a1a8b7359208cd5edb))


### Bug Fixes

* **backend:** only fix/resolve runs drive an issue's status ([#45](https://github.com/jeanclode-hq/jeanclode/issues/45)) ([8f14a9a](https://github.com/jeanclode-hq/jeanclode/commit/8f14a9a9f43ce814be3b308d2c2b056e9f1282da))

## [1.3.2](https://github.com/jeanclode-hq/jeanclode/compare/v1.3.1...v1.3.2) (2026-09-24)


### Bug Fixes

* **backend:** give the multi-credential migration its own revision id ([#40](https://github.com/jeanclode-hq/jeanclode/issues/40)) ([74c7b5b](https://github.com/jeanclode-hq/jeanclode/commit/74c7b5bddc23d16af5018bfd988398ac2c9a40ee))

## [1.3.1](https://github.com/jeanclode-hq/jeanclode/compare/v1.3.0...v1.3.1) (2026-09-24)


### Bug Fixes

* **backend:** build the image from uv.lock instead of floating deps ([#38](https://github.com/jeanclode-hq/jeanclode/issues/38)) ([2018a30](https://github.com/jeanclode-hq/jeanclode/commit/2018a30bd49d9073cf3d2473c31545d9aa558b71))

## [1.3.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.2.0...v1.3.0) (2026-09-24)


### Features

* **cli:** log what each agent session loaded, raise fixer max turns to 250 ([#37](https://github.com/jeanclode-hq/jeanclode/issues/37)) ([991c55e](https://github.com/jeanclode-hq/jeanclode/commit/991c55ed67bef103b244b9067776eb49abad8f01))
* several auths per skill or MCP server, plus a host-only "no auth" type ([#36](https://github.com/jeanclode-hq/jeanclode/issues/36)) ([2f07777](https://github.com/jeanclode-hq/jeanclode/commit/2f077770c2e1e7d94b70d2b52d30ed0fa6c0ce74))


### Bug Fixes

* **backend:** exclude GitLab bot accounts from top users ([#34](https://github.com/jeanclode-hq/jeanclode/issues/34)) ([1b88e95](https://github.com/jeanclode-hq/jeanclode/commit/1b88e950149c2210772b55b60b1b3fce0b96addd))

## [1.2.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.1.4...v1.2.0) (2026-09-24)


### Features

* add better stats and ui and a guide ([a121b9a](https://github.com/jeanclode-hq/jeanclode/commit/a121b9afe41724eff1bd83914c7dbf24b16b99a1))

## [1.1.4](https://github.com/jeanclode-hq/jeanclode/compare/v1.1.3...v1.1.4) (2026-09-17)


### Bug Fixes

* **respond:** clone related repos for cross-repo context, tighten no-PR guardrail ([#28](https://github.com/jeanclode-hq/jeanclode/issues/28)) ([256abb6](https://github.com/jeanclode-hq/jeanclode/commit/256abb6e1030078f1e85bd024436bbab6448ffa5))
* **security-proxy,cli:** stream git clone responses, retry transient clone failures ([#30](https://github.com/jeanclode-hq/jeanclode/issues/30)) ([af01f11](https://github.com/jeanclode-hq/jeanclode/commit/af01f11f509c60e959548908e681fbc16790393c))

## [1.1.3](https://github.com/jeanclode-hq/jeanclode/compare/v1.1.2...v1.1.3) (2026-09-16)


### Bug Fixes

* **dashboard:** order and date the issues list by first_seen ([#26](https://github.com/jeanclode-hq/jeanclode/issues/26)) ([aa047bf](https://github.com/jeanclode-hq/jeanclode/commit/aa047bf78c6af440a0a4113ca651a91a43eb7811))

## [1.1.2](https://github.com/jeanclode-hq/jeanclode/compare/v1.1.1...v1.1.2) (2026-09-16)


### Bug Fixes

* **backend:** dispatch workflows on labels set when a PR/issue is created ([#24](https://github.com/jeanclode-hq/jeanclode/issues/24)) ([cad4089](https://github.com/jeanclode-hq/jeanclode/commit/cad4089d56f33c13e10f6dc97cf8b1436ea8b09a))

## [1.1.1](https://github.com/jeanclode-hq/jeanclode/compare/v1.1.0...v1.1.1) (2026-09-14)


### Bug Fixes

* **backend:** scope Sentry dispatch gate and concurrency perimeter to the connected root org ([7d426f6](https://github.com/jeanclode-hq/jeanclode/commit/7d426f6306854f0cf51d1b37caa80737b35c7539))

## [1.1.0](https://github.com/jeanclode-hq/jeanclode/compare/v1.0.1...v1.1.0) (2026-09-14)


### Features

* **cli:** per-file changes dropdown in PR summary, noise files kept out of agent diffs ([#21](https://github.com/jeanclode-hq/jeanclode/issues/21)) ([adbebe2](https://github.com/jeanclode-hq/jeanclode/commit/adbebe2e0020b2773ea1bcbb0154725facef9e8e))

## [1.0.1](https://github.com/jeanclode-hq/jeanclode/compare/v1.0.0...v1.0.1) (2026-09-13)


### Bug Fixes

* **frontend:** raise integration cards and brighten placeholders ([2b98a91](https://github.com/jeanclode-hq/jeanclode/commit/2b98a919fb6f796595b32135b2bcc24988a367e5))

## 1.0.0 (2026-09-14)

First public release.
