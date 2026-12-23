package app.fluidmusic.player.presentation.startup

import android.content.res.Configuration
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.tooling.preview.Preview
import app.fluidmusic.player.R
import app.fluidmusic.player.ui.base.BaseScreen
import app.fluidmusic.player.ui.theme.AppAppearance
import app.fluidmusic.player.ui.theme.AppTheme
import app.fluidmusic.player.ui.theme.dimensions
import app.fluidmusic.player.ui.theme.typographyFor

@Composable
internal fun StartupScreen() {
    BaseScreen {
        Text(
            text = stringResource(R.string.app_name),
            modifier = Modifier.align(Alignment.Center).padding(dimensions.spacing.medium),
            style = MaterialTheme.typography.headlineMedium,
            textAlign = TextAlign.Center,
        )
    }
}

@Preview(name = "Light")
@Preview(name = "Dark", uiMode = Configuration.UI_MODE_NIGHT_YES)
@Composable
private fun StartupScreenPreview() {
    AppTheme {
        StartupScreen()
    }
}

private val PreviewAppearance = AppAppearance(
    typography = typographyFor(fontFamily = FontFamily.Serif, textScale = 1.2f),
)

@Preview(name = "Custom typography")
@Composable
private fun StartupScreenCustomTypographyPreview() {
    AppTheme(appearance = PreviewAppearance) {
        StartupScreen()
    }
}
