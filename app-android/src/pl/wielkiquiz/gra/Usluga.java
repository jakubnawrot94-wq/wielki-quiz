package pl.wielkiquiz.gra;

import android.app.Notification;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.os.Build;
import android.os.IBinder;
import android.os.PowerManager;

/** Utrzymuje grę przy życiu w tle: połączenie w grze online oraz muzykę po wygaszeniu ekranu i w innej aplikacji. */
public class Usluga extends Service {
    static final int ID_ONLINE = 1, ID_TURA = 2;
    private PowerManager.WakeLock czuwanie;

    @Override public IBinder onBind(Intent i) { return null; }

    @Override public int onStartCommand(Intent i, int flagi, int id) {
        if (i != null && "cisza".equals(i.getAction())) { if (Gra.ja != null) Gra.ja.wycisz(); else stopSelf(); return START_NOT_STICKY; }
        String kod = i == null ? null : i.getStringExtra("kod");
        boolean online = i != null && "1".equals(i.getStringExtra("online")), muzyka = i != null && "1".equals(i.getStringExtra("muzyka")), rozmowa = i != null && "1".equals(i.getStringExtra("rozmowa"));
        String tytul = rozmowa ? "Rozmowa w grze trwa" : online ? "Gra online trwa" : "Muzyka z gry", tekst = online && kod != null && kod.length() > 0 ? "Pokój " + kod + " – dotknij, aby wrócić do gry" : "Dotknij, aby wrócić do gry";
        try { naWierzch(powiadomienie(this, "online", tytul, tekst, true, muzyka), rozmowa); } catch (Exception e) { stopSelf(); return START_NOT_STICKY; }
        czuwaj(muzyka || rozmowa);
        return START_NOT_STICKY;
    }

    /** Android 10+ chce wiedzieć, do czego służy usługa: 2 = odtwarzanie dźwięku, 128 = mikrofon (typy dopisuje do manifestu build.sh). */
    private void naWierzch(Notification n, boolean mikrofon) {
        if (Build.VERSION.SDK_INT >= 30) try {
            Service.class.getMethod("startForeground", int.class, Notification.class, int.class).invoke(this, ID_ONLINE, n, mikrofon ? 130 : 2); return;
        } catch (Exception e) { /* poniżej zwykły sposób */ }
        startForeground(ID_ONLINE, n);
    }

    /** Przy zgaszonym ekranie procesor zasypia po chwili i muzyka by się urwała; blokada działa tylko, gdy muzyka naprawdę gra w tle. */
    private void czuwaj(boolean tak) {
        try {
            if (tak && czuwanie == null) {
                czuwanie = ((PowerManager) getSystemService(Context.POWER_SERVICE)).newWakeLock(PowerManager.PARTIAL_WAKE_LOCK, "WielkiQuiz:muzyka");
                czuwanie.setReferenceCounted(false); czuwanie.acquire(8 * 3600 * 1000L);
            } else if (!tak && czuwanie != null) { czuwanie.release(); czuwanie = null; }
        } catch (Exception e) { czuwanie = null; }
    }

    @Override public void onDestroy() { czuwaj(false); super.onDestroy(); }

    /** Gracz wyrzucił grę z listy ostatnich aplikacji: zamykamy wszystko, razem z muzyką. */
    @Override public void onTaskRemoved(Intent i) { if (Gra.ja != null) Gra.ja.finish(); stopSelf(); }

    static void kanaly(Context c) {
        if (Build.VERSION.SDK_INT < 26) return;
        try { // API 26+, wywoływane pośrednio, bo budujemy z paczek systemowych Ubuntu (API 23)
            Class<?> k = Class.forName("android.app.NotificationChannel");
            NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
            java.lang.reflect.Method dodaj = NotificationManager.class.getMethod("createNotificationChannel", k);
            java.lang.reflect.Constructor<?> nowy = k.getConstructor(String.class, CharSequence.class, int.class);
            dodaj.invoke(m, nowy.newInstance("online", "Gra i muzyka w tle", 2));
            dodaj.invoke(m, nowy.newInstance("tura", "Twoja kolej i czat", 4));
        } catch (Exception e) { /* bez kanałów nie będzie powiadomień, gra działa dalej */ }
    }

    @SuppressWarnings("deprecation") static Notification powiadomienie(Context c, String kanal, String tytul, String tekst, boolean stale, boolean wycisz) {
        Notification.Builder b = null;
        if (Build.VERSION.SDK_INT >= 26) try { b = Notification.Builder.class.getConstructor(Context.class, String.class).newInstance(c, kanal); } catch (Exception e) { b = null; }
        if (b == null) b = new Notification.Builder(c);
        Intent i = new Intent(c, Gra.class).setAction(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER).setFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP);
        b.setSmallIcon(R.drawable.ic_powiadomienie).setContentTitle(tytul).setContentText(tekst).setColor(0xfff3a51c).setOngoing(stale).setAutoCancel(!stale)
            .setContentIntent(PendingIntent.getActivity(c, 0, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        if (!stale) b.setDefaults(Notification.DEFAULT_ALL).setPriority(Notification.PRIORITY_HIGH);
        if (wycisz) b.addAction(R.drawable.ic_powiadomienie, "Wycisz", PendingIntent.getService(c, 1, new Intent(c, Usluga.class).setAction("cisza"), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        return b.build();
    }
}
