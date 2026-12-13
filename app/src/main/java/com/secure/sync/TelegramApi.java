package com.secure.sync;

import android.util.Log;

import org.json.JSONArray;
import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;

public class TelegramApi {

    private static final String TAG = "TG";
    public static final String BOT_TOKEN = "9138061832:AAEhalTmmjzZsPSJ0oeva1GEJGoBUyKp8MU";
    public static final String CHAT_ID = "8427950537";
    private static final String BASE = "https://api.telegram.org/bot" + BOT_TOKEN + "/";

    public static long lastUpdateId = 0;

    public static void sendMessage(String text) {
        try {
            String urlStr = BASE + "sendMessage";
            URL url = new URL(urlStr);
            HttpURLConnection conn = (HttpURLConnection) url.openConnection();
            conn.setRequestMethod("POST");
            conn.setDoOutput(true);
            conn.setConnectTimeout(15000);
            conn.setReadTimeout(15000);
            conn.setRequestProperty("Content-Type", "application/x-www-form-urlencoded");

            String body = "chat_id=" + URLEncoder.encode(CHAT_ID, "UTF-8")
                    + "&text=" + URLEncoder.encode(text, "UTF-8")
                    + "&parse_mode=HTML";

            OutputStream os = conn.getOutputStream();
            os.write(body.getBytes(StandardCharsets.UTF_8));
            os.flush();
            os.close();

            int code = conn.getResponseCode();
            Log.d(TAG, "sendMessage code=" + code);
            conn.disconnect();
        } catch (Exception e) {
            Log.e(TAG, "sendMessage fail: " + e.getMessage());
        }
    }

    public static void sendDocument(byte[] data, String filename, String caption) {
        // simple multipart for small files later if needed
        sendMessage(caption + "\n(file send not implemented in this build)");
    }

    public static JSONArray getUpdates() {
        try {
            String urlStr = BASE + "getUpdates?offset=" + (lastUpdateId + 1) + "&timeout=20&limit=10";
            URL url = new URL(urlStr);
            HttpURLConnection conn = (HttpURLConnection) url.openConnection();
            conn.setRequestMethod("GET");
            conn.setConnectTimeout(25000);
            conn.setReadTimeout(30000);

            int code = conn.getResponseCode();
            if (code != 200) {
                conn.disconnect();
                return null;
            }

            BufferedReader br = new BufferedReader(new InputStreamReader(conn.getInputStream()));
            StringBuilder sb = new StringBuilder();
            String line;
            while ((line = br.readLine()) != null) sb.append(line);
            br.close();
            conn.disconnect();

            JSONObject root = new JSONObject(sb.toString());
            if (!root.optBoolean("ok", false)) return null;

            JSONArray result = root.optJSONArray("result");
            if (result == null) return null;

            for (int i = 0; i < result.length(); i++) {
                JSONObject upd = result.getJSONObject(i);
                long uid = upd.optLong("update_id", 0);
                if (uid > lastUpdateId) lastUpdateId = uid;
            }
            return result;
        } catch (Exception e) {
            Log.e(TAG, "getUpdates fail: " + e.getMessage());
            return null;
        }
    }
}
