/*
 * Copyright (C) 2018 The Android Open Source Project
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *      http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
package com.android.launcher3.touch;

import static android.view.View.INVISIBLE;
import static android.view.View.VISIBLE;

import static com.android.launcher3.LauncherState.ALL_APPS;
import static com.android.launcher3.LauncherState.EDIT_MODE;
import static com.android.launcher3.LauncherState.NORMAL;
import static com.android.launcher3.LauncherState.OVERVIEW;
import static com.android.launcher3.logging.StatsLogManager.LauncherEvent.LAUNCHER_ALLAPPS_ITEM_LONG_PRESSED;

import android.view.View;
import android.util.Log;
import android.view.View.OnLongClickListener;

import com.android.launcher3.DropTarget;
import com.android.launcher3.Launcher;
import com.android.launcher3.celllayout.CellInfo;
import com.android.launcher3.dragndrop.DragController;
import com.android.launcher3.dragndrop.DragOptions;
import com.android.launcher3.folder.Folder;
import com.android.launcher3.logging.StatsLogManager.StatsLogger;
import com.android.launcher3.model.data.ItemInfo;
import com.android.launcher3.model.data.PrivateSpaceInstallAppButtonInfo;
import com.android.launcher3.testing.TestLogging;
import com.android.launcher3.testing.shared.TestProtocol;
import com.android.launcher3.views.BubbleTextHolder;
import com.android.launcher3.widget.LauncherAppWidgetHostView;

/**
 * Class to handle long-clicks on workspace items and start drag as a result.
 */
public class ItemLongClickListener {

    public static final OnLongClickListener INSTANCE_WORKSPACE =
            ItemLongClickListener::onWorkspaceItemLongClick;

    public static final OnLongClickListener INSTANCE_ALL_APPS =
            ItemLongClickListener::onAllAppsItemLongClick;

    private static boolean onWorkspaceItemLongClick(View v) {
        if (v instanceof LauncherAppWidgetHostView) {
            TestLogging.recordEvent(TestProtocol.SEQUENCE_MAIN, "Widgets.onLongClick");
        } else {
            TestLogging.recordEvent(TestProtocol.SEQUENCE_MAIN, "onWorkspaceItemLongClick");
        }
        Launcher launcher = Launcher.getLauncher(v.getContext());
        // Loom: temporary diagnostic (LongPressDiag), remove once the shortcut bug is found.: every workspace long press, and why one is refused.
        Log.d("Launcher", "LongPressDiag: workspace long press on " + v.getClass().getSimpleName());
        if (!canStartDrag(launcher)) {
            Log.d("Launcher", "LongPressDiag: drag blocked: workspaceLocked="
                    + launcher.isWorkspaceLocked() + " dragging="
                    + launcher.getDragController().isDragging() + " splitSelection="
                    + launcher.isSplitSelectionActive());
            // Loom: temporary diagnostic (LongPressDiag), shown as a toast.
            android.widget.Toast.makeText(launcher, "Loom diag: drag blocked (workspaceLocked="
                    + launcher.isWorkspaceLocked() + ", dragging="
                    + launcher.getDragController().isDragging() + ", split="
                    + launcher.isSplitSelectionActive() + ")", android.widget.Toast.LENGTH_LONG).show();
            return false;
        }
        if (!launcher.isInState(NORMAL)
                && !launcher.isInState(OVERVIEW)
                && !launcher.isInState(EDIT_MODE)) {
            return false;
        }
        if (!(v.getTag() instanceof ItemInfo)) return false;
        // Folio: on a locked home screen, a long press offers to unlock it instead.
        if (com.android.launcher3.folio.HomeLock.isLocked(launcher)) return com.android.launcher3.folio.HomeLock.onLockedLongPress(launcher, v);

        launcher.setWaitingForResult(null);
        beginDrag(v, launcher, (ItemInfo) v.getTag(), new DragOptions());
        return true;
    }

