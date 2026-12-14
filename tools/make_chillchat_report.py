#!/usr/bin/env python3
"""Generate the ChillChat HTML security & privacy report.
Usage: python3 tools/make_chillchat_report.py [app_dir]
"""
import sys
import os

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{app_title} — Security &amp; Privacy Analysis Report</title>
<style>
  body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; line-height: 1.6; color: #333; max-width: 900px; margin: 0 auto; padding: 40px 20px; background: #fdfdfd; }}
  h1 {{ font-size: 28px; border-bottom: 2px solid #eaeaea; padding-bottom: 10px; color: #111; margin-top: 40px; }}
  h2 {{ font-size: 20px; color: #222; margin-top: 30px; border-left: 4px solid #0366d6; padding-left: 10px; }}
  h3 {{ font-size: 16px; color: #444; }}
  .header-box {{ background: #f6f8fa; border: 1px solid #e14d4d33; border-radius: 8px; padding: 24px; margin-bottom: 30px; text-align: center; }}
  .header-box h1 {{ margin: 0 0 10px 0; border: none; color: #d73a49; }}
  .meta-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; text-align: left; margin-top: 20px; font-size: 14px; background: #fff; padding: 15px; border-radius: 6px; border: 1px solid #eaeaea; }}
  table {{ width: 100%; border-collapse: collapse; margin: 20px 0; font-size: 14px; background: #fff; }}
  th, td {{ border: 1px solid #e1e4e8; padding: 10px 14px; text-align: left; }}
  th {{ background: #f6f8fa; font-weight: 600; }}
  code, pre {{ font-family: SFMono-Regular, Consolas, "Liberation Mono", Menlo, monospace; font-size: 13px; background: #f6f8fa; border-radius: 4px; }}
  code {{ padding: 2px 6px; color: #e36209; }}
  pre {{ padding: 16px; overflow-x: auto; line-height: 1.45; border: 1px solid #e1e4e8; }}
  ul {{ padding-left: 20px; }}
  li {{ margin-bottom: 8px; }}
  .badge-danger {{ background: #d73a49; color: white; padding: 3px 8px; border-radius: 12px; font-size: 12px; font-weight: 600; }}
  .badge-warn {{ background: #f66a0a; color: white; padding: 3px 8px; border-radius: 12px; font-size: 12px; font-weight: 600; }}
  .badge-inferred {{ background: #6a48d4; color: white; padding: 3px 8px; border-radius: 12px; font-size: 12px; font-weight: 600; }}
  .badge-ok {{ background: #28a745; color: white; padding: 3px 8px; border-radius: 12px; font-size: 12px; font-weight: 600; }}
  .footer {{ margin-top: 50px; font-size: 12px; color: #6a737d; text-align: center; border-top: 1px solid #eaeaea; padding-top: 20px; }}
</style>
</head>
<body>

<div class="header-box">
  <h1>Security &amp; Privacy Analysis Report</h1>
  <div style="font-size: 18px; font-weight: 600; color: #24292e;">{app_title}</div>
  <div style="color: #586069; font-size: 14px; margin-top: 5px;">Package: <code>{package_name}</code> &bull; Date: December 15, 2026</div>

  <div class="meta-grid">
    <div><strong>Version:</strong> {version}</div>
    <div><strong>Engine:</strong> Native Android (Kotlin) + RTC / IM SDKs</div>
    <div><strong>SHA256 (Base):</strong> <code>29485fcc...64724f</code></div>
    <div><strong>SHA256 (Arm64):</strong> <code>f2159a32...980fe</code></div>
  </div>
</div>

<h2>1. Executive Summary</h2>
<p><strong>ChillChat</strong> (package <code>com.bite.chillchat</code>) is a native-Android social / video-chatting application in the "Chamet"-style category (the internal classes are namespaced <code>com.oversea.chillchat</code> and expose <code>ChametRank*</code> gift/ranking UI). It is not a game engine build: it is built on Kotlin with third-party <strong>real-time video (Zego), instant-messaging (Rongcloud), and a large ad-mediation / offerwall / attribution stack</strong> (AppLovin MAX, Mintegral/MBridge, Appsflyer, Google Play Billing). </p>
<p>Static inspection reveals a monetization architecture built around <strong>virtual-currency gifting, "Big Win" luck-based bonuses, an offerwall ("Top Offers"), and a withdrawal WebView</strong>, plus <strong>face-liveness / KYC verification</strong>. Combined with ad-identifier permissions and multiple cross-app tracking SDKs, the app is well-suited to aggressive monetization and user profiling. <span class="badge-warn">Inferred</span> — none of these behaviors are proven by static analysis alone; runtime confirmation is required.</p>

<h2>2. Architecture &amp; Framework</h2>
<ul>
  <li><strong>Framework:</strong> Native Android (Kotlin). No Unity / Godot / Flutter engine present in <code>classes.dex</code>.</li>
  <li><strong>RTC / Video:</strong> <code>libZegoExpressEngine.so</code> — real-time video &amp; group-call engine (single live, room PK, party rooms).</li>
  <li><strong>IM / Messaging:</strong> <code>libRongIMLib.so</code> + Rongcloud push (<code>io.rong.*</code>) — persistent messaging &amp; heart-beat receivers.</li>
  <li><strong>Video codec / capture:</strong> <code>libffavc.so</code>, <code>libndkCamera.so</code>, <code>libpag.so</code> (animated-UI player), <code>libsqlite.so</code> / <code>libWCDB.so</code> (local data).</li>
</ul>

<h2>3. Technical Security &amp; Privacy Findings</h2>

<h3>3.1 Third-party SDK / tracking inventory</h3>
<table>
  <tr><th>SDK / Library</th><th>Component / File</th><th>Function</th></tr>
  <tr><td><strong>AppLovin MAX</strong></td><td><code>com.applovin.*</code></td><td>Ad mediation, fullscreen &amp; in-app webview ads, crash reporting</td></tr>
  <tr><td><strong>Mintegral / MBridge</strong></td><td><code>com.mbridge.*</code></td><td>Rewarded / offerwall ads, network-change receiver</td></tr>
  <tr><td><strong>Appsflyer</strong></td><td><code>com.appsflyer.SingleInstallBroadcastReceiver</code></td><td>Install attribution &amp; LTV user profiling</td></tr>
  <tr><td><strong>Google Play Ads</strong></td><td><code>com.google.android.gms.ads.*</code></td><td>Out-of-context &amp; notification ads</td></tr>
  <tr><td><strong>EasyAds / "Top Offers" offerwall</strong></td><td><code>com.hkjustar.easyads.*</code></td><td>Task-reward offerwall with "earn" framing and withdrawal path</td></tr>
  <tr><td><strong>Google Play Billing</strong></td><td><code>com.android.vending.BILLING</code></td><td>In-app purchases / virtual-currency top-up</td></tr>
  <tr><td><strong>Firebase</strong></td><td><code>com.google.firebase.*</code>, <code>libcrash_dump.so</code></td><td>Push, analytics, install telemetry, crash reporting</td></tr>
  <tr><td><strong>Face liveness / KYC</strong></td><td><code>com.face.lv5.*</code>, <code>libfinauthlivenessv5.so</code>, <code>libcsgface_v5.so</code></td><td>Face-verification &amp; liveness / identity checks</td></tr>
  <tr><td><strong>Zego / Rongcloud</strong></td><td><code>libZegoExpressEngine.so</code>, <code>libRongIMLib.so</code></td><td>RTC video and instant messaging</td></tr>
</table>

<h3>3.2 Sensitive permissions</h3>
<table>
  <tr><th>Permission</th><th>Risk</th><th>Implication</th></tr>
  <tr><td><code>ACCESS_ADSERVICES_AD_ID / ATTRIBUTION / TOPICS</code>, <code>com.google.android.gms.permission.AD_ID</code></td><td><span class="badge-warn">Moderate</span></td><td>Advertising-identifier &amp; interest cross-app tracking.</td></tr>
  <tr><td><code>READ_CLIPBOARD</code></td><td><span class="badge-danger">High</span></td><td>Clipboard reads can leak codes, tokens and text outside the app context.</td></tr>
  <tr><td><code>READ_PRIVILEGED_PHONE_STATE</code></td><td><span class="badge-warn">Notable</span></td><td>Privileged permission normally reserved for system apps; declared for carrier/SIM state access.</td></tr>
  <tr><td><code>CAMERA</code> + <code>RECORD_AUDIO</code> + <code>FLASHLIGHT</code></td><td><span class="badge-warn">Moderate</span></td><td>Live video &amp; audio capture for the video-chat features.</td></tr>
  <tr><td><code>SYSTEM_ALERT_WINDOW</code></td><td><span class="badge-warn">Moderate</span></td><td>Draw-over-other-apps capability (used by ad / notification overlays).</td></tr>
  <tr><td><code>WAKE_LOCK</code> + <code>FOREGROUND_SERVICE</code></td><td><span class="badge-warn">Moderate</span></td><td>Long-running background work; battery impact when active.</td></tr>
  <tr><td><code>ACCESS_COARSE_LOCATION</code></td><td><span class="badge-warn">Low–Moderate</span></td><td>Coarse location (city-level) — often used for ad targeting / room matching.</td></tr>
  <tr><td><code>READ / WRITE_EXTERNAL_STORAGE</code>, <code>READ_MEDIA_AUDIO</code></td><td><span class="badge-warn">Moderate</span></td><td>Media library access for albums, avatars &amp; uploads.</td></tr>
</table>

<h3>3.3 Background services &amp; system-event wakeups</h3>
<pre>
MyFirebaseMessagingService / MyFcmTokenService   -> cloud push &amp; token refresh
io.rong.imlib.HeartbeatReceiver                  -> IM keep-alive (periodic wakes)
io.rong.push.rongpush.PushService / PushReceiver -> Rongcloud push
com.google.firebase.iid...DirectBootReceiver     -> boots before user unlock
androidx.work ...ConstraintProxy$BatteryChargingProxy / BatteryNotLowProxy
                                                 -> schedules background work tied to battery state
com.applovin.impl.sdk.utils.AppKilledService     -> app-lifecycle / ad state tracking
com.mbridge.msdk...NetWorkChangeReceiver          -> re-fetches ads on network change
</pre>
<span class="badge-warn">Observed (declared)</span> — these are declared components; continuous runtime execution is <span class="badge-warn">unverified</span> without a device trace.</p>

<h2>4. The "Dark Algorithm" — engagement &amp; monetization loop</h2>
<p>Resource strings extracted from <code>resources.arsc</code> reveal an engagement / monetization model built on virtual currency ("diamonds" / "beans") and luck-based bonuses:</p>
<ul>
  <li><strong>Big Win luck bonuses:</strong> "Big Win Envelope", "Big Win Red Envelope", "Lucky Wheel", "Lucky 28", "Lucky Box", "Top Race", "ChillChat Race", "Apple Master Big Win" — variable-ratio reward framing ("Play Now to win big", "Be the next!").</li>
  <li><strong>Gift / honor pressure:</strong> "Be the first to send the No.1 top gift", "Gift Earning", "Gift Earnings", "Gift Contribution Wall", "Gift Honor Wall" — social status tied to spending.</li>
  <li><strong>Offerwall cash-in:</strong> "Complete offers to win more rewards", "Get [diamond] %d immediately!", "Top Offers", plus a <code>WithDrawWebView</code> — an offerwall-to-withdrawal funnel ("Helping keep our App free!").</li>
  <li><strong>Call monetization:</strong> "You would earn %ds beans on this call", "Free Call for %ss", "%s [diamond] /min" — pay-per-minute video calls with free-trial hooks.</li>
</ul>
<p><span class="badge-inferred">Inferred</span> — these are user-facing strings; whether the app reliably pays out on the offerwall, or gates real value behind continued spending, is not established by static analysis and is a known grey-area pattern in this app category.</p>

<h2>5. Face verification &amp; identity</h2>
<p>The app ships a full <strong>face-liveness / KYC</strong> stack (<code>com.face.lv5</code>, <code>libfinauthlivenessv5.so</code>, <code>FaceVerificationPageActivity</code>, NFC detect, "Get the sign [verification] to earn more"). This indicates identity / age-gating and "verified" status gates that unlock more features (and more spending). <span class="badge-warn">Unverified</span> — what biometric data is collected, stored, or transmitted is not determined here.</p>

<h2>6. Recommendations</h2>
<ul>
  <li><span class="badge-danger">Action 1</span> <strong>Treat the offerwall / "earn real money" funnel with skepticism.</strong> Do not expect payouts; verify terms before investing time or money.</li>
  <li><span class="badge-warn">Action 2</span> <strong>Limit permissions:</strong> revoke location, storage and clipboard access if the core video-chat use does not require them (<em>Settings &gt; Apps &gt; ChillChat &gt; Permissions</em>).</li>
  <li><span class="badge-warn">Action 3</span> <strong>Be deliberate with face / KYC prompts.</strong> Decide what identity data you are comfortable transmitting to a third-party liveness vendor.</li>
  <li><span class="badge-warn">Action 4</span> <strong>Reset your Android Advertising ID</strong> if you want to cut cross-app ad attribution from the AppLovin / Mintegral / Appsflyer stack.</li>
</ul>

<h2>7. Methodology &amp; Limitations</h2>
<p>Evidence was collected from a device-pulled APK split set (base + arm64 + xxhdpi) using ADB, <code>unzip</code>, <code>strings</code>, and a manifest parser. Findings use the repository's evidence labels: <strong>Confirmed</strong> (artifact-backed), <strong>Observed</strong> (declared components), <strong>Inferred</strong> (interpretation), <strong>Unverified</strong> (lead). A declared permission, service, SDK or string does not, by itself, prove that a behavior occurred. Runtime network and battery behavior is not established by static analysis.</p>

<div class="footer">
  Reverse Engineering Reports Project &bull; Generated automatically via protocol analysis &bull; Licensed under MIT
</div>

</body>
</html>
"""


def generate_report(app_dir):
    os.makedirs(app_dir, exist_ok=True)
    html_path = os.path.join(app_dir, "report.html")
    content = HTML_TEMPLATE.format(
        app_title="ChillChat",
        package_name="com.bite.chillchat",
        version="1.1.3",
    )
    with open(html_path, "w") as f:
        f.write(content)
    print(f"Wrote {html_path}")


if __name__ == "__main__":
    app_dir = sys.argv[1] if len(sys.argv) > 1 else "applications/chillchat"
    generate_report(app_dir)
