package pl.wielkiquiz.gra;

import android.content.Context;
import android.os.Looper;
import android.webkit.WebView;
import java.io.File;
import java.lang.reflect.Method;
import java.util.List;

/** Uruchamia prawdziwy kod aplikacji na atrapie Androida (katalog android/) i sprawdza najważniejsze sytuacje. */
public class Proba {
    static Throwable awaria; static int zle;
    static void jest(String co, boolean ok) { System.out.println((ok ? "  ok   " : "  ŹLE  ") + co); if (!ok) zle++; }
    static void krec(long ms) throws Throwable { Looper.krec(ms); if (awaria != null) { Throwable t = awaria; awaria = null; throw t; } }
    static boolean log(String s) { synchronized (Context.LOG) { for (String x : Context.LOG) if (x.contains(s)) return true; } return false; }
    static Object most(WebView w, String n, Object... a) throws Exception {
        for (Method m : w.most.getClass().getMethods()) if (m.getName().equals(n) && m.getParameterTypes().length == a.length && m.isAnnotationPresent(android.webkit.JavascriptInterface.class)) {
            m.setAccessible(true); final Method f = m; final Object o = w.most; final Object[] b = a; final Object[] r = {null}; final Exception[] e = {null};
            Thread t = new Thread("JavaBridge") { @Override public void run() { try { r[0] = f.invoke(o, b); } catch (Exception x) { e[0] = x; } } }; t.start(); t.join(); if (e[0] != null) throw e[0]; return r[0];
        }
        throw new NoSuchMethodException(n);
    }
    static Gra wlacz() throws Throwable { Context.LOG.clear(); Gra g = new Gra(); g.onCreate(null); g.onStart(); g.onResume(); return g; }

    public static void main(String[] a) { try { proba(a); } catch (Throwable t) { System.out.println("  AWARIA APLIKACJI:"); t.printStackTrace(System.out); System.exit(1); } }

