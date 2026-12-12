package com.totkrecompandroid;

import android.app.Application;
import android.system.ErrnoException;
import android.system.Os;
import android.util.Log;

public class EnvApp extends Application {
    @Override
    public void onCreate() {
        super.onCreate();
        try {
            // prueba de rendimiento: se omiten los draws de los pases solo-depth con depth 800x800 (shadow map)
            Os.setenv("LARECOMP_VK_SKIP_DEPTH", "800x800", false);
        } catch (ErrnoException e) {
            Log.w("TOTKRecompAndroid", "default env: " + e);
        }
    }
}
