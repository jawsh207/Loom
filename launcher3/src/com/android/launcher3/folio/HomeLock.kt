/*
 * Copyright (C) 2026 The Folio Authors
 * SPDX-License-Identifier: Apache-2.0
 */
package com.android.launcher3.folio

import android.app.Activity
import android.app.Application
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.content.SharedPreferences
import android.os.Bundle
import android.view.View
import android.widget.Toast
import androidx.core.content.ContextCompat
import com.android.launcher3.AbstractFloatingView
import com.android.launcher3.BubbleTextView
import com.android.launcher3.Launcher
import com.android.launcher3.LauncherFiles
import com.android.launcher3.R

/**
 * "Lock home screen": while it's on, shortcuts, folders and widgets on the home screen and
 * dock can't be moved, removed, resized or added. Apps still open normally.
 *
 * Long-pressing an empty spot shows [HomeLockPopup] while it's locked, whose button, held down,
 * unlocks the home screen. It then stays unlocked until one of these locks it again:
 * "Lock desktop" in the empty-spot menu, leaving for another app or screen, or the screen
 * turning off. Opening Loom's own screens (Home settings and so on) and rotating the phone don't count.
 */
object HomeLock {
    /** Matches the switch in launcher_preferences.xml. */
    const val PREF_KEY = "pref_folio_lock_home"

    /** Unlocked from the popup until something locks it again; the setting itself stays on. Main thread only. */
    @Volatile
    private var tempUnlocked = false
    private var screenReceiver: BroadcastReceiver? = null
    /** A Loom screen other than the launcher is resumed. Main thread only. */
    private var loomScreenOpen = false
    private var callbacksInstalled = false
    private var appContext: Context? = null

    private fun prefs(context: Context): SharedPreferences =
        context.getSharedPreferences(LauncherFiles.SHARED_PREFERENCES_KEY, Context.MODE_PRIVATE)

    /** Turning the setting on or off ends any temporary unlock. Kept as a strong reference. */
    private val prefListener = SharedPreferences.OnSharedPreferenceChangeListener { _, key ->
        if (key == PREF_KEY) endUnlock()
    }
    private var listening = false

    @JvmStatic
    fun isLocked(context: Context): Boolean =
        !tempUnlocked && prefs(context).getBoolean(PREF_KEY, false)

    /** True while the setting is on but the popup has unlocked the home screen. */
    @JvmStatic
    fun isUnlockedFromPopup(context: Context): Boolean =
        tempUnlocked && prefs(context).getBoolean(PREF_KEY, false)

    @JvmStatic
    fun showLockedMessage(context: Context) {
        Toast.makeText(context, R.string.folio_lock_toast, Toast.LENGTH_SHORT).show()
    }

    /**
     * A long press on [v] while the home screen is locked: an app icon shows its menu (app
     * shortcuts, app info, Rename...; Remove and the like stay hidden) without being picked up.
     * Anything else (folders, widgets) gets a note on how to unlock: touch and hold an empty spot.
     */
    @JvmStatic
    fun onLockedLongPress(launcher: Launcher, v: View): Boolean {
        if (v is BubbleTextView && v.canShowLongPressPopup() &&
                launcher.popupControllerForAppIcons.show(v) != null) {
            return true
        }
        showLockedMessage(launcher)
        return true
    }

    /** A long press on an empty part of the home screen while it's locked. */
    @JvmStatic
    fun onLockedLongPressAt(launcher: Launcher, @Suppress("UNUSED_PARAMETER") x: Float,
            @Suppress("UNUSED_PARAMETER") y: Float) {
        HomeLockPopup.show(launcher)
    }

    /** Unlocks the home screen until it's locked again. */
    fun unlock(launcher: Launcher) {
        if (!listening) {
            prefs(launcher).registerOnSharedPreferenceChangeListener(prefListener)
            listening = true
        }
        tempUnlocked = true
        LongPressLog.log("unlocked from popup")
        registerScreenOff(launcher.applicationContext)
        Toast.makeText(launcher, R.string.folio_lock_unlocked, Toast.LENGTH_SHORT).show()
    }

    /** "Lock desktop" from the empty-spot menu: locks the home screen again right away. */
    @JvmStatic
    fun lockNow(launcher: Launcher) {
        if (!tempUnlocked) return
        endUnlock()
        AbstractFloatingView.closeOpenViews(launcher, true,
            AbstractFloatingView.TYPE_WIDGET_RESIZE_FRAME or
                AbstractFloatingView.TYPE_WIDGETS_BOTTOM_SHEET or
                AbstractFloatingView.TYPE_ACTION_POPUP)
        Toast.makeText(launcher, R.string.folio_lock_relocked, Toast.LENGTH_SHORT).show()
    }

    /**
     * Called when the launcher stops. Leaving for another app or screen locks an unlocked home
     * screen again. Loom's own screens (Home settings, the widget picker, Backup...) don't count
     * as leaving, and rotation also stops the launcher, so [Launcher] skips this for that.
     */
    @JvmStatic
    fun onLeftLauncher() {
        if (!loomScreenOpen) endUnlock()
    }

    /**
     * Tracks Loom's own activities other than the launcher. The launcher stops only after the
     * activity it opened has resumed, so at that point [loomScreenOpen] says where the user went.
     * Installed once from the launcher's onCreate.
     */
    @JvmStatic
    fun install(app: Application) {
        if (callbacksInstalled) return
        callbacksInstalled = true
        app.registerActivityLifecycleCallbacks(object : Application.ActivityLifecycleCallbacks {
            override fun onActivityResumed(activity: Activity) {
                if (activity !is Launcher) loomScreenOpen = true
            }
            override fun onActivityPaused(activity: Activity) {
                if (activity !is Launcher) loomScreenOpen = false
            }
            override fun onActivityCreated(activity: Activity, savedInstanceState: Bundle?) {}
            override fun onActivityStarted(activity: Activity) {}
            override fun onActivityStopped(activity: Activity) {}
            override fun onActivitySaveInstanceState(activity: Activity, outState: Bundle) {}
            override fun onActivityDestroyed(activity: Activity) {}
        })
    }

    private fun endUnlock() {
        tempUnlocked = false
        unregisterScreenOff()
    }

    /** Locks again when the screen turns off, even if the launcher isn't told it stopped. */
    private fun registerScreenOff(context: Context) {
        if (screenReceiver != null) return
        val receiver = object : BroadcastReceiver() {
            override fun onReceive(c: Context, intent: Intent) {
                if (intent.action == Intent.ACTION_SCREEN_OFF) {
                    LongPressLog.log("screen off, unlocked=$tempUnlocked")
                    endUnlock()
                }
            }
        }
        ContextCompat.registerReceiver(context, receiver,
            IntentFilter(Intent.ACTION_SCREEN_OFF), ContextCompat.RECEIVER_NOT_EXPORTED)
        screenReceiver = receiver
        appContext = context
    }

    private fun unregisterScreenOff() {
        val receiver = screenReceiver ?: return
        runCatching { appContext?.unregisterReceiver(receiver) }
        screenReceiver = null
        appContext = null
    }
}
