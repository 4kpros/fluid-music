# Android architecture

| Module | Responsibility |
| --- | --- |
| `:app` | Phone application. Wires together navigation, permissions, theming, and the Android service. |
| `:core:audio` | Will contain Media3, the queue, and the playback session. The service will own the phone's single player instance. |
| `:feature:library` | Will contain access to MediaStore and the library screens. The catalog will be accessible independently of Compose. |

`:app` depends on both Android modules, which are independent of one another. The app will supply the catalog to the service. Selecting a track will pass its URI to `:app`, which will forward it to the playback controller. All playback screens will observe the same session.

## Compose foundation

`MyApp` is the Android `Application` class registered in the manifest. It is the entry point for process-wide initialization. `MainActivity` is the single activity. It enables edge-to-edge rendering and sets the Compose content with `AppTheme` and `MainNavGraph`. The startup screen is the initial destination and uses the default English string resources.

| Package in `:app` | Responsibility |
| --- | --- |
| `ui/navigation` | Defines route identifiers in `MainRoutes.kt` and maps them to screens in `MainNavGraph.kt`. |
| `ui/base` | Contains the shared screen layouts. `BaseScreen` applies safe system insets. `FullScreen` leaves inset handling to its content. |
| `ui/theme` | Defines the solid Material 3 palette, typography, shapes, and shared dimensions. The theme follows the system appearance and supports optional dynamic colors. |
| `presentation/startup` | Contains the startup screen and its light and dark previews. It uses `BaseScreen`. |

`MainActivity` creates the navigation controller in Compose and passes it to the graph. The graph handles navigation and passes callbacks to screens. For a new screen, declare its route in `MainRoutes.kt`, then register it as a Compose destination.

Group screens, screen state, ViewModels, and feature-specific components under `presentation/<feature>` in the module that owns them. Keep shared Compose code under `ui/`. Keep catalog access in `:feature:library` and playback helpers in `:core:audio`. Wire concrete dependencies in `:app` as they are introduced. Screen ViewModels should follow their navigation destination or graph. The audio service will own playback state independently of the UI lifecycle.

## Appearance

`AppAppearance` supplies the light and dark palettes, typography, shapes, and dimensions to `AppTheme`. `RoundedShapes` provides the shared corner shapes. Screens read colors, typography, and shapes from Material 3. Use `dimensions.spacing` for padding and gaps and `dimensions.iconSizes` for icon sizes.

Keep visible text, content descriptions, and plurals in the default English resource files. Use `typographyFor` to adjust the font family and relative text size. The startup previews cover light and dark appearances and include an example of custom typography.

### Color roles

`Color.kt` holds the named palette values. `ColorTheme.kt` assigns them to the light and dark Material 3 roles. Use `MaterialTheme.colorScheme` for accents, surfaces, outlines, and errors. Pair a background with its matching foreground role, such as `primaryContainer` with `onPrimaryContainer`.

`ColorStatus.kt` maps named values from `Color.kt` to the success, warning, and informational roles exposed through `statusColors`. Pair `accent` with `onAccent` or `container` with `onContainer`. Combine status colors with a label or icon so the meaning is also clear without color. Errors use the Material 3 error roles.

`AppAppearance` can supply both color schemes and status palettes. When enabled on a compatible device, Android dynamic color supplies the Material 3 scheme. The selected appearance continues to supply the status palette.

## Planned integrations

- Android Auto will use the phone's catalog and session. Its configuration will be added to `:app` during the corresponding V1 task.
- Headset controls and compatible Wear OS controls will operate the phone's session. A dedicated Wear OS app would warrant a `:wear` target.
- A standalone app installed in a car would warrant an `:automotive` target for Android Automotive OS, with access to its own files.
- The catalog can move to `:core:library` when a second target needs to reuse it.
- Sync, cross-device playback handoff, and local-network remote control are planned for V2.
