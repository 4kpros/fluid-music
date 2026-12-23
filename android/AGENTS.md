# Fluid Music for Android

Follow the [repository guidelines](../AGENTS.md).

- Work in `android/` for the MVP. Use Kotlin, Compose, and Material 3. Keep local playback available offline without an account or telemetry.
- Use feature-oriented presentation packages. Put each screen, its state, its ViewModel, and its feature-specific components under `presentation/<feature>` in the owning module. Use `ui/` for shared Compose code, theme, and navigation.
- Keep `:core:audio` and `:feature:library` independent and wire them together in `:app`. Centralize dependency versions in `android/gradle/libs.versions.toml`.
- Give the Android service access to the catalog independently of Compose. Route playback commands through the phone's shared session. [Android architecture](docs/architecture.md)
- Check the [specifications](docs/specifications.md) for the current milestone.
- Define visible text, accessibility labels, and plurals in English in the default Android resources. Read those resources from Compose so translations can be added later.

## Validation

From this directory, run `./gradlew --max-workers=2 :app:assembleDebug :app:assembleDebugAndroidTest testDebugUnitTest lintDebug`. Follow the [README](README.md) for device testing. Report blocked commands and pending tests.
