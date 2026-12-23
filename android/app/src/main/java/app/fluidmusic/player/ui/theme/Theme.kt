package app.fluidmusic.player.ui.theme

import android.os.Build
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.material3.ColorScheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.Typography
import androidx.compose.material3.dynamicDarkColorScheme
import androidx.compose.material3.dynamicLightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.ui.platform.LocalContext

internal data class AppAppearance(
    val lightColors: ColorScheme = LightColors,
    val darkColors: ColorScheme = DarkColors,
    val lightStatusColors: StatusColors = LightStatusColors,
    val darkStatusColors: StatusColors = DarkStatusColors,
    val typography: Typography = DefaultTypography,
    val shapes: Shapes = RoundedShapes,
    val dimensions: Dimensions = Dimensions(),
)

private val DefaultAppearance = AppAppearance()

@Composable
internal fun AppTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    dynamicColor: Boolean = false,
    appearance: AppAppearance = DefaultAppearance,
    content: @Composable () -> Unit,
) {
    val colorScheme = if (dynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
        val context = LocalContext.current
        if (darkTheme) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
    } else if (darkTheme) {
        appearance.darkColors
    } else {
        appearance.lightColors
    }

    val statusColors = if (darkTheme) appearance.darkStatusColors else appearance.lightStatusColors

    CompositionLocalProvider(
        LocalDimensions provides appearance.dimensions,
        LocalStatusColors provides statusColors,
    ) {
        MaterialTheme(
            colorScheme = colorScheme,
            typography = appearance.typography,
            shapes = appearance.shapes,
            content = content,
        )
    }
}
