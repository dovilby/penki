package lt.uzduotys.app;

import android.app.Activity;
import android.app.DownloadManager;
import android.content.ActivityNotFoundException;
import android.content.Context;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.CancellationSignal;
import android.os.Environment;
import android.os.ParcelFileDescriptor;
import android.print.PageRange;
import android.print.PrintAttributes;
import android.print.PrintDocumentAdapter;
import android.print.PrintManager;
import android.speech.tts.TextToSpeech;
import android.webkit.JavascriptInterface;
import android.webkit.URLUtil;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import java.util.Locale;

/**
 * Programėlė – tik „langas“ į svetainę. Užduotys atsinaujina pačios svetainėje,
 * todėl programėlę reikia perinstaliuoti tik tada, kai keičiasi šis kodas.
 */
public class MainActivity extends Activity {

    private static final String HOST = "dovilby.github.io";

    /* Svetainės window.print() ir navigator.share() nukreipiami į Android spausdinimą ir dalijimąsi. */
    private static final String INJECT =
            "(function(){if(window.__uzdApp)return;window.__uzdApp=1;"
            + "window.print=function(){AndroidApp.print(document.title||'');};"
            + "try{Object.defineProperty(navigator,'share',{configurable:true,value:function(d){d=d||{};"
            + "AndroidApp.share(d.title||'',(d.text||'')+(d.url?'\\n'+d.url:''));return Promise.resolve();}});}catch(e){}"
            + "})();";

    private WebView web;

    /* Tarimas (anglų kalba): WebView neturi naršyklės balso, todėl naudojamas telefono balso variklis. */
    private TextToSpeech tts;
    private volatile boolean ttsFailed = false;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setStatusBarColor(Color.parseColor(BuildConfig.BAR_COLOR));

        web = new WebView(this);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        s.setTextZoom(100);
        s.setUserAgentString(s.getUserAgentString() + " UzduotysApp/" + BuildConfig.VERSION_NAME);

        tts = new TextToSpeech(this, status -> {
            if (status != TextToSpeech.SUCCESS) { ttsFailed = true; return; }
            int r = tts.setLanguage(Locale.UK);
            if (r < 0) r = tts.setLanguage(Locale.US);
            if (r < 0) ttsFailed = true;
        });

        web.addJavascriptInterface(new Bridge(), "AndroidApp");
        web.setWebViewClient(new Client());
        web.setWebChromeClient(new WebChromeClient());
        web.setDownloadListener((url, userAgent, disposition, mime, length) -> download(url, disposition, mime));

