package android.view;

public class View{ public static final int OVER_SCROLL_NEVER=2,VISIBLE=0,GONE=8; public interface OnClickListener{void onClick(View v);} public OnClickListener kl; public int wid=0; public ViewGroup rodzic;
 public View(android.content.Context c){android.os.Looper.sprawdz();} public void setBackgroundColor(int c){} public void setOverScrollMode(int m){} public void setPadding(int a,int b,int c,int d){} public void setClickable(boolean b){}
 public void setVisibility(int v){android.os.Looper.sprawdz();wid=v;} public void setOnClickListener(OnClickListener l){kl=l;} public ViewPropertyAnimator animate(){return new ViewPropertyAnimator();} }
