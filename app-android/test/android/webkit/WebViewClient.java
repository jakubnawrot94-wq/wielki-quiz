package android.webkit;

public class WebViewClient{ public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){return null;} public boolean shouldOverrideUrlLoading(WebView v,String u){return false;} public void onPageFinished(WebView v,String u){} public boolean onRenderProcessGone(WebView v,RenderProcessGoneDetail d){return false;} }