    static void proba(String[] a) throws Throwable {
        Context.ZASOBY = new File(a[0]); Context.DANE = new File(a[1]); String siec = a.length > 2 ? a[2] : "jest";
        Looper.GL = Thread.currentThread();
        Thread.setDefaultUncaughtExceptionHandler(new Thread.UncaughtExceptionHandler() { @Override public void uncaughtException(Thread t, Throwable e) { awaria = e; } });
        System.out.println("== start aplikacji, sieć: " + siec);
        Gra g = wlacz(); long t0 = System.currentTimeMillis();
        while (System.currentTimeMillis() - t0 < 60000 && !(WebView.OST.strona != null && WebView.OST.adres != null)) krec(100);
        WebView w = WebView.OST; krec(600);
        System.out.println("  gra ruszyła po " + (System.currentTimeMillis() - t0 - 600) + " ms: " + w.adres);
        jest("strona gry wczytana w całości", w.strona != null && new String(w.strona, "UTF-8").contains("wq-version") && w.strona.length > 2000000);
        jest("ekran startowy zniknął", ((android.view.ViewGroup) g.widok).dz.size() == 1);
        for (String p : new String[]{"grafika.js", "peerjs.min.js", "icon.png"}) jest("plik " + p, w.pobierz("https://appassets.androidplatform.net/gra/" + p).kod == 200);
        jest("brakujący plik to 404, nie awaria", w.pobierz("https://appassets.androidplatform.net/favicon.ico").kod == 404);
        jest("obce adresy idą do sieci", w.pobierz("https://fonts.googleapis.com/css2") == null);
        jest("link otwiera się w przeglądarce", w.kl0.shouldOverrideUrlLoading(w, "https://github.com/x") && log("startActivity view https://github.com/x"));
        jest("lektor: głos", (Integer) most(w, "glos") <= 1); most(w, "czytaj", "Dzień dobry", 0.8f); krec(200); most(w, "czytaj", "Pytanie", 0.8f); krec(100); jest("lektor mówi", log("mowi: Pytanie")); most(w, "cicho"); krec(50);
        most(w, "ekran", true); krec(50); jest("ekran nie gaśnie", log("ekran swieci"));
        most(w, "udostepnij", "kod ABCD"); krec(50); jest("wysyłanie kodu", log("chooser:Wyślij kod pokoju"));
        most(w, "online", true, "ABCD"); krec(50); jest("usługa gry online", log("usluga na pierwszym planie: online | Gra online trwa | Pokój ABCD")); jest("pyta o zgodę na powiadomienia", log("pytam o android.permission.POST_NOTIFICATIONS"));
        g.onStop(); jest("online: gra działa w tle", !log("web.onPause")); most(w, "powiadom", "Twoja kolej!", "Rzuć kostką"); krec(30); jest("powiadomienie o turze", log("powiadomienie: tura | Twoja kolej!")); g.onStart(); g.onResume();
        w.wstecz = "1"; g.onBackPressed(); krec(50); jest("Wstecz obsługuje gra", !g.koniec && !g.wtle); w.wstecz = "0"; g.onBackPressed(); krec(50); jest("Wstecz w grze online nie zamyka", g.wtle && !g.koniec);
        most(w, "online", false, ""); most(w, "online", true, "EFGH"); most(w, "online", false, ""); krec(50); jest("szybkie wyjście z pokoju bez awarii", Context.usluga == null);
        g.onStop(); jest("poza siecią gra w tle się wstrzymuje", log("web.onPause")); g.onStart(); g.onResume();
        // rozmowa głosowa
        final String S = "https://appassets.androidplatform.net/", M = "android.webkit.resource.AUDIO_CAPTURE", RA = "android.permission.RECORD_AUDIO", BT = "android.permission.BLUETOOTH_CONNECT";
        android.webkit.PermissionRequest r = new android.webkit.PermissionRequest("https://obca.pl/", M); w.cc.onPermissionRequest(r); krec(30); jest("obca strona nie dostaje mikrofonu", r.stan.equals("odmowa"));
        r = new android.webkit.PermissionRequest(S, "android.webkit.resource.VIDEO_CAPTURE"); w.cc.onPermissionRequest(r); krec(30); jest("kamery nikt nie dostaje", r.stan.equals("odmowa"));
        Context.LOG.clear(); r = new android.webkit.PermissionRequest(S, M); w.cc.onPermissionRequest(r); krec(30); jest("pierwsza rozmowa: pytanie o mikrofon", r.stan.equals("") && log("pytam o " + RA)); g.onRequestPermissionsResult(2, new String[]{RA}, new int[]{-1}); jest("odmowa gracza", r.stan.equals("odmowa"));
        android.media.AudioManager.wyjscia = new android.media.AudioDeviceInfo[]{new android.media.AudioDeviceInfo(8)}; Context.LOG.clear(); r = new android.webkit.PermissionRequest(S, M); w.cc.onPermissionRequest(r); krec(30); jest("ze słuchawkami Bluetooth pyta też o nie", log("pytam o " + RA + "," + BT)); Context.ZGODY.add(RA); g.onRequestPermissionsResult(2, new String[]{RA, BT}, new int[]{0, -1}); jest("zgoda na mikrofon", r.stan.equals("zgoda " + M));
        Context.LOG.clear(); r = new android.webkit.PermissionRequest(S, M); w.cc.onPermissionRequest(r); krec(30); jest("następnym razem bez pytania", r.stan.equals("zgoda " + M) && !log("pytam o"));
        most(w, "online", true, "ABCD"); krec(30); Context.LOG.clear(); most(w, "rozmowa", true); krec(30); jest("rozmowa: usługa z mikrofonem, głośność rozmowy, procesor czuwa", log("Rozmowa w grze trwa | Pokój ABCD") && log("typ 130") && log("glosnosc 0") && android.os.PowerManager.trzyma == 1);
        g.onPause(); g.onStop(); krec(30); jest("rozmowa trwa przy zgaszonym ekranie", !log("web.onPause") && Context.usluga != null && android.os.PowerManager.trzyma == 1); g.onStart(); g.onResume(); krec(30);
        Context.LOG.clear(); most(w, "rozmowa", false); krec(30); jest("koniec rozmowy: zwykła gra online", log("Gra online trwa") && log("typ 2") && log("glosnosc 3") && android.os.PowerManager.trzyma == 0); most(w, "rozmowa", true); most(w, "online", false, ""); krec(30); jest("wyjście z pokoju kończy wszystko", Context.usluga == null && android.os.PowerManager.trzyma == 0);
        // muzyka w tle
        Context.LOG.clear(); most(w, "muzyka", true); krec(30); jest("muzyka na ekranie nie wymaga usługi", Context.usluga == null);
        g.onPause(); g.onStop(); krec(30); jest("wygaszony ekran: usługa z przyciskiem „Wycisz”", log("online | Muzyka z gry | Dotknij, aby wrócić do gry [Wycisz]") && Context.usluga != null); jest("gra nie jest wstrzymana, procesor czuwa", !log("web.onPause") && android.os.PowerManager.trzyma == 1);
        android.media.AudioManager.kto.onAudioFocusChange(-2); krec(30); jest("rozmowa: cisza", w.js.get(w.js.size() - 1).contains("wqCisza(1)") && Context.usluga != null); android.media.AudioManager.kto.onAudioFocusChange(1); krec(30); jest("po rozmowie muzyka wraca", w.js.get(w.js.size() - 1).contains("wqCisza(0)"));
        g.onStart(); g.onResume(); krec(30); jest("powrót do gry: usługa znika, procesor wolny", Context.usluga == null && android.os.PowerManager.trzyma == 0);
        g.onPause(); g.onStop(); krec(30); Context.usluga.onStartCommand(new android.content.Intent(g, Usluga.class).setAction("cisza"), 0, 2); krec(30); jest("„Wycisz”: cisza i koniec usługi", w.js.get(w.js.size() - 1).contains("wqCisza(1)") && Context.usluga == null && android.os.PowerManager.trzyma == 0); krec(2600); jest("wyciszona gra w tle zostaje wstrzymana", log("web.onPause"));
        g.onStart(); g.onResume(); krec(30); jest("po powrocie muzyka znów gra", w.js.get(w.js.size() - 1).contains("wqCisza(0)"));
        most(w, "online", true, "ABCD"); krec(30); Context.LOG.clear(); g.onPause(); g.onStop(); krec(30); jest("online z muzyką w tle", log("online | Gra online trwa | Pokój ABCD – dotknij, aby wrócić do gry [Wycisz]")); android.media.AudioManager.kto.onAudioFocusChange(-1); krec(30); jest("inny odtwarzacz: cisza, ale pokój działa dalej", Context.usluga != null && android.os.PowerManager.trzyma == 0); g.onStart(); g.onResume(); krec(30);
        most(w, "online", false, ""); most(w, "muzyka", false); krec(30); Context.LOG.clear(); g.onPause(); g.onStop(); krec(30); jest("muzyka wyłączona: gra w tle śpi", log("web.onPause") && Context.usluga == null); g.onStart(); g.onResume();
        Gra z = wlacz(); t0 = System.currentTimeMillis(); while (System.currentTimeMillis() - t0 < 20000 && WebView.OST.strona == null) krec(100); krec(400); most(WebView.OST, "muzyka", true); krec(30); z.onPause(); z.onStop(); Context.usluga.onTaskRemoved(null); krec(30); jest("wyrzucenie z listy aplikacji zamyka grę i muzykę", z.koniec && Context.usluga == null && android.os.PowerManager.trzyma == 0); z.onDestroy(); Gra.ja = g;
        w.kl0.onRenderProcessGone(w, null); krec(50); jest("widok zamknięty przez system: odtworzenie", g.odtworz); g.onStop(); g.onDestroy();
        Gra h = wlacz(); t0 = System.currentTimeMillis(); while (System.currentTimeMillis() - t0 < 20000 && WebView.OST.strona == null) krec(100); krec(500); jest("ponowne uruchomienie", WebView.OST.strona != null && WebView.OST != w);
        g = h; WebView.OST.wstecz = "0"; g.onBackPressed(); krec(50); jest("Wstecz w menu zamyka aplikację", g.koniec); g.onStop(); g.onDestroy(); krec(300);
        // awaria: opis zapisuje się i pokazuje przy następnym włączeniu, a gra daje się uruchomić
        Thread x = new Thread("test") { @Override public void run() { throw new IllegalStateException("udawana awaria"); } }; x.start(); x.join(); jest("awaria przekazana systemowi", awaria != null); awaria = null;
        WebView.OST = null; Gra k = wlacz(); krec(100); android.view.ViewGroup l = (android.view.ViewGroup) ((android.view.ViewGroup) k.widok).dz.get(0);
        jest("po awarii widać opis zamiast gry", WebView.OST == null && log("udawana awaria")); l.dz.get(1).kl.onClick(null); jest("wysyłanie opisu", log("chooser:Wyślij opis błędu"));
        l.dz.get(2).kl.onClick(null); t0 = System.currentTimeMillis(); while (System.currentTimeMillis() - t0 < 20000 && WebView.OST.strona == null) krec(100); krec(500); jest("gra rusza po opisie awarii", ((android.view.ViewGroup) k.widok).dz.size() == 1 && WebView.OST.strona != null);
        System.out.println(zle == 0 ? "WSZYSTKO OK" : "BŁĘDY: " + zle); System.exit(zle == 0 ? 0 : 1);
    }
}
