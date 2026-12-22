package android.content;

public abstract class Context { public static final String NOTIFICATION_SERVICE="notification",AUDIO_SERVICE="audio",POWER_SERVICE="power"; static final android.media.AudioManager AM=new android.media.AudioManager(); static final android.os.PowerManager PM=new android.os.PowerManager();
 public static java.io.File DANE; public static java.io.File ZASOBY; public static java.util.List<String> LOG=java.util.Collections.synchronizedList(new java.util.ArrayList<String>());
 static final android.app.NotificationManager NM=new android.app.NotificationManager(); static final java.util.Map<String,SharedPreferences> PR=new java.util.HashMap<String,SharedPreferences>();
 public java.io.File getFilesDir(){return DANE;} public android.content.res.AssetManager getAssets(){return new android.content.res.AssetManager();}
 public android.content.res.Resources getResources(){return new android.content.res.Resources();} public Object getSystemService(String n){return n.equals("audio")?AM:n.equals("power")?PM:(Object)NM;}
 public SharedPreferences pref(String n){SharedPreferences p=PR.get(n);if(p==null)PR.put(n,p=new SharedPreferences());return p;}
 public SharedPreferences getSharedPreferences(String n,int m){return pref(n);}
 public static java.util.Set<String> ZGODY=new java.util.HashSet<String>(); public int checkSelfPermission(String p){return ZGODY.contains(p)?0:-1;} public Context getApplicationContext(){return this;}
 public static android.app.Service usluga;
 public Object startService(Intent i){LOG.add("startService "+i.ex);android.os.Looper.sprawdz();try{Class<?> c=i.cel;java.lang.reflect.Constructor<?> k=c.getDeclaredConstructor();k.setAccessible(true);if(usluga==null)usluga=(android.app.Service)k.newInstance();usluga.onStartCommand(i,0,1);}catch(Exception e){throw new RuntimeException(e);}return null;}
 public boolean stopService(Intent i){boolean b=usluga!=null;LOG.add("stopService "+b);if(b){android.app.Service u=usluga;usluga=null;u.onDestroy();}return b;}
 public void startActivity(Intent i){LOG.add("startActivity "+i);} }
