package party.echo.local;
import android.webkit.WebView;
public class Main extends android.app.Activity implements android.webkit.ValueCallback<String> {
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
    private boolean backPending;

    @Override public void onBackPressed(){
        if(backPending || isFinishing())return;
        backPending=true;
        page.evaluateJavascript("window.handleBack && handleBack()",this);
    }

    @Override public void onReceiveValue(String handled){
        backPending=false;
        if(!"true".equals(handled) && !isDestroyed())finish();
    }
}
