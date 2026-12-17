package pl.wielkiquiz.gra;

import android.app.Notification;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.os.Build;
import android.os.IBinder;

/** Utrzymuje połączenie w trakcie gry online, gdy gracz przełączy się na chwilę do innej aplikacji (np. żeby wysłać kod pokoju). */
public class Usluga extends Service {
    static final int ID_ONLINE = 1, ID_TURA = 2;

    @Override public IBinder onBind(Intent i) { return null; }

    @Override public int onStartCommand(Intent i, int flagi, int id) {
        String kod = i == null ? "" : i.getStringExtra("kod");
        try { startForeground(ID_ONLINE, powiadomienie(this, "online", "Gra online trwa", kod == null || kod.length() == 0 ? "Dotknij, aby wrócić do gry" : "Pokój " + kod + " – dotknij, aby wrócić do gry", true)); } catch (Exception e) { stopSelf(); }
        return START_NOT_STICKY;
    }

    @Override public void onTaskRemoved(Intent i) { stopSelf(); }

    static void kanaly(Context c) {
        if (Build.VERSION.SDK_INT < 26) return;
        try { // API 26+, wywoływane pośrednio, bo budujemy z paczek systemowych Ubuntu (API 23)
            Class<?> k = Class.forName("android.app.NotificationChannel");
            NotificationManager m = (NotificationManager) c.getSystemService(Context.NOTIFICATION_SERVICE);
            java.lang.reflect.Method dodaj = NotificationManager.class.getMethod("createNotificationChannel", k);
            java.lang.reflect.Constructor<?> nowy = k.getConstructor(String.class, CharSequence.class, int.class);
            dodaj.invoke(m, nowy.newInstance("online", "Gra online w tle", 2));
            dodaj.invoke(m, nowy.newInstance("tura", "Twoja kolej i czat", 4));
        } catch (Exception e) { /* bez kanałów nie będzie powiadomień, gra działa dalej */ }
    }

    static Notification powiadomienie(Context c, String kanal, String tytul, String tekst, boolean stale) {
        Notification.Builder b = null;
        if (Build.VERSION.SDK_INT >= 26) try { b = Notification.Builder.class.getConstructor(Context.class, String.class).newInstance(c, kanal); } catch (Exception e) { b = null; }
        if (b == null) b = new Notification.Builder(c);
        Intent i = new Intent(c, Gra.class).setAction(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER).setFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP);
        b.setSmallIcon(R.drawable.ic_powiadomienie).setContentTitle(tytul).setContentText(tekst).setColor(0xfff3a51c).setOngoing(stale).setAutoCancel(!stale)
            .setContentIntent(PendingIntent.getActivity(c, 0, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        if (!stale) b.setDefaults(Notification.DEFAULT_ALL).setPriority(Notification.PRIORITY_HIGH);
        return b.build();
    }
}
