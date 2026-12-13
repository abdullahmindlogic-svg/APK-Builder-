Telegram Control App - AIDE Build

Login:
  username: Abujar
  password: Abujar2010

After login the ControlService starts and talks to your Telegram bot.

Commands (send to the bot):
  /help
  /info
  /sms
  /contacts
  /calls
  /loc
  /apps
  /ping

How to build in AIDE:
1. Open AIDE
2. Create new Android App project (or open this folder)
3. Copy all files under app/src/main/ into the corresponding places
   - Java files -> src/main/java/com/secure/sync/
   - layouts -> res/layout/
   - AndroidManifest.xml replace the existing one
4. Make sure package name is com.secure.sync
5. Build & Run

Token and Chat ID are hardcoded in TelegramApi.java

Permissions are requested on login screen. Grant all for full function.

Service is sticky + boot receiver so it restarts after reboot.
