package android.media;
public class AudioManager{ public static final int STREAM_MUSIC=3,AUDIOFOCUS_GAIN=1,AUDIOFOCUS_LOSS=-1,AUDIOFOCUS_LOSS_TRANSIENT=-2; public interface OnAudioFocusChangeListener{void onAudioFocusChange(int z);} public static OnAudioFocusChangeListener kto;
 public int requestAudioFocus(OnAudioFocusChangeListener l,int a,int b){kto=l;return 1;} public int abandonAudioFocus(OnAudioFocusChangeListener l){if(l==null)throw new NullPointerException();kto=null;return 1;} }
