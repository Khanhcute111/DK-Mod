# DK Mod

A personal, community-maintained Android app patcher fork based on the GPL-3.0-licensed Morphe Manager project.

## Branding

- App name: **DK Mod**
- Package ID: `app.dkmod.manager`
- App launcher icon: the custom cat illustration supplied by the project owner
- App background: the supplied outdoor mirror portrait
- About screen identifies this build as **DK Mod • by DK**

## Build

Open **Actions → Build DK Mod APK → Run workflow**. The workflow downloads the upstream source at the pinned `v2.8.0` release, applies the custom branding overlay from this repository, builds the release APK, and uploads it as a workflow artifact.

The APK is signed with the Android debug key for personal testing. It is not a Play Store release. Install it as a separate app; it uses its own package ID and signing key.

## Source and license

DK Mod is a modified build of [Morphe Manager](https://github.com/MorpheApp/morphe-manager), pinned to [v2.8.0](https://github.com/MorpheApp/morphe-manager/releases/tag/v2.8.0). The upstream project is licensed under **GNU GPL v3.0**. Its copyright notices and license are retained in the downloaded source tree used by the build. This repository contains the branding overlay and build workflow; the upstream source remains available at the link above.

DK Mod is an independent community fork and is not affiliated with or endorsed by the upstream developers.


Build environment note: API 37.1 preview components are requested from the Android SDK preview channel by the workflow.
