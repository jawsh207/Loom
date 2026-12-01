/*
 * Copyright (C) 2026 The Folio Authors
 * SPDX-License-Identifier: Apache-2.0
 */
package com.android.launcher3.folio

import android.content.ClipData
import android.content.ClipboardManager
import android.os.Bundle
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.selection.SelectionContainer
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import com.android.launcher3.R
import com.android.launcher3.folio.feed.FeedTheme

/**
 * Temporary: Home settings › Long-press log. Shows [LongPressLog] so it can be copied after a
 * long press on an icon fails, with a Copy button for pasting it elsewhere.
 */
class LongPressLogActivity : ComponentActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)
        setContent { FeedTheme { Screen() } }
    }

    @OptIn(ExperimentalMaterial3Api::class)
    @Composable
    private fun Screen() {
        val context = LocalContext.current
        var text by remember { mutableStateOf(LongPressLog.dump()) }
        Scaffold(
            topBar = {
                TopAppBar(
                    title = { Text(stringResource(R.string.folio_long_press_log_title)) },
                    navigationIcon = {
                        IconButton(::finish) {
                            Icon(Icons.AutoMirrored.Filled.ArrowBack, stringResource(R.string.feed_back))
                        }
                    },
                )
            },
        ) { padding ->
            Column(
                Modifier.padding(padding).fillMaxSize().verticalScroll(rememberScrollState())
                    .padding(16.dp),
            ) {
                Row {
                    TextButton({ text = LongPressLog.dump() }) {
                        Text(stringResource(R.string.folio_long_press_log_refresh))
                    }
                    TextButton({
                        val clipboard = getSystemService(ClipboardManager::class.java)
                        clipboard.setPrimaryClip(ClipData.newPlainText("Loom long-press log", text))
                        Toast.makeText(context, R.string.folio_long_press_log_copied,
                            Toast.LENGTH_SHORT).show()
                    }) {
                        Text(stringResource(R.string.folio_long_press_log_copy))
                    }
                    TextButton({
                        LongPressLog.clear()
                        text = LongPressLog.dump()
                    }) {
                        Text(stringResource(R.string.folio_long_press_log_clear))
                    }
                }
                SelectionContainer {
                    Text(
                        text.ifEmpty { stringResource(R.string.folio_long_press_log_empty) },
                        fontFamily = FontFamily.Monospace,
                        style = MaterialTheme.typography.bodySmall,
                    )
                }
            }
        }
    }
}
