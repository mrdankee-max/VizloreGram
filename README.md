# VizloreGram Android rebuild

This repository contains the GitHub Actions build recipe. The original APK must be uploaded to the repository root as `UpGiwGramAndroid.apk` (or supplied as a workflow artifact); it is not included yet because the GitHub connection cannot upload large binary files from this chat.

## Build
1. Upload your APK to the repository root with the exact name `UpGiwGramAndroid.apk`.
2. Open **Actions** → **Build VizloreGram APK** → **Run workflow** (or push the APK).
3. Download the `VizloreGram-APK` artifact from the completed run.

The workflow decodes the APK with Apktool, changes visible/text branding to VizloreGram, rebuilds and signs it with a temporary CI key.

## Limitations
- Apktool reconstructs Smali/resources, not the original Android Studio Java/Kotlin/Gradle project.
- Package/application ID is deliberately unchanged to avoid unsafe global package renaming.
- A newly signed APK cannot update-install over the original unless the original signing key is used. Uninstall the original first if Android reports a signature conflict.
- Native libraries are not binary-patched.
- Only use this with software you own or are authorized to modify.
