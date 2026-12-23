package app.fluidmusic.player.ui.base

import androidx.compose.foundation.layout.BoxScope
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier

@Composable
internal fun FullScreen(
    modifier: Modifier = Modifier,
    content: @Composable BoxScope.() -> Unit,
) {
    BaseScreen(
        modifier = modifier,
        contentWindowInsets = WindowInsets(0, 0, 0, 0),
        content = content,
    )
}
