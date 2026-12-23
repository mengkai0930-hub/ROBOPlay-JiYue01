package com.roboplay.jiyue;

import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.os.Bundle;
import android.os.Handler;
import android.os.HandlerThread;
import android.os.IBinder;
import android.util.Log;

import kmp.buquee.simo.companion.sdk.AdapterClient;
import kmp.buquee.simo.companion.sdk.Wire;

/**
 * Discovery anchor and process-wide, Adapter-only Simo Companion client.
 * Compiled against the official Simo Companion SDK 1.0.0 jar supplied by the
 * operator (protocol major 1). SDK code is neither copied nor reimplemented.
 *
 * Deliberately advertises capabilities=0: no appearance, theme, opacity,
 * diagnostics, lifecycle, fullscreen, lyrics, playback or audio-focus claims.
 * ROBOPlay's upstream ZkPlay stream stays the sole owner of every frame and every sound.
 */
public final class SimoAdapterService extends Service {
    private static final String TAG = "ROBOPlayJiYue-Simo";
    private static final String CACHE_NAME = "roboplay_jiyue_simo_adapter_v1";
    private static final int CAPABILITIES = 0;
    private static boolean started;
    private static HandlerThread workerThread;
    private static Handler worker;
    private static volatile AdapterClient client;

    @Override
    public void onCreate() {
        super.onCreate();
        ensureStarted(getApplicationContext());
    }

    @Override
    public IBinder onBind(Intent intent) {
        return null;
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        // Allows the Host to cold-start this exported DISCOVER anchor. It only
        // registers the Adapter channel; it never opens a player or plays audio.
        ensureStarted(getApplicationContext());
        return START_STICKY;
    }

    /**
     * Safe from Service.onCreate and from ROBOPlay's own Activity lifecycle.
     * Only the first call starts one process-wide worker; later calls do no I/O.
     */
    public static synchronized void ensureStarted(Context context) {
        if (started || context == null) return;
        final Context app = context.getApplicationContext();
        if (app == null) return;
        started = true;
        workerThread = new HandlerThread("roboplay-jiyue-simo");
        workerThread.start();
        worker = new Handler(workerThread.getLooper());
        worker.post(new Runnable() {
            @Override
            public void run() {
                final AdapterClient.Listener listener = new AdapterClient.Listener() {
                    @Override public void policy(Bundle policy, boolean cached) {
                        // capabilities=0: this app does not consume Host appearance policy.
                    }

                    @Override public void diagnostics(Bundle policy, boolean cached) {
                        // capabilities=0: no shared diagnostics log endpoint is claimed.
                    }

                    @Override public void lifecycle(String id, String command, Bundle args) {
                        Bundle detail = new Bundle();
                        detail.putString("reason", "unsupported_command");
                        AdapterClient peer = client;
                        if (peer != null) peer.acknowledge(id, Wire.ResultCode.DENIED, detail);
                    }

                    @Override public void failure(String reason) {
                        Log.w(TAG, "adapter failure=" + reason);
                    }
                };
                try {
                    // SDK contract: construct and connect on the dedicated worker,
                    // never on the UI thread. connect() only binds; it never plays.
                    AdapterClient created = new AdapterClient(app, worker, Wire.CompanionProtocol.HOST_PACKAGE,
                            CAPABILITIES, CACHE_NAME, listener);
                    client = created;
                    Log.i(TAG, "Adapter-only connect protocol=" + Wire.CompanionProtocol.VERSION
                            + " capabilities=" + CAPABILITIES);
                    created.connect();
                } catch (RuntimeException | LinkageError e) {
                    client = null;
                    synchronized (SimoAdapterService.class) {
                        started = false;
                    }
                    Log.w(TAG, "adapter init failed: " + e.getClass().getSimpleName());
                }
            }
        });
    }
}
