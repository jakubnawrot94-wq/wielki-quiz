package android.view;

public class ViewPropertyAnimator{ Runnable r; public ViewPropertyAnimator alpha(float f){return this;} public ViewPropertyAnimator setDuration(long l){return this;} public ViewPropertyAnimator withEndAction(Runnable r){this.r=r;return this;} public void start(){new android.os.Handler(null).postDelayed(r,50);} }
