package com.roboplay.jiyue;

import android.app.Activity;
import android.content.Context;
import android.content.Intent;
import android.graphics.Point;
import android.graphics.Rect;
import android.os.Build;
import android.util.DisplayMetrics;
import android.util.Log;
import android.view.Display;
import android.view.View;
import android.view.Window;
import android.view.WindowManager;

import java.util.WeakHashMap;

/**
 * ROBOPlay JiYue 01 lifecycle bridge.
 *
 * Real-car feedback on roboplay01.4/46005 (versionCode 46005): overriding the
 * Activity's WindowManager.LayoutParams with absolute x/width/height produced a
 * narrow, clipped update window whose buttons did not receive taps. Ordinary
 * Activity windows are owned by the OEM task/window manager; a client must not
 * pretend that its requested bounds are the bounds it actually received.
 *
 * This version therefore never rewrites Window attributes and never forces
 * launch bounds. Each screen renders into whatever real window the system
 * grants. The method name applyActivityWindow is kept only because the core
 * module's reviewed lifecycle hook calls it; it now starts the idempotent Simo
 * Adapter registration and records actual window metrics at lifecycle changes.
 * It never touches codecs, surfaces, audio focus, media sessions or vehicle signals.
 */
public final class JiYueRuntime {
    public static final String TAG = "ROBOPlayJiYue";
    public static final String UPDATE_AUTHORITY = "com.zkplay.zcar.roboplay-update";
    private static final WeakHashMap<Activity, String> LAST_LOGGED = new WeakHashMap<>();

    private JiYueRuntime() {}

    public static final class DisplayShape {
        public final int width;
        public final int height;
        public final String source;

        DisplayShape(int width, int height, String source) {
            this.width = width;
            this.height = height;
            this.source = source;
        }
    }

    /** Native display shape for diagnostics only. This is not the app window size. */
    public static DisplayShape displayShape(Context context) {
        WindowManager wm = (WindowManager) context.getSystemService(Context.WINDOW_SERVICE);
        int width = 0;
        int height = 0;
        String source = "unavailable";
        if (wm != null) {
            if (Build.VERSION.SDK_INT >= 30) {
                try {
                    Rect b = wm.getMaximumWindowMetrics().getBounds();
                    width = b.width();
                    height = b.height();
                    source = "maximum-window-metrics";
                } catch (RuntimeException ignored) {}
            }
            try {
                Display d = wm.getDefaultDisplay();
                if (d != null && d.getMode() != null) {
                    Display.Mode mode = d.getMode();
                    int pw = mode.getPhysicalWidth();
                    int ph = mode.getPhysicalHeight();
                    if (pw > 0 && ph > 0) {
                        width = pw;
                        height = ph;
                        source = "display-mode";
                    }
                }
            } catch (RuntimeException ignored) {}
            if (width <= 0 || height <= 0) {
                try {
                    Point p = new Point();
                    wm.getDefaultDisplay().getRealSize(p);
                    width = p.x;
                    height = p.y;
                    source = "default-display-real-size";
                } catch (RuntimeException ignored) {}
            }
            if (width <= 0 || height <= 0) {
                DisplayMetrics dm = context.getResources().getDisplayMetrics();
                width = dm.widthPixels;
                height = dm.heightPixels;
                source = "display-metrics";
            }
        }
        return new DisplayShape(width, height, source);
    }

    /** Pure desired geometry retained for tests/reference only; never sent to WindowManager. */
    public static JiYueGeometry.Bounds desiredBoundsForDisplay(Context context) {
        DisplayShape s = displayShape(context);
        return JiYueGeometry.forDisplay(s.width, s.height);
    }

    /**
     * Legacy method name invoked from core onCreate/onResume. It deliberately
     * does not modify the window. It is idempotent and cheap after first call.
     */
    public static void applyActivityWindow(Activity activity) {
        if (activity == null || activity.isFinishing()) return;
        try {
            SimoAdapterService.ensureStarted(activity.getApplicationContext());
        } catch (RuntimeException | LinkageError e) {
            Log.w(TAG, "Simo adapter init unavailable: " + e.getClass().getSimpleName());
        }
        try {
            DisplayShape shape = displayShape(activity);
            String state = shape.source + "=" + shape.width + "x" + shape.height
                    + "; window=" + actualWindowSummary(activity) + "; policy=system-managed";
            synchronized (LAST_LOGGED) {
                if (!state.equals(LAST_LOGGED.get(activity))) {
                    LAST_LOGGED.put(activity, state);
                    Log.i(TAG, activity.getClass().getSimpleName() + " " + state);
                }
            }
        } catch (RuntimeException | LinkageError e) {
            Log.w(TAG, "Window diagnostics unavailable: " + e.getClass().getSimpleName());
        }
    }

    /**
     * Read-only observation of the window the OEM actually granted. Values may
     * be zero before first layout; the update centre posts one refresh after layout.
     */
    public static String actualWindowSummary(Activity activity) {
        if (activity == null) return "activity=null";
        String metrics = "n/a";
        if (Build.VERSION.SDK_INT >= 30) {
            try {
                Rect b = activity.getWindowManager().getCurrentWindowMetrics().getBounds();
                metrics = b.left + "," + b.top + "," + b.right + "," + b.bottom + " " + b.width() + "x" + b.height();
            } catch (RuntimeException e) {
                metrics = "unavailable(" + e.getClass().getSimpleName() + ")";
            }
        }
        int dw = 0;
        int dh = 0;
        String visible = "n/a";
        try {
            Window window = activity.getWindow();
            View decor = window == null ? null : window.peekDecorView();
            if (decor != null) {
                dw = decor.getWidth();
                dh = decor.getHeight();
                Rect r = new Rect();
                decor.getWindowVisibleDisplayFrame(r);
                if (!r.isEmpty()) {
                    visible = r.left + "," + r.top + "," + r.right + "," + r.bottom + " " + r.width() + "x" + r.height();
                }
            }
        } catch (RuntimeException ignored) {}
        return "currentWindowMetrics=[" + metrics + "] decor=" + dw + "x" + dh + " visible=[" + visible + "]";
    }

    /**
     * Reverts the aggressive launch-bounds experiment. On 46005 real car the
     * forced geometry was unusable; stock startActivity lets the OEM place the
     * projection host in its normal window and keeps input aligned with drawing.
     */
    public static void startOwnScreen(Activity activity, Intent intent) {
        activity.startActivity(intent);
    }

    /** Human-readable diagnostics shown in the update centre; never claims a forced pane succeeded. */
    public static String diagnosticSummary(Context context) {
        DisplayShape shape = displayShape(context);
        String actual = context instanceof Activity ? actualWindowSummary((Activity) context) : "n/a";
        return "ROBOPlay 显示诊断\r\n"
                + "屏幕物理模式: " + shape.width + "×" + shape.height + "（" + shape.source + "）\r\n"
                + "系统实际授予窗口: " + actual + "\r\n"
                + "窗口策略: 自适应系统窗口（不在应用内强改位置/宽度/高度）";
    }
}
