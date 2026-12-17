package android.net;

public class Uri{ java.net.URI u; public static Uri parse(String s){Uri r=new Uri();r.u=java.net.URI.create(s);return r;} public String getHost(){return u.getHost();} public String getLastPathSegment(){String p=u.getPath();if(p==null||p.isEmpty()||p.equals("/"))return null;return p.substring(p.lastIndexOf('/')+1);} public String toString(){return u.toString();} }
