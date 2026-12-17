package android.view;

public class ViewGroup extends View{ public java.util.List<View> dz=new java.util.ArrayList<View>(); public static class LayoutParams{public static final int MATCH_PARENT=-1,WRAP_CONTENT=-2;} public ViewGroup(android.content.Context c){super(c);}
 public void addView(View v){addView(v,null);} public void addView(View v,LayoutParams p){android.os.Looper.sprawdz();if(v.rodzic!=null)throw new IllegalStateException("The specified child already has a parent.");v.rodzic=this;dz.add(v);} public void removeView(View v){android.os.Looper.sprawdz();v.rodzic=null;dz.remove(v);} }
