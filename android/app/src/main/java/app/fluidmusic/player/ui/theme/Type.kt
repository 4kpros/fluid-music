package app.fluidmusic.player.ui.theme

import androidx.compose.material3.Typography
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.unit.isSpecified

internal val DefaultTypography = Typography()

internal fun typographyFor(
    fontFamily: FontFamily,
    textScale: Float = 1f,
    base: Typography = DefaultTypography,
): Typography {
    require(textScale.isFinite() && textScale > 0f) { "Text scale must be finite and positive." }

    fun TextStyle.customize() = copy(
        fontFamily = fontFamily,
        fontSize = if (fontSize.isSpecified && fontSize.isSp) fontSize * textScale else fontSize,
        lineHeight = if (lineHeight.isSpecified && lineHeight.isSp) lineHeight * textScale else lineHeight,
    )

    return base.copy(
        displayLarge = base.displayLarge.customize(),
        displayMedium = base.displayMedium.customize(),
        displaySmall = base.displaySmall.customize(),
        headlineLarge = base.headlineLarge.customize(),
        headlineMedium = base.headlineMedium.customize(),
        headlineSmall = base.headlineSmall.customize(),
        titleLarge = base.titleLarge.customize(),
        titleMedium = base.titleMedium.customize(),
        titleSmall = base.titleSmall.customize(),
        bodyLarge = base.bodyLarge.customize(),
        bodyMedium = base.bodyMedium.customize(),
        bodySmall = base.bodySmall.customize(),
        labelLarge = base.labelLarge.customize(),
        labelMedium = base.labelMedium.customize(),
        labelSmall = base.labelSmall.customize(),
    )
}