    public static void beginDrag(View v, Launcher launcher, ItemInfo info,
            DragOptions dragOptions) {
        if (info.container >= 0) {
            Folder folder = Folder.getOpen(launcher);
            if (folder != null) {
                if (!folder.getIconsInReadingOrder().contains(v)) {
                    folder.close(true);
                } else {
                    folder.startDrag(v, dragOptions);
                    return;
                }
            }
        }

        CellInfo longClickCellInfo = new CellInfo(v, info,
                launcher.getCellPosMapper().mapModelToPresenter(info));
        launcher.getWorkspace().startDrag(longClickCellInfo, dragOptions);
    }

    private static boolean onAllAppsItemLongClick(View view) {
        TestLogging.recordEvent(TestProtocol.SEQUENCE_MAIN, "onAllAppsItemLongClick");
        view.cancelLongPress();
        View v = (view instanceof BubbleTextHolder)
                ? ((BubbleTextHolder) view).getBubbleText()
                : view;
        Launcher launcher = Launcher.getLauncher(v.getContext());
        // Loom: temporary diagnostic (LongPressDiag), remove once the shortcut bug is found.: every drawer long press, and why one is refused.
        Log.d("Launcher", "LongPressDiag: drawer long press on " + v.getClass().getSimpleName());
        if (!canStartAllAppsItemDrag(launcher)) {
            Log.d("Launcher", "LongPressDiag: drawer drag blocked: " + canStartDrag(launcher));
            // Loom: temporary diagnostic (LongPressDiag), shown as a toast.
            android.widget.Toast.makeText(launcher, "Loom diag: drawer drag blocked (workspaceLocked="
                    + launcher.isWorkspaceLocked() + ", dragging="
                    + launcher.getDragController().isDragging() + ", split="
                    + launcher.isSplitSelectionActive() + ")", android.widget.Toast.LENGTH_LONG).show();
            return false;
        }
        if (com.android.launcher3.folio.HomeLock.isLocked(launcher)) return com.android.launcher3.folio.HomeLock.onLockedLongPress(launcher, v);

        StatsLogger logger = launcher.getStatsLogManager().logger();
        if (v.getTag() instanceof ItemInfo itemInfo) {
            if (itemInfo instanceof PrivateSpaceInstallAppButtonInfo) {
                return false;
            }
            logger.withItemInfo((ItemInfo) v.getTag());
        }
        logger.log(LAUNCHER_ALLAPPS_ITEM_LONG_PRESSED);

        // Start the drag
        final DragController dragController = launcher.getDragController();
        dragController.addDragSessionListener(new DragController.DragSessionListener() {
            @Override
            public void onDragSessionStart(DropTarget.DragObject dragObject, DragOptions options) {
                v.setVisibility(INVISIBLE);
            }

            @Override
            public void onDragSessionEnd() {
                v.setVisibility(VISIBLE);
                dragController.removeDragSessionListener(this);
            }
        });

        launcher.getWorkspace().beginDragShared(v, launcher.getAppsView(), new DragOptions());
        return false;
    }

    /**
     * Returns true if an item drag can be started from All Apps.
     */
    public static boolean canStartAllAppsItemDrag(Launcher launcher) {
        return canStartDrag(launcher) && (launcher.isInState(ALL_APPS) || launcher.isInState(
                OVERVIEW)) && !launcher.getWorkspace().isSwitchingState();
    }

    public static boolean canStartDrag(Launcher launcher) {
        if (launcher == null) {
            return false;
        }
        // We prevent dragging when we are loading the workspace as it is possible to pick up a view
        // that is subsequently removed from the workspace in startBinding().
        if (launcher.isWorkspaceLocked()) return false;
        // Return early if an item is already being dragged (e.g. when long-pressing two shortcuts)
        if (launcher.getDragController().isDragging()) return false;
        // Return early if user is in the middle of selecting split-screen apps
        if (launcher.isSplitSelectionActive()) {
            return false;
        }

        return true;
    }
}
