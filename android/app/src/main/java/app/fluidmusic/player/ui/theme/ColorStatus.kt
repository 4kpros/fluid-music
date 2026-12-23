package app.fluidmusic.player.ui.theme

import androidx.compose.runtime.Composable
import androidx.compose.runtime.ReadOnlyComposable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color

internal data class StatusColor(
    val accent: Color,
    val onAccent: Color,
    val container: Color,
    val onContainer: Color,
)

internal data class StatusColors(
    val success: StatusColor,
    val warning: StatusColor,
    val info: StatusColor,
)

internal val LightStatusColors = StatusColors(
    success = StatusColor(
        accent = LightSuccess,
        onAccent = LightOnSuccess,
        container = LightSuccessContainer,
        onContainer = LightOnSuccessContainer,
    ),
    warning = StatusColor(
        accent = LightWarning,
        onAccent = LightOnWarning,
        container = LightWarningContainer,
        onContainer = LightOnWarningContainer,
    ),
    info = StatusColor(
        accent = LightInfo,
        onAccent = LightOnInfo,
        container = LightInfoContainer,
        onContainer = LightOnInfoContainer,
    ),
)

internal val DarkStatusColors = StatusColors(
    success = StatusColor(
        accent = DarkSuccess,
        onAccent = DarkOnSuccess,
        container = DarkSuccessContainer,
        onContainer = DarkOnSuccessContainer,
    ),
    warning = StatusColor(
        accent = DarkWarning,
        onAccent = DarkOnWarning,
        container = DarkWarningContainer,
        onContainer = DarkOnWarningContainer,
    ),
    info = StatusColor(
        accent = DarkInfo,
        onAccent = DarkOnInfo,
        container = DarkInfoContainer,
        onContainer = DarkOnInfoContainer,
    ),
)

internal val LocalStatusColors = staticCompositionLocalOf { LightStatusColors }

internal val statusColors: StatusColors
    @Composable
    @ReadOnlyComposable
    get() = LocalStatusColors.current
