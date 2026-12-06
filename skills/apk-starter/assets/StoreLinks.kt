package <app_id>.ui

import android.content.Context
import android.content.Intent
import android.net.Uri

const val RUSTORE_APP_URL = "https://www.rustore.ru/catalog/app/<app_id>"

/** Открывает карточку приложения в RuStore. false — если не нашлось приложения. */
fun openRuStoreListing(context: Context): Boolean =
    runCatching {
        context.startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(RUSTORE_APP_URL)))
    }.isSuccess
