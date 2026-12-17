package android.os;

public class Handler{ public Handler(Looper l){} public boolean post(Runnable r){return postDelayed(r,0);} public boolean postDelayed(Runnable r,long ms){Looper.dodaj(r,ms);return true;} }
