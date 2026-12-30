package party.echo.local;
import android.webkit.WebView;
public class Main extends android.app.Activity {
    WebView page;
    public void onCreate(android.os.Bundle state){
        super.onCreate(state);
        getWindow().addFlags(android.view.WindowManager.LayoutParams.FLAG_SECURE);
        page=new WebView(this);
        page.setWebChromeClient(new android.webkit.WebChromeClient());
        page.getSettings().setJavaScriptEnabled(true);
        page.getSettings().setDomStorageEnabled(true);
        page.setBackgroundColor(0xff171629);
        android.widget.FrameLayout root=new android.widget.FrameLayout(this);
        root.setBackgroundColor(0xff171629);
        root.setFitsSystemWindows(true);
        root.addView(page);
        setContentView(root);
        page.loadUrl("file:///android_asset/index.html");
    }
    protected void onPause(){
        page.loadUrl("javascript:window.cover && cover()");
        super.onPause();
    }
    public void onBackPressed(){ page.loadUrl("javascript:window.leave && leave()"); }
}
