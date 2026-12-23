# Fluid Music for Android

## Getting started

Open `android/` as the Gradle project root. The project uses Gradle Wrapper 9.6.0, Android Gradle Plugin 9.5.3, Kotlin 2.2.10, and Android SDK 37. The Gradle daemon requires JDK 25. Module source and target compatibility is Java 11. The minimum Android API level is 26.

Set up the SDK in Android Studio or set `sdk.dir` in `local.properties`. The first build needs a connection to download dependencies. Run the following from this directory.

```sh
./gradlew --max-workers=2 :app:assembleDebug :app:assembleDebugAndroidTest testDebugUnitTest lintDebug
```

The debug APK is written to `app/build/outputs/apk/debug/app-debug.apk`. Generated APKs and Android App Bundles are ignored by Git.

GitHub Actions runs the same Gradle checks on pull requests that change the Android project. See the [Android CI workflow](../.github/workflows/android-ci.yml). Device testing is a separate step. Keep the SDK packages in the workflow in sync when updating the project's compile SDK.

## Device testing

Run the following commands with one authorized device listed by `adb devices`. Verify on both an API 26 emulator and a physical phone.

```sh
adb devices
./gradlew --max-workers=2 :app:installDebug
adb shell am start -W -n app.fluidmusic.player.debug/app.fluidmusic.player.MainActivity
./gradlew --max-workers=2 :app:connectedDebugAndroidTest
```

The debug build uses `app.fluidmusic.player.debug`. The release build uses `app.fluidmusic.player`. Both can be installed on the same device and store their data separately.

When recording a device test, include the device or emulator model, Android API level, and app version. Confirm that the launch command succeeds and the screen displays **Fluid Music**.

## App versioning

Set the Android version in [the Gradle version catalog](gradle/libs.versions.toml). `appVersionName` is the user-facing version. Debug builds append `-debug`, so a release version of `0.1.0` gives `0.1.0-debug` locally.

`appVersionCode` is the internal Android version. Increase it before each new upload to Google Play, including uploads to test tracks. The next code must exceed any code already used for the release application ID. Local debug builds can reuse the current code.

Use `:app:assembleDebug` for a local APK. Release signing and store submission will be configured when the first distribution build is needed.

## Android documentation

- [Architecture and modules](docs/architecture.md)
- [Android specifications](docs/specifications.md)
