package android.webkit;

public class PermissionRequest{ public static final String RESOURCE_AUDIO_CAPTURE="android.webkit.resource.AUDIO_CAPTURE"; public String stan=""; final String[] z; final String o; public PermissionRequest(String o,String... z){this.o=o;this.z=z;} public android.net.Uri getOrigin(){return android.net.Uri.parse(o);} public String[] getResources(){return z;} public void grant(String[] r){android.os.Looper.sprawdz();stan="zgoda "+String.join(",",r);} public void deny(){android.os.Looper.sprawdz();stan="odmowa";} }
