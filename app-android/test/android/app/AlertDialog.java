package android.app;

public class AlertDialog{ public static class Builder{ public Builder(android.content.Context c){} public Builder setTitle(CharSequence s){android.content.Context.LOG.add("okno: "+s);return this;} public Builder setMessage(CharSequence s){return this;} public Builder setPositiveButton(CharSequence s,Object o){return this;} public AlertDialog show(){android.os.Looper.sprawdz();return null;} } }
