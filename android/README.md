# Fluid Music for Android

## Getting started

Open `android/` in Android Studio or Zed. The project uses Gradle Wrapper 9.6.0, Android Gradle Plugin 9.5.3, Kotlin 2.2.10, and Android SDK 37. The Gradle daemon requires JDK 25. Module source and target compatibility is Java 11. The minimum Android API level is 26.

Set up the SDK in Android Studio or set `sdk.dir` in `local.properties`. The first build needs a connection to download dependencies. Run the following from this directory.

```sh
./gradlew --max-workers=2 :app:assembleDebug :app:assembleDebugAndroidTest testDebugUnitTest lintDebug
```

The APK is written to `app/build/outputs/apk/debug/app-debug.apk`. In Zed, open `task: spawn` and select **Fluid Music · Valider le projet Android** to run the same checks.

## Device testing

Run the following commands with one authorized device listed by `adb devices`. Verify on both an API 26 emulator and a physical phone.

```sh
adb devices
./gradlew --max-workers=2 :app:installDebug
adb shell am start -W -n app.fluidmusic.player.debug/app.fluidmusic.player.MainActivity
./gradlew --max-workers=2 :app:connectedDebugAndroidTest
```

The debug build uses `app.fluidmusic.player.debug`. The release build uses `app.fluidmusic.player`. Both can be installed on the same device and store their data separately.

## Android documentation

- [Architecture and modules](docs/architecture.md)
- [Android specifications](docs/specifications.md)
- [Android Codex guidelines](AGENTS.md)
- [Roadmap and milestones](https://app.notion.com/p/43b07420b48a819296a8c50e69d3ab2f)

Acceptance criteria are tracked on the [Notion task board](https://app.notion.com/p/43307420b48a81fa839eedb9b411e04e).
