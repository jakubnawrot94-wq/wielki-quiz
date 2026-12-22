package pl.wielkiquiz.gra;

import android.app.Activity;
import android.app.AlertDialog;
import android.app.NotificationManager;
import android.content.Context;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.media.AudioDeviceInfo;
import android.media.AudioManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.speech.tts.TextToSpeech;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Button;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ProgressBar;
import android.widget.ScrollView;
import android.widget.TextView;
import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.PrintWriter;
import java.io.StringWriter;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Wielki Quiz na telefon: pokazuje tę samą grę co wersja na komputer i sama pobiera nowe wersje. */
public class Gra extends Activity {
    static final String HOST = "appassets.androidplatform.net", ADRES = "https://" + HOST + "/gra/index.html";
    static final String GITHUB = "https://raw.githubusercontent.com/jakubnawrot94-wq/wielki-quiz/main/game/";
    static final String WERSJA = "1.3";
    private static final int TLO = 0xff2a1a0c, KREM = 0xfff6e7c8;

    private final Handler ui = new Handler(Looper.getMainLooper());
    private FrameLayout ramka; private WebView web; private LinearLayout ekranStartu; private TextView opis; private Button pomin;
    private Aktualizacja akt; private volatile File katalog; private volatile String numer = "0.0.0"; private File nowa; private String nowaNr = "";
    private boolean uruchomiona, gotowa; private volatile boolean online, sprawdzam; private long sprawdzone;
    static Gra ja; // widok, do którego mówi Usluga (przycisk „Wycisz”, zamknięcie z listy aplikacji)
    private volatile boolean muzyka; private boolean wTle, cisza, graloWTle; private String pokoj = ""; private AudioManager dzwiek;
    private boolean rozmowa; private PermissionRequest prosba; // rozmowa głosowa w grze online
    private TextToSpeech tts; private volatile int glos = -1;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        if (getResources().getConfiguration().smallestScreenWidthDp < 600) setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_PORTRAIT);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        ja = this; dzwiek = (AudioManager) getSystemService(Context.AUDIO_SERVICE);
        Usluga.kanaly(this);
        ramka = new FrameLayout(this); ramka.setBackgroundColor(TLO); setContentView(ramka);
        lapAwarie();
        String opisAwarii = poprzedniaAwaria();
        if (opisAwarii != null) pokazAwarie(opisAwarii); else przygotuj();
    }

    private void przygotuj() {
        akt = new Aktualizacja(getFilesDir(), new Aktualizacja.Zrodlo() {
            @Override public InputStream otworz(String n) throws IOException { return getAssets().open("gra/" + n); }
        }, GITHUB);
        if (!zrobWeb()) return;
        zrobEkranStartu();
        // uwaga: w anonimowym Thread nazwa start() oznacza Thread.start(), dlatego metoda nazywa się inaczej
        new Thread("start") { @Override public void run() { wybierzIUruchom(); } }.start();
    }

    /* ---------- opis awarii: zapisywany, gdy aplikacja padnie, i pokazywany przy następnym włączeniu ---------- */

    private File plikAwarii() { return new File(getFilesDir(), "awaria.txt"); }

    private void lapAwarie() {
        final Thread.UncaughtExceptionHandler systemowy = Thread.getDefaultUncaughtExceptionHandler();
        final File cel = plikAwarii();
        Thread.setDefaultUncaughtExceptionHandler(new Thread.UncaughtExceptionHandler() {
            @Override public void uncaughtException(Thread w, Throwable e) {
                try {
                    StringWriter t = new StringWriter(); PrintWriter p = new PrintWriter(t);
                    p.println("Wielki Quiz " + WERSJA + ", gra " + numer + ", Android " + Build.VERSION.RELEASE + " (" + Build.VERSION.SDK_INT + "), " + Build.MANUFACTURER + " " + Build.MODEL + ", wątek " + w.getName());
                    e.printStackTrace(p); p.flush();
                    FileOutputStream o = new FileOutputStream(cel); o.write(t.toString().getBytes("UTF-8")); o.close();
                } catch (Throwable x) { /* trudno, bez opisu */ }
                if (systemowy != null) systemowy.uncaughtException(w, e);
            }
        });
    }

    private String poprzedniaAwaria() {
        File f = plikAwarii(); if (!f.exists()) return null;
        try { byte[] b = new byte[(int) Math.min(f.length(), 8000)]; FileInputStream i = new FileInputStream(f); int n = i.read(b); i.close(); return n > 0 ? new String(b, 0, n, "UTF-8") : null; }
        catch (IOException e) { return null; } finally { f.delete(); }
    }

    private void pokazAwarie(final String t) {
        float d = getResources().getDisplayMetrics().density; int o = (int) (20 * d);
        final LinearLayout l = new LinearLayout(this); l.setOrientation(LinearLayout.VERTICAL); l.setPadding(o, o, o, o);
        TextView n = new TextView(this); n.setText("Gra zamknęła się ostatnio przez błąd. Wyślij ten opis do Claude, to pomoże go naprawić."); n.setTextColor(KREM); n.setTextSize(18); l.addView(n);
        Button w = new Button(this); w.setText("Wyślij opis błędu");
        w.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { wyslijTekst(t, "Wyślij opis błędu"); } }); l.addView(w);
        Button g = new Button(this); g.setText("Uruchom grę");
        g.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { ramka.removeView(l); przygotuj(); } }); l.addView(g);
        ScrollView s = new ScrollView(this); TextView x = new TextView(this); x.setText(t); x.setTextColor(KREM); x.setTextSize(11); x.setTextIsSelectable(true); s.addView(x);
        l.addView(s, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f));
        ramka.addView(l, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
    }

    private void wyslijTekst(String tekst, String tytul) {
        try { startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, tekst), tytul)); } catch (Exception e) { /* brak aplikacji */ }
    }

    /* ---------- uruchamianie i aktualizacje ---------- */

    private void wybierzIUruchom() {
        katalog = akt.najnowsza(); akt.sprzataj(katalog);
        Aktualizacja.Wersja w = akt.wersja(katalog); if (w != null) numer = w.numer;
        sprawdzone = System.currentTimeMillis();
        // gdy sieć milczy, gra rusza po 7 s; gdy pobieranie trwa, pojawia się przycisk „Graj bez czekania”
        final boolean[] pobieram = {false};
        ui.postDelayed(new Runnable() { @Override public void run() { if (!pobieram[0]) uruchom(null); } }, 7000);
        try {
            final Aktualizacja.Wersja z = akt.nowsza(numer);
            if (z != null) {
                pobieram[0] = true;
                napis("Pobieram nową wersję gry " + z.numer + "…");
                ui.postDelayed(new Runnable() { @Override public void run() { if (!uruchomiona) pomin.setVisibility(View.VISIBLE); } }, 5000);
                final File k = akt.pobierz(z, katalog, new Aktualizacja.Postep() {
                    long ost = 0;
                    @Override public void pobrano(long n) {
                        if (System.currentTimeMillis() - ost < 200) return;
                        ost = System.currentTimeMillis();
                        napis("Pobieram nową wersję gry " + z.numer + "…\n" + String.format(new Locale("pl"), "%.1f MB", n / 1048576.0));
                    }
                });
                ui.post(new Runnable() { @Override public void run() {
                    if (uruchomiona) zglosNowa(k, z.numer);
                    else { katalog = k; numer = z.numer; uruchom(z.numer); }
                } });
                return;
            }
        } catch (Exception e) { /* brak internetu albo błąd pobierania – gramy w wersję, którą mamy */ }
        ui.post(new Runnable() { @Override public void run() { uruchom(null); } });
    }

    private void uruchom(String poAktualizacji) {
        if (uruchomiona || web == null) return;
        uruchomiona = true; napis("Uruchamiam grę…"); pomin.setVisibility(View.GONE);
        web.loadUrl(ADRES + (poAktualizacji == null ? "" : "?upd=" + poAktualizacji));
        ui.postDelayed(new Runnable() { @Override public void run() { pokaz(); } }, 15000);
    }

    private void pokaz() {
        gotowa = true;
        if (ekranStartu == null) return;
        final View e = ekranStartu; ekranStartu = null;
        e.animate().alpha(0f).setDuration(350).withEndAction(new Runnable() { @Override public void run() { ramka.removeView(e); } }).start();
    }

    /** Telefon rzadko zamyka aplikację do końca, więc po dłuższej przerwie sprawdzamy nową wersję także po powrocie. */
    private void sprawdzWTle() {
        if (!gotowa || sprawdzam || nowa != null || System.currentTimeMillis() - sprawdzone < 30 * 60000L) return;
        sprawdzam = true; sprawdzone = System.currentTimeMillis();
        new Thread("aktualizacja") { @Override public void run() {
            try {
                final Aktualizacja.Wersja z = akt.nowsza(numer);
                if (z != null) {
                    final File k = akt.pobierz(z, katalog, null);
                    ui.post(new Runnable() { @Override public void run() { zglosNowa(k, z.numer); } });
                }
            } catch (Exception e) { /* spróbujemy następnym razem */ }
            sprawdzam = false;
        } }.start();
    }

    /** Gra sama przełączy się na nową wersję, gdy gracz będzie w menu (nigdy w trakcie partii). */
    private void zglosNowa(File k, String nr) { nowa = k; nowaNr = nr; js("window.wqNowaWersja&&wqNowaWersja('" + nr + "')"); }

    /* ---------- widok gry ---------- */

    private boolean zrobWeb() {
        try { web = new WebView(this); } catch (Throwable t) {
            web = null;
            new AlertDialog.Builder(this).setTitle("Brakuje składnika systemu").setMessage("Gra potrzebuje „Android System WebView”. Zainstaluj go albo zaktualizuj w Sklepie Play i uruchom grę ponownie.")
                .setPositiveButton("Zamknij", null).show();
            return false;
        }
        web.setBackgroundColor(TLO); web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true); s.setDomStorageEnabled(true); s.setDatabaseEnabled(true); s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100); s.setSupportZoom(false); s.setAllowFileAccess(false); s.setAllowContentAccess(false);
        web.addJavascriptInterface(new Most(), "WQApp");
        web.setWebChromeClient(new WebChromeClient() {
            @Override public void onPermissionRequest(final PermissionRequest r) { ui.post(new Runnable() { @Override public void run() { mikrofon(r); } }); }
            @Override public void onPermissionRequestCanceled(final PermissionRequest r) { ui.post(new Runnable() { @Override public void run() { if (prosba == r) prosba = null; } }); }
        });
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                Uri u = r.getUrl();
                return HOST.equals(u.getHost()) ? plik(u.getLastPathSegment()) : null;
            }
            @SuppressWarnings("deprecation") @Override public boolean shouldOverrideUrlLoading(WebView v, String adres) {
                Uri u = Uri.parse(adres);
                if (HOST.equals(u.getHost())) return false;
                try { startActivity(new Intent(Intent.ACTION_VIEW, u).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (Exception e) { /* brak przeglądarki */ }
                return true;
            }
            @Override public void onPageFinished(WebView v, String adres) { if (uruchomiona) { pokaz(); if (nowa != null) zglosNowa(nowa, nowaNr); } }
            // system potrafi zamknąć sam widok gry, gdy brakuje pamięci: odtwarzamy go, a gra proponuje powrót do partii
            public boolean onRenderProcessGone(WebView v, RenderProcessGoneDetail d) {
                ramka.removeView(v); v.destroy(); if (v == web) web = null;
                if (!isFinishing()) recreate();
                return true;
            }
        });
        ramka.addView(web, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        Matcher m = Pattern.compile("Chrome/(\\d+)").matcher(String.valueOf(s.getUserAgentString()));
        if (m.find() && Integer.parseInt(m.group(1)) < 105)
            new AlertDialog.Builder(this).setTitle("Zaktualizuj składnik systemu").setMessage("Ten telefon ma starą wersję „Android System WebView”. Zaktualizuj ją (oraz Chrome) w Sklepie Play, bo inaczej gra może źle wyglądać.")
                .setPositiveButton("OK", null).show();
        return true;
    }

    private WebResourceResponse plik(String n) {
        if (n == null || !n.matches("[A-Za-z0-9_][A-Za-z0-9_.-]*")) n = "index.html";
        String typ = n.endsWith(".html") ? "text/html" : n.endsWith(".js") ? "application/javascript" : n.endsWith(".png") ? "image/png" : n.endsWith(".json") ? "application/json" : "application/octet-stream";
        Map<String, String> h = new HashMap<String, String>(); h.put("Cache-Control", "no-store");
        try {
            File k = katalog;
            InputStream we = k == null ? getAssets().open("gra/" + n) : new FileInputStream(new File(k, n));
            return new WebResourceResponse(typ, typ.startsWith("image") ? null : "UTF-8", 200, "OK", h, we);
        } catch (IOException e) { return new WebResourceResponse("text/plain", "UTF-8", 404, "Not Found", h, new ByteArrayInputStream(new byte[0])); }
    }

    private void zrobEkranStartu() {
        float d = getResources().getDisplayMetrics().density; int o = (int) (24 * d);
        ekranStartu = new LinearLayout(this); ekranStartu.setOrientation(LinearLayout.VERTICAL); ekranStartu.setGravity(Gravity.CENTER);
        ekranStartu.setBackgroundColor(TLO); ekranStartu.setPadding(o, o, o, o); ekranStartu.setClickable(true);
        ProgressBar p = new ProgressBar(this); ekranStartu.addView(p, new LinearLayout.LayoutParams((int) (48 * d), (int) (48 * d)));
        opis = new TextView(this); opis.setText("Sprawdzam aktualizacje…"); opis.setTextColor(KREM); opis.setTextSize(17); opis.setGravity(Gravity.CENTER); opis.setPadding(0, o, 0, o);
        ekranStartu.addView(opis);
        pomin = new Button(this); pomin.setText("Graj bez czekania"); pomin.setVisibility(View.GONE);
        pomin.setOnClickListener(new View.OnClickListener() { @Override public void onClick(View v) { uruchom(null); } });
        ekranStartu.addView(pomin, new LinearLayout.LayoutParams(ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT));
        ramka.addView(ekranStartu, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
    }

    private void napis(final String t) { ui.post(new Runnable() { @Override public void run() { if (opis != null) opis.setText(t); } }); }
    private void js(String kod) { if (web != null) web.evaluateJavascript(kod, null); }

    /* ---------- życie aplikacji ---------- */

    @Override protected void onStart() { super.onStart(); if (web != null) web.onResume(); }
    /* Muzyka w tle: po wygaszeniu ekranu albo przejściu do innej aplikacji usługa pilnuje, żeby system nie uśpił gry, aż do jej zamknięcia.
       Usługę włączamy już w onPause, bo później system może na to nie pozwolić. */
    @Override protected void onPause() {
        super.onPause();
        if (isFinishing()) return; // gracz zamyka grę
        wTle = true;
        if (muzyka && !cisza) { graloWTle = true; dzwiek.requestAudioFocus(fokus, AudioManager.STREAM_MUSIC, AudioManager.AUDIOFOCUS_GAIN); }
        ustawUsluge();
    }
    @Override protected void onResume() {
        super.onResume(); wTle = false;
        dzwiek.abandonAudioFocus(fokus);
        if (cisza) { cisza = false; js("window.wqCisza&&wqCisza(0)"); }
        ustawUsluge();
        if (graloWTle) { graloWTle = false; spytajOPowiadomienia(); }
        ((NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE)).cancel(Usluga.ID_TURA);
        sprawdzWTle();
    }
    /* w grze online strona działa dalej w tle (pilnuje jej Usluga); w zwykłej grze wstrzymujemy ją, żeby nie zużywać baterii */
    @Override protected void onStop() { super.onStop(); if (web != null && !online && !(muzyka && !cisza)) web.onPause(); }
    private boolean uslugaDziala;
    private void ustawUsluge() {
        boolean gra = muzyka && !cisza && wTle;
        Intent i = new Intent(this, Usluga.class).putExtra("kod", online ? pokoj : "").putExtra("online", online ? "1" : "").putExtra("muzyka", gra ? "1" : "").putExtra("rozmowa", rozmowa ? "1" : "");
        if (!online && !gra) { if (uslugaDziala) stopService(i); uslugaDziala = false; return; }
        // zwykłe startService (gra jest wtedy na ekranie albo właśnie z niego schodzi); startForegroundService groziłoby awarią przy szybkim wyjściu z pokoju
        try { startService(i); uslugaDziala = true; } catch (Exception e) { /* bez usługi gra działa, tylko w tle system może ją uśpić */ }
    }

    /** Rozmowa telefoniczna albo film w innej aplikacji: milkniemy; po rozmowie muzyka wraca sama. */
    private final AudioManager.OnAudioFocusChangeListener fokus = new AudioManager.OnAudioFocusChangeListener() {
        @Override public void onAudioFocusChange(int z) {
            if (!wTle) return;
            if (z == AudioManager.AUDIOFOCUS_GAIN) { if (cisza) { cisza = false; js("window.wqCisza&&wqCisza(0)"); ustawUsluge(); } }
            else if (z == AudioManager.AUDIOFOCUS_LOSS) wycisz();
            else if (z == AudioManager.AUDIOFOCUS_LOSS_TRANSIENT && !cisza) { cisza = true; js("window.wqCisza&&wqCisza(1)"); }
        }
    };

    /** Cisza do czasu powrotu do gry (przycisk „Wycisz” w powiadomieniu albo inny odtwarzacz). */
    void wycisz() {
        cisza = true; dzwiek.abandonAudioFocus(fokus); js("window.wqCisza&&wqCisza(1)"); ustawUsluge();
        if (wTle && !online && web != null) ui.postDelayed(new Runnable() { @Override public void run() { if (wTle && cisza && !online && web != null) web.onPause(); } }, 2500);
    }

    /* ---------- mikrofon: tylko dla strony gry i tylko wtedy, gdy gracz dzwoni albo odbiera ---------- */

    private static final String MIKROFON = "android.permission.RECORD_AUDIO", SLUCHAWKI = "android.permission.BLUETOOTH_CONNECT";

    private void mikrofon(PermissionRequest r) {
        boolean dzwiek = false; for (String z : r.getResources()) if (PermissionRequest.RESOURCE_AUDIO_CAPTURE.equals(z)) dzwiek = true;
        if (!dzwiek || r.getOrigin() == null || !HOST.equals(r.getOrigin().getHost())) { r.deny(); return; }
        ArrayList<String> brak = new ArrayList<String>();
        if (checkSelfPermission(MIKROFON) != 0) brak.add(MIKROFON);
        // bez tej zgody Android 12+ nie przełączy rozmowy na słuchawki Bluetooth; pytamy raz i tylko wtedy, gdy są podłączone
        if (Build.VERSION.SDK_INT >= 31 && checkSelfPermission(SLUCHAWKI) != 0 && sluchawkiBT() && !getPreferences(0).getBoolean("pytanoBT", false)) { getPreferences(0).edit().putBoolean("pytanoBT", true).apply(); brak.add(SLUCHAWKI); }
        if (brak.isEmpty()) { zgoda(r); return; }
        if (prosba != null) prosba.deny();
        prosba = r; requestPermissions(brak.toArray(new String[0]), 2);
    }

    private void zgoda(PermissionRequest r) {
        if (checkSelfPermission(MIKROFON) == 0) r.grant(new String[]{PermissionRequest.RESOURCE_AUDIO_CAPTURE}); else r.deny();
    }

    private boolean sluchawkiBT() {
        try { for (AudioDeviceInfo u : dzwiek.getDevices(AudioManager.GET_DEVICES_OUTPUTS)) { int t = u.getType(); if (t == 7 || t == 8 || t == 26) return true; } } catch (Exception e) { /* trudno, bez pytania */ }
        return false;
    }

    @Override public void onRequestPermissionsResult(int kod, String[] zgody, int[] wyniki) {
        if (kod != 2 || prosba == null) return;
        PermissionRequest r = prosba; prosba = null; zgoda(r);
    }

    private void spytajOPowiadomienia() {
        if (Build.VERSION.SDK_INT < 33 || checkSelfPermission("android.permission.POST_NOTIFICATIONS") == 0 || getPreferences(0).getBoolean("pytano", false)) return;
        getPreferences(0).edit().putBoolean("pytano", true).apply();
        requestPermissions(new String[]{"android.permission.POST_NOTIFICATIONS"}, 1);
    }

    @Override protected void onDestroy() {
        if (ja == this) ja = null;
        dzwiek.abandonAudioFocus(fokus);
        stopService(new Intent(this, Usluga.class)); uslugaDziala = false;
        if (tts != null) tts.shutdown();
        if (web != null) { ramka.removeView(web); web.destroy(); web = null; }
        super.onDestroy();
    }
    @SuppressWarnings("deprecation") @Override public void onBackPressed() {
        if (!gotowa || web == null) { finish(); return; }
        web.evaluateJavascript("(window.wqWstecz&&wqWstecz())||0", new ValueCallback<String>() {
            @Override public void onReceiveValue(String v) { if (!"1".equals(v)) { if (online) moveTaskToBack(true); else finish(); } }
        });
    }

    /* ---------- most: funkcje telefonu dostępne w grze jako window.WQApp ---------- */

    private final class Most {
        @JavascriptInterface public String wersja() { return WERSJA; }

        @JavascriptInterface public void ekran(final boolean swiec) {
            ui.post(new Runnable() { @Override public void run() {
                if (swiec) getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON); else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
            } });
        }

        @JavascriptInterface public void online(final boolean tak, final String kod) {
            online = tak;
            ui.post(new Runnable() { @Override public void run() {
                pokoj = kod == null ? "" : kod;
                if (tak) spytajOPowiadomienia(); else if (rozmowa) { rozmowa = false; setVolumeControlStream(AudioManager.STREAM_MUSIC); }
                ustawUsluge();
            } });
        }

        /** Rozmowa głosowa: przyciski głośności sterują rozmową, a po wygaszeniu ekranu mikrofon działa dalej. */
        @JavascriptInterface public void rozmowa(final boolean tak) {
            ui.post(new Runnable() { @Override public void run() {
                if (rozmowa == tak) return;
                rozmowa = tak; setVolumeControlStream(tak ? AudioManager.STREAM_VOICE_CALL : AudioManager.STREAM_MUSIC); ustawUsluge();
            } });
        }

        /** Gra mówi, czy ma co grać w tle (muzyka włączona i niewyłączona w ustawieniach). */
        @JavascriptInterface public void muzyka(final boolean tak) {
            muzyka = tak;
            ui.post(new Runnable() { @Override public void run() { if (wTle) ustawUsluge(); } });
        }

        @JavascriptInterface public void powiadom(String tytul, String tekst) {
            try { ((NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE)).notify(Usluga.ID_TURA, Usluga.powiadomienie(Gra.this, "tura", tytul, tekst, false, false)); } catch (Exception e) { /* brak zgody */ }
        }

        @JavascriptInterface public void udostepnij(final String tekst) {
            ui.post(new Runnable() { @Override public void run() {
                wyslijTekst(tekst, "Wyślij kod pokoju");
            } });
        }

        @JavascriptInterface public void uruchomNowa() {
            ui.post(new Runnable() { @Override public void run() {
                File k = nowa; if (k == null || web == null) return;
                Aktualizacja.Wersja w = akt.wersja(k); if (w == null) return;
                nowa = null; katalog = k; numer = w.numer; web.loadUrl(ADRES + "?upd=" + w.numer);
            } });
        }

        /** 1 – jest polski głos, 0 – nie ma, -1 – jeszcze nie wiadomo */
        @JavascriptInterface public int glos() { przygotujGlos(null, 1f); return glos; }
        @JavascriptInterface public void czytaj(String tekst, float glosnosc) { przygotujGlos(tekst, glosnosc); }
        @JavascriptInterface public void cicho() { ui.post(new Runnable() { @Override public void run() { if (tts != null && glos >= 0) tts.stop(); } }); }
    }

    private void przygotujGlos(final String tekst, final float glosnosc) {
        ui.post(new Runnable() { @Override public void run() {
            if (tts != null) { if (tekst != null && glos >= 0) powiedz(tekst, glosnosc); return; }
            tts = new TextToSpeech(getApplicationContext(), new TextToSpeech.OnInitListener() {
                @Override public void onInit(final int stan) {
                    ui.post(new Runnable() { @Override public void run() {
                        if (tts == null || stan != TextToSpeech.SUCCESS) { glos = 0; return; }
                        glos = tts.setLanguage(new Locale("pl", "PL")) >= TextToSpeech.LANG_AVAILABLE ? 1 : 0;
                        if (tekst != null) powiedz(tekst, glosnosc);
                    } });
                }
            });
        } });
    }

    private void powiedz(String tekst, float glosnosc) {
        Bundle p = new Bundle(); p.putFloat(TextToSpeech.Engine.KEY_PARAM_VOLUME, Math.max(0.1f, Math.min(1f, glosnosc)));
        tts.speak(tekst, TextToSpeech.QUEUE_FLUSH, p, "wq");
    }
}
