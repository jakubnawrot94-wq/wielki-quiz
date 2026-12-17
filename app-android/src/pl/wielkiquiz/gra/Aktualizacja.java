package pl.wielkiquiz.gra;

import java.io.*;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Pobieranie nowych wersji gry z GitHuba. Czysta Java (bez Androida), żeby dało się ją sprawdzić na komputerze.
 *  Każda wersja ma własny katalog gra-X.Y.Z, a version.json zapisujemy na końcu – katalog bez niego jest niedokończony. */
final class Aktualizacja {
    interface Zrodlo { InputStream otworz(String nazwa) throws IOException; }
    interface Postep { void pobrano(long bajty); }

    static final class Wersja {
        String numer; String json; final Map<String, String> sumy = new LinkedHashMap<String, String>();
    }

    private final File baza; private final Zrodlo wbudowana; private final String adres;

    Aktualizacja(File baza, Zrodlo wbudowana, String adres) { this.baza = baza; this.wbudowana = wbudowana; this.adres = adres; }

    static Wersja czytaj(String json) {
        Matcher m = Pattern.compile("\"version\"\\s*:\\s*\"(\\d+\\.\\d+\\.\\d+)\"").matcher(json);
        if (!m.find()) return null;
        Wersja w = new Wersja(); w.numer = m.group(1); w.json = json;
        Matcher s = Pattern.compile("\"sha256\"\\s*:\\s*\\{([^}]*)\\}").matcher(json);
        if (!s.find()) return null;
        Matcher p = Pattern.compile("\"([A-Za-z0-9_][A-Za-z0-9_.-]*)\"\\s*:\\s*\"([0-9a-f]{64})\"").matcher(s.group(1));
        while (p.find()) w.sumy.put(p.group(1), p.group(2));
        return w.sumy.containsKey("index.html") ? w : null;
    }

    static int porownaj(String a, String b) {
        String[] x = a.split("\\."), y = b.split("\\.");
        for (int i = 0; i < 3; i++) { int d = Integer.parseInt(x[i]) - Integer.parseInt(y[i]); if (d != 0) return d; }
        return 0;
    }

    /** Wersja z katalogu albo (dla null) wbudowana w aplikację. */
    Wersja wersja(File k) {
        try { return czytaj(new String(wszystko(k == null ? wbudowana.otworz("version.json") : new FileInputStream(new File(k, "version.json"))), "UTF-8")); }
        catch (Exception e) { return null; }
    }

    /** Katalog z najnowszą kompletną grą; null oznacza wersję wbudowaną. */
    File najnowsza() {
        File best = null; Wersja b = wersja(null); String nr = b == null ? "0.0.0" : b.numer;
        File[] l = baza.listFiles();
        if (l != null) for (File f : l) {
            if (!f.isDirectory() || !f.getName().startsWith("gra-")) continue;
            Wersja w = wersja(f);
            if (w == null || porownaj(w.numer, nr) <= 0) continue;
            boolean jest = true;
            for (String n : w.sumy.keySet()) if (new File(f, n).length() == 0) jest = false;
            if (jest) { best = f; nr = w.numer; }
        }
        return best;
    }

    /** Usuwa stare i niedokończone katalogi. */
    void sprzataj(File zostaw) {
        File[] l = baza.listFiles();
        if (l != null) for (File f : l) if (f.isDirectory() && f.getName().startsWith("gra-") && !f.equals(zostaw)) usun(f);
    }

    /** Numer i sumy wersji z GitHuba, jeśli jest nowsza od „teraz”; inaczej null. */
    Wersja nowsza(String teraz) throws IOException {
        HttpURLConnection c = polacz("version.json", 5000, 6000);
        try {
            Wersja w = czytaj(new String(wszystko(c.getInputStream()), "UTF-8"));
            return w != null && porownaj(w.numer, teraz) > 0 ? w : null;
        } finally { c.disconnect(); }
    }

    /** Pobiera tylko pliki, które się zmieniły, i sprawdza sumy kontrolne. */
    synchronized File pobierz(Wersja w, File teraz, Postep p) throws Exception {
        File k = new File(baza, "gra-" + w.numer);
        Wersja gotowa = wersja(k.isDirectory() ? k : null);
        if (k.isDirectory() && gotowa != null && gotowa.numer.equals(w.numer)) return k;
        usun(k);
        if (!k.mkdirs()) throw new IOException("nie można utworzyć katalogu");
        Wersja stara = wersja(teraz); long razem = 0;
        for (Map.Entry<String, String> e : w.sumy.entrySet()) {
            String n = e.getKey(); File cel = new File(k, n);
            if (stara != null && e.getValue().equals(stara.sumy.get(n))) {
                try {
                    if (zapisz(teraz == null ? wbudowana.otworz(n) : new FileInputStream(new File(teraz, n)), cel, null, 0).equals(e.getValue())) continue;
                } catch (IOException x) { /* pobierzemy z sieci */ }
            }
            HttpURLConnection c = polacz(n, 10000, 20000);
            try {
                if (!zapisz(c.getInputStream(), cel, p, razem).equals(e.getValue())) throw new IOException("suma kontrolna się nie zgadza: " + n);
            } finally { c.disconnect(); }
            razem += cel.length();
        }
        zapisz(new ByteArrayInputStream(w.json.getBytes("UTF-8")), new File(k, "version.json"), null, 0);
        return k;
    }

    private HttpURLConnection polacz(String plik, int polacz, int czytaj) throws IOException {
        HttpURLConnection c = (HttpURLConnection) new URL(adres + plik + "?t=" + System.currentTimeMillis()).openConnection();
        c.setConnectTimeout(polacz); c.setReadTimeout(czytaj); c.setUseCaches(false);
        if (c.getResponseCode() != 200) { int r = c.getResponseCode(); c.disconnect(); throw new IOException("HTTP " + r); }
        return c;
    }

    private static String zapisz(InputStream we, File cel, Postep p, long przed) throws IOException {
        try {
            MessageDigest d = MessageDigest.getInstance("SHA-256");
            OutputStream wy = new FileOutputStream(cel);
            try {
                byte[] b = new byte[65536]; long n = przed; int r;
                while ((r = we.read(b)) > 0) { wy.write(b, 0, r); d.update(b, 0, r); n += r; if (p != null) p.pobrano(n); }
            } finally { wy.close(); }
            StringBuilder s = new StringBuilder();
            for (byte x : d.digest()) s.append(String.format("%02x", x & 255));
            return s.toString();
        } catch (java.security.NoSuchAlgorithmException e) { throw new IOException(e); } finally { we.close(); }
    }

    private static byte[] wszystko(InputStream we) throws IOException {
        try {
            ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[16384]; int r;
            while ((r = we.read(b)) > 0) o.write(b, 0, r);
            return o.toByteArray();
        } finally { we.close(); }
    }

    private static void usun(File f) { File[] l = f.listFiles(); if (l != null) for (File x : l) usun(x); f.delete(); }
}
