package app.fluidmusic.player.ui.theme

import androidx.compose.runtime.Composable
import androidx.compose.runtime.ReadOnlyComposable
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp

internal data class Spacing(
    val extraSmall: Dp = 4.dp,
    val small: Dp = 8.dp,
    val medium: Dp = 16.dp,
    val large: Dp = 24.dp,
    val extraLarge: Dp = 32.dp,
)

internal data class IconSizes(
    val small: Dp = 18.dp,
    val medium: Dp = 24.dp,
    val large: Dp = 32.dp,
)

internal data class Dimensions(
    val spacing: Spacing = Spacing(),
    val iconSizes: IconSizes = IconSizes(),
)

internal val LocalDimensions = staticCompositionLocalOf<Dimensions> { error("AppTheme must provide dimensions.") }

internal val dimensions: Dimensions
    @Composable
    @ReadOnlyComposable
    get() = LocalDimensions.current
