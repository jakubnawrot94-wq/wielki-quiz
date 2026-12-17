package android.app;

public class PendingIntent{ public static final int FLAG_UPDATE_CURRENT=1,FLAG_IMMUTABLE=2; public static PendingIntent getService(android.content.Context c,int k,android.content.Intent i,int f){return getActivity(c,k,i,f);} public static PendingIntent getActivity(android.content.Context c,int k,android.content.Intent i,int f){if((f&2)==0)throw new IllegalArgumentException("FLAG_IMMUTABLE");return new PendingIntent();} }
