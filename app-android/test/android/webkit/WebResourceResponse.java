package android.webkit;

public class WebResourceResponse{ public String typ; public int kod; public java.io.InputStream we; public WebResourceResponse(String m,String e,int s,String r,java.util.Map<String,String> h,java.io.InputStream i){if(s<100||s>599||(s>299&&s<400))throw new IllegalArgumentException("status");if(r==null||r.trim().isEmpty())throw new IllegalArgumentException("reason");typ=m;kod=s;we=i;} }
