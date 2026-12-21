# Android architecture

| Module | Responsibility |
| --- | --- |
| `:app` | Phone application. Wires together navigation, permissions, theming, and the Android service. |
| `:core:audio` | Will contain Media3, the queue, and the playback session. The service will own the phone's single player instance. |
| `:feature:library` | Will contain access to MediaStore and the library screens. The catalog will be accessible independently of Compose. |

`:app` depends on both Android modules, which are independent of one another. The app will supply the catalog to the service. Selecting a track will pass its URI to `:app`, which will forward it to the playback controller. All playback screens will observe the same session.

## Planned integrations

- Android Auto will use the phone's catalog and session. Its configuration will be added to `:app` during the corresponding V1 task.
- Headset controls and compatible Wear OS controls will operate the phone's session. A dedicated Wear OS app would warrant a `:wear` target.
- A standalone app installed in a car would warrant an `:automotive` target for Android Automotive OS, with access to its own files.
- The catalog can move to `:core:library` when a second target needs to reuse it.
- Sync, cross-device playback handoff, and local-network remote control are planned for V2.

[Technical decisions in Notion](https://app.notion.com/p/43b07420b48a812aadadecf05326fab6)
