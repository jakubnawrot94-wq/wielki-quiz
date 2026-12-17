package android.app;

public abstract class Service extends android.content.Context{ public static final int START_NOT_STICKY=2; public abstract android.os.IBinder onBind(android.content.Intent i); public int onStartCommand(android.content.Intent i,int f,int id){return 0;} public void onTaskRemoved(android.content.Intent i){} public void onDestroy(){} public void startForeground(int id,Notification n){LOG.add("usluga na pierwszym planie: "+n);} public void stopSelf(){LOG.add("stopSelf");if(usluga==this){usluga=null;onDestroy();}} }
