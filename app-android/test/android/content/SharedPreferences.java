package android.content;

public class SharedPreferences{ java.util.Map<String,Object> m=new java.util.HashMap<String,Object>(); public boolean getBoolean(String k,boolean d){return m.containsKey(k)?(Boolean)m.get(k):d;} public Editor edit(){return new Editor();}
 public class Editor{ public Editor putBoolean(String k,boolean v){m.put(k,v);return this;} public void apply(){} } }
