package android.app;

public class NotificationManager{ java.util.Set<String> k=new java.util.HashSet<String>(); public void createNotificationChannel(NotificationChannel c){k.add(c.id);} public void cancel(int i){} public void notify(int i,Notification n){if(!k.contains(n.kanal))throw new RuntimeException("brak kanału "+n.kanal);android.content.Context.LOG.add("powiadomienie: "+n);} }
