package <app_id>.ui.components

import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.compose.foundation.shape.RoundedCornerShape
import com.yandex.mobile.ads.banner.BannerAdEventListener
import com.yandex.mobile.ads.banner.BannerAdSize
import com.yandex.mobile.ads.banner.BannerAdView
import com.yandex.mobile.ads.common.AdRequest
import com.yandex.mobile.ads.common.AdRequestError
import com.yandex.mobile.ads.common.ImpressionData

// Вызывается только при adsConsent != null и после YandexAds.initialize.
private val BANNER_AD_UNIT_ID = <app_id>.BuildConfig.BANNER_AD_UNIT_ID

@Composable
fun AdBanner(
    modifier: Modifier = Modifier,
    visible: Boolean = true,
) {
    val context = LocalContext.current
    var loaded by remember { mutableStateOf(false) }
    var failed by remember { mutableStateOf(false) }
    val alpha by animateFloatAsState(if (loaded) 1f else 0f, label = "adBannerAlpha")

    // Внешний контейнер скрывает баннер, не удаляя BannerAdView из композиции.
    Box(
        modifier = modifier
            .fillMaxWidth()
            .then(
                if (visible) Modifier
                else Modifier.height(0.dp).alpha(0f)
            )
    ) {
        Surface(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 8.dp, vertical = 8.dp),
            shape = RoundedCornerShape(16.dp),
            color = MaterialTheme.colorScheme.surfaceVariant.copy(alpha = 0.65f)
        ) {
            BoxWithConstraints(
                // Для точного резерва используйте высоту из BannerAdSize,
                // иначе на планшете баннер может вырасти после загрузки.
                modifier = Modifier.fillMaxWidth().heightIn(min = 50.dp),
                contentAlignment = Alignment.Center
            ) {
                val adWidth = maxWidth.value.toInt().coerceAtLeast(1)

                // Сброс ошибки должен быть доступен и при failed = true.
                LaunchedEffect(adWidth) { failed = false }

                if (!failed) {
                    val banner = remember(adWidth) {
                        BannerAdView(context).apply {
                            setAdSize(BannerAdSize.sticky(context, adWidth))
                            setBannerAdEventListener(object : BannerAdEventListener {
                                override fun onAdLoaded() { failed = false; loaded = true }
                                override fun onAdFailedToLoad(error: AdRequestError) {
                                    loaded = false; failed = true
                                }
                                override fun onAdClicked() = Unit
                                override fun onImpression(impressionData: ImpressionData?) = Unit
                            })
                            loadAd(AdRequest.Builder(BANNER_AD_UNIT_ID).build())
                        }
                    }

                    DisposableEffect(banner) { onDispose { banner.destroy() } }

                    if (!loaded) {
                        Text(
                            text = "Реклама",
                            style = MaterialTheme.typography.labelMedium,
                            color = MaterialTheme.colorScheme.onSurfaceVariant
                        )
                    }

                    key(banner) {
                        AndroidView(
                            factory = { banner },
                            modifier = Modifier
                                .fillMaxWidth()
                                .graphicsLayer { this.alpha = alpha }
                        )
                    }
                }
            }
        }
    }
}
