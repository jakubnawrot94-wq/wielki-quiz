package android.widget;

public class TextView extends android.view.View{ public CharSequence t=""; public TextView(android.content.Context c){super(c);} public void setText(CharSequence s){android.os.Looper.sprawdz();t=s;android.content.Context.LOG.add("napis: "+s);} public void setTextColor(int c){} public void setTextSize(float f){} public void setGravity(int g){} public void setTextIsSelectable(boolean b){} }
