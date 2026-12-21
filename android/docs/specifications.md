# Android specifications

This document summarizes the scope agreed in Notion. See the references for detailed decisions and task order.

## Android MVP

### Local library

- Request audio access when the user first opens the library. Once access is granted, index the files visible to Android and display progress. Handle denied or revoked access, an empty library, and errors.
- Show Tracks, Albums, Artists, and Favorites. Search by track, album, and artist with case- and accent-insensitive matching. Allow users to add or remove tracks from Favorites.
- Detect added and removed files, offer a manual refresh, and preserve favorites when their files can still be identified. Keep distinct files separate even when their tags match.
- Fall back to the filename when the title is missing and to a placeholder when artwork is missing.

### Playback and interface

- Play, pause, resume, and seek within a track. Manage the queue and restore the last queue and position on the same device. Support gapless playback for compatible tracks.
- Play in the background. Use the same playback session for notifications, lock-screen controls, and compatible headset controls.
- Provide a ten-band graphic equalizer with immediate toggling, built-in and user presets, preamp gain, and clipping protection.
- Use Compose and Material 3 with the solid theme. Include the library, search, favorites, mini-player, full player, queue, equalizer, and essential settings. Use English by default for the interface, TalkBack labels, and messages. Support large text. Add translations later.
- Keep the MVP fully usable offline without an account or telemetry.

### Validation

1. Grant access, find a track by artist or album, and play it in airplane mode. Also check the denied-access flow and restoring access.
2. Edit the queue, enable a preset, lock the phone, and control playback from the notification or headset. Check that the queue and position are restored after relaunch.
3. Use a collection with incomplete metadata. Add and remove tracks, then verify that a different track can play after an unreadable file.

Evaluate MP3, AAC in M4A, FLAC, PCM WAV, Ogg Vorbis, and Opus on the selected devices. Document which profiles have been tested before guaranteeing support. Use a 10,000-track corpus for performance testing.

## After the MVP

Android V1 includes Android Auto, widgets, playlists, local listening statistics, local lyrics, the glass theme, and additional audio features. Optional integrations such as Chromecast depend on roadmap decisions. Crossfade comes after the MVP. Sync, cross-device playback handoff, and remote control between devices are planned for V2.

## References

- [Functional specifications](https://app.notion.com/p/43b07420b48a81db8c0dd731c0eb4471)
- [Audio specifications](https://app.notion.com/p/43b07420b48a81738483d4c7219cc732)
- [Design system](https://app.notion.com/p/43b07420b48a81f385fac2c4343282cf)
- [Roadmap](https://app.notion.com/p/43b07420b48a819296a8c50e69d3ab2f)
- [Task board](https://app.notion.com/p/43307420b48a81fa839eedb9b411e04e)
