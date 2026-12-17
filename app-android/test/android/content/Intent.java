package android.content;

public class Intent{ public static final String ACTION_VIEW="view",ACTION_MAIN="main",ACTION_SEND="send",CATEGORY_LAUNCHER="l",EXTRA_TEXT="text"; public static final int FLAG_ACTIVITY_NEW_TASK=1,FLAG_ACTIVITY_SINGLE_TOP=2;
 public Class<?> cel; String a; Object d; public java.util.Map<String,String> ex=new java.util.TreeMap<String,String>();
 public Intent(Context c,Class<?> k){cel=k;} public Intent(String a){this.a=a;} public Intent(String a,android.net.Uri u){this.a=a;d=u;}
 public String getAction(){return a;} public Intent setAction(String s){a=s;return this;} public Intent addCategory(String s){return this;} public Intent setFlags(int f){return this;} public Intent addFlags(int f){return this;} public Intent setType(String t){return this;}
 public Intent putExtra(String k,String v){ex.put(k,v);return this;} public String getStringExtra(String k){return ex.get(k);} public static Intent createChooser(Intent i,CharSequence t){i.a="chooser:"+t;return i;} public String toString(){return a+" "+(d==null?"":d)+ex;} }
