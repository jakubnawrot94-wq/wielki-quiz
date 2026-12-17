package android.speech.tts;

public class TextToSpeech{ public static final int SUCCESS=0,LANG_AVAILABLE=0,QUEUE_FLUSH=0; public static class Engine{public static final String KEY_PARAM_VOLUME="volume";} public interface OnInitListener{void onInit(int s);} 
 public TextToSpeech(android.content.Context c,final OnInitListener l){new android.os.Handler(null).postDelayed(new Runnable(){public void run(){l.onInit(0);}},50);} public int setLanguage(java.util.Locale l){return 1;} public int speak(CharSequence t,int q,android.os.Bundle b,String id){android.content.Context.LOG.add("mowi: "+t);return 0;} public int stop(){return 0;} public void shutdown(){} }
