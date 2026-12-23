package app.fluidmusic.player.ui.navigation

import androidx.compose.runtime.Composable
import androidx.navigation.NavHostController
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import app.fluidmusic.player.presentation.startup.StartupScreen

@Composable
internal fun MainNavGraph(navController: NavHostController) {
    NavHost(navController = navController, startDestination = MainRoutes.STARTUP) {
        composable(MainRoutes.STARTUP) {
            StartupScreen()
        }
    }
}