        if (state != null && web.restoreState(state) != null) {
            return;
        }
        web.loadUrl(BuildConfig.START_URL);
    }

    @Override
    protected void onSaveInstanceState(Bundle out) {
        super.onSaveInstanceState(out);
        web.saveState(out);
    }

    @Override
    protected void onPause() {
        web.onPause();
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        web.onResume();
    }

    @Override
    @SuppressWarnings("deprecation")
    public void onBackPressed() {
        if (web.canGoBack()) {
            web.goBack();
        } else {
            super.onBackPressed();
        }
    }

    private class Client extends WebViewClient {
        @Override
        public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
            return handle(request.getUrl());
        }

        @Override
        public void onPageFinished(WebView view, String url) {
            view.evaluateJavascript(INJECT, null);
        }

        @Override
        public void onReceivedError(WebView view, WebResourceRequest request, WebResourceError error) {
            if (request.isForMainFrame()) {
                showOffline();
            }
        }
    }

    /** true – nuorodą atidaro kita programėlė; false – lieka šiame lange. */
    private boolean handle(Uri u) {
        String scheme = u.getScheme() == null ? "" : u.getScheme().toLowerCase();
        if ((scheme.equals("https") || scheme.equals("http")) && HOST.equalsIgnoreCase(u.getHost())) {
            String path = u.getPath() == null ? "" : u.getPath().toLowerCase();
            if (path.endsWith(".pdf") || path.endsWith(".docx")) {
                download(u.toString(), null, null);
                return true;
            }
            return false;
        }
        try {
            Intent i = scheme.equals("mailto")
                    ? new Intent(Intent.ACTION_SENDTO, u)
                    : new Intent(Intent.ACTION_VIEW, u);
            startActivity(i);
        } catch (ActivityNotFoundException e) {
            toast(scheme.equals("mailto")
                    ? "Nerasta el. pašto programėlė."
                    : "Nepavyko atidaryti nuorodos.");
        }
        return true;
    }

    private void download(String url, String disposition, String mime) {
        String lower = url.toLowerCase();
        if (mime == null || mime.isEmpty() || mime.equals("application/octet-stream")) {
            if (lower.contains(".pdf")) {
                mime = "application/pdf";
            } else if (lower.contains(".docx")) {
                mime = "application/vnd.openxmlformats-officedocument.wordprocessingml.document";
            }
        }
        String name = URLUtil.guessFileName(url, disposition, mime);
        try {
            DownloadManager.Request r = new DownloadManager.Request(Uri.parse(url));
            if (mime != null) {
                r.setMimeType(mime);
            }
            r.setTitle(name);
            r.setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED);
            if (Build.VERSION.SDK_INT >= 29) {
                r.setDestinationInExternalPublicDir(Environment.DIRECTORY_DOWNLOADS, name);
            } else {
                r.setDestinationInExternalFilesDir(this, Environment.DIRECTORY_DOWNLOADS, name);
            }
            DownloadManager dm = (DownloadManager) getSystemService(Context.DOWNLOAD_SERVICE);
            dm.enqueue(r);
            toast("Atsisiunčiama: " + name + ". Atidaryti galėsi iš pranešimų juostos.");
        } catch (Exception e) {
            toast("Nepavyko atsisiųsti failo.");
        }
    }

    private void showOffline() {
        String html = "<!DOCTYPE html><html lang=\"lt\"><head><meta charset=\"utf-8\">"
                + "<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
                + "<style>body{font-family:sans-serif;padding:40px 24px;text-align:center;color:#1c2333}"
                + "a{display:inline-block;margin-top:20px;padding:14px 26px;border-radius:14px;color:#fff;"
                + "text-decoration:none;font-weight:bold;background:" + BuildConfig.BAR_COLOR + "}</style></head><body>"
                + "<h2>Nėra interneto ryšio</h2>"
                + "<p>Pirmą kartą programėlei reikia interneto. Kai užduotys bus atsisiųstos, jos veiks ir be interneto.</p>"
                + "<a href=\"" + BuildConfig.START_URL + "\">Bandyti dar kartą</a></body></html>";
        web.loadDataWithBaseURL(null, html, "text/html", "UTF-8", null);
    }

    private void doPrint(String title) {
        String job = (title == null || title.trim().isEmpty()) ? "Užduotys" : title.trim();
        final PrintDocumentAdapter inner = web.createPrintDocumentAdapter(job);
        PrintDocumentAdapter wrapper = new PrintDocumentAdapter() {
            @Override
            public void onStart() {
                inner.onStart();
            }

            @Override
            public void onLayout(PrintAttributes oldAttributes, PrintAttributes newAttributes,
                                 CancellationSignal cancel, LayoutResultCallback callback, Bundle extras) {
                inner.onLayout(oldAttributes, newAttributes, cancel, callback, extras);
            }

            @Override
            public void onWrite(PageRange[] pages, ParcelFileDescriptor destination,
                                CancellationSignal cancel, WriteResultCallback callback) {
                inner.onWrite(pages, destination, cancel, callback);
            }

            @Override
            public void onFinish() {
                inner.onFinish();
                web.evaluateJavascript("document.body.classList.remove('printing')", null);
            }
        };
        PrintManager pm = (PrintManager) getSystemService(Context.PRINT_SERVICE);
        pm.print(job, wrapper, new PrintAttributes.Builder()
                .setMediaSize(PrintAttributes.MediaSize.ISO_A4)
                .build());
    }

    private void toast(String text) {
        Toast.makeText(this, text, Toast.LENGTH_LONG).show();
    }

    @Override
    protected void onDestroy() {
        if (tts != null) { tts.stop(); tts.shutdown(); }
        super.onDestroy();
    }

    private class Bridge {
        @JavascriptInterface
        public boolean canSpeak() {
            return tts != null && !ttsFailed;
        }

        @JavascriptInterface
        public void speak(String text, String lang, float rate) {
            if (tts == null || ttsFailed || text == null) return;
            try {
                Locale loc = "en-US".equals(lang) ? Locale.US : Locale.UK;
                if (tts.setLanguage(loc) < 0) tts.setLanguage(Locale.US);
                tts.setSpeechRate(rate > 0 ? rate : 0.85f);
                tts.speak(text, TextToSpeech.QUEUE_FLUSH, null, "uzd");
            } catch (Exception ignored) { }
        }

        @JavascriptInterface
        public void stopSpeaking() {
            if (tts != null) tts.stop();
        }

        @JavascriptInterface
        public void print(String title) {
            runOnUiThread(() -> doPrint(title));
        }

        @JavascriptInterface
        public void share(String title, String text) {
            runOnUiThread(() -> {
                Intent send = new Intent(Intent.ACTION_SEND);
                send.setType("text/plain");
                send.putExtra(Intent.EXTRA_SUBJECT, title);
                send.putExtra(Intent.EXTRA_TEXT, text);
                try {
                    startActivity(Intent.createChooser(send, "Siųsti"));
                } catch (Exception e) {
                    toast("Nepavyko pasidalinti.");
                }
            });
        }
    }
}
