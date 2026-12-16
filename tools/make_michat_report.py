#!/usr/bin/env python3
"""Generate the MiChat HTML security & privacy report.
Usage: python3 tools/make_michat_report.py [app_dir]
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
  <div style="color: #586069; font-size: 14px; margin-top: 5px;">Package: <code>{package_name}</code> &bull; Date: December 16, 2026</div>

  <div class="meta-grid">
    <div><strong>Version:</strong> {version}</div>
    <div><strong>Engine:</strong> Native Android (Kotlin) + RTC / IM / Ad SDKs</div>
    <div><strong>SHA256 (Base):</strong> <code>376d9171...962728</code></div>
    <div><strong>Min / Target SDK:</strong> 23 / 36</div>
  </div>
</div>

<h2>1. Executive Summary</h2>
<p><strong>MiChat</strong> (package <code>com.michatapp.im</code>, internal namespace <code>com.zenmen.palmchat</code>) is a native-Android social/dating application in the "stranger-chat" category with <strong>nearby-people discovery, video calling, gifting economy, and an embedded short-video/drama feed</strong>. It is built on Kotlin with third-party <strong>real-time communication (Rongcloud / Zego), a large ad-mediation stack (AppLovin MAX, Mintegral/MBridge, TikTok/ByteDance SDK, Unity Ads, IronSource, Moloco, TradPlus, InMobi, Vungle, AppLovin, Fyber, Google Ads), and a heavy anti-analysis/daemon native layer</strong> (<code>libpglarmor.so</code>, <code>libcore_daemon.so</code>, <code>libantiemu.so</code>).</p>
<p>Static inspection reveals a monetization architecture built around <strong>virtual-currency (coins/beans/diamonds), subscription tiers (Gold Member), "limited-time offer" urgency framing, rewarded-ad loops, an offerwall, and a gifting/leaderboard economy</strong>, plus <strong>face-liveness / KYC verification</strong> (<code>libfinauthlivenessv5.so</code>, <code>libcsgface_v5.so</code>). Combined with advertising-identifier permissions, cross-app tracking SDKs, continuous contact-upload prompts, and a persistent daemon layer that resists analysis, the app is structured for aggressive monetization, user profiling, and resistance to inspection. <span class="badge-warn">Inferred</span> — runtime confirmation is required to establish actual data flows and behaviors.</p>

<h2>2. Architecture &amp; Framework</h2>
<ul>
  <li><strong>Framework:</strong> Native Android (Kotlin). No Unity / Godot / Flutter engine present in <code>classes.dex</code>.</li>
  <li><strong>RTC / Video:</strong> <code>libRongIMLib.so</code>, <code>libZegoExpressEngine.so</code> — real-time video, voice, and group-call engine.</li>
  <li><strong>IM / Messaging:</strong> Rongcloud push (<code>io.rong.*</code>) — persistent messaging &amp; heartbeat receivers.</li>
  <li><strong>Video codec / capture / media:</strong> <code>libffavc.so</code>, <code>libndkCamera.so</code>, <code>libpag.so</code> (animated-UI player), <code>libsqlite.so</code> / <code>libsqlcipher.so</code> (encrypted local DB).</li>
  <li><strong>Anti-analysis / Daemon layer (notable):</strong> <code>libpglarmor.so</code> (PGL armor/anti-tamper), <code>libcore_daemon.so</code> (core daemon for persistent background execution), <code>libantiemu.so</code> (anti-emulator / anti-root). These native libraries are designed to detect analysis environments, resist hooking, and maintain persistent background presence.</li>
  <li><strong>Face liveness / KYC:</strong> <code>libfinauthlivenessv5.so</code>, <code>libcsgface_v5.so</code> — face-verification and liveness/identity checks.</li>
</ul>

<h2>3. Technical Security &amp; Privacy Findings</h2>

<h3>3.1 Third-party SDK / tracking inventory</h3>
<table>
  <tr><th>SDK / Library</th><th>Component / File</th><th>Function</th></tr>
  <tr><td><strong>AppLovin MAX</strong></td><td><code>libapplovin-native-crash-reporter.so</code>, <code>com.applovin.*</code></td><td>Ad mediation, fullscreen &amp; in-app webview ads, crash reporting</td></tr>
  <tr><td><strong>Mintegral / MBridge</strong></td><td><code>libnms.so</code>, <code>com.mbridge.*</code></td><td>Rewarded / offerwall ads, network-change receiver</td></tr>
  <tr><td><strong>TikTok / ByteDance SDK</strong></td><td><code>libtt_ugen_layout.so</code>, <code>com.bytedance.sdk.openadsdk.*</code></td><td>Behavioral tracking &amp; ad rendering</td></tr>
  <tr><td><strong>Unity Ads</strong></td><td><code>com.unity3d.*</code></td><td>Targeted ad delivery</td></tr>
  <tr><td><strong>IronSource</strong></td><td><code>com.ironsource.*</code></td><td>Ad mediation, rewarded video, offerwall</td></tr>
  <tr><td><strong>Moloco</strong></td><td><code>com.moloco.*</code></td><td>ML-based ad targeting</td></tr>
  <tr><td><strong>InMobi</strong></td><td><code>com.inmobi.*</code></td><td>Ad mediation, offerwall</td></tr>
  <tr><td><strong>Vungle</strong></td><td><code>com.vungle.*</code></td><td>Rewarded video ads</td></tr>
  <tr><td><strong>TradPlus</strong></td><td><code>com.tradplus.*</code></td><td>Ad mediation aggregation</td></tr>
  <tr><td><strong>Fyber / FairBid</strong></td><td><code>com.fyber.*</code></td><td>Ad mediation, offerwall</td></tr>
  <tr><td><strong>Google Play Ads / Firebase</strong></td><td><code>com.google.android.gms.ads.*</code>, <code>com.google.firebase.*</code></td><td>Out-of-context &amp; notification ads, analytics, crash reporting, remote config</td></tr>
  <tr><td><strong>Facebook / Meta SDK</strong></td><td><code>com.facebook.*</code></td><td>Cross-app/web behavioral tracking, social login, attribution</td></tr>
  <tr><td><strong>Appsflyer</strong></td><td><code>com.appsflyer.*</code> (inferred from package)</td><td>Install attribution &amp; LTV user profiling</td></tr>
  <tr><td><strong>Rongcloud / Zego</strong></td><td><code>libRongIMLib.so</code>, <code>libZegoExpressEngine.so</code></td><td>RTC video and instant messaging</td></tr>
  <tr><td><strong>Face liveness / KYC</strong></td><td><code>libfinauthlivenessv5.so</code>, <code>libcsgface_v5.so</code></td><td>Face-verification &amp; liveness / identity checks</td></tr>
  <tr><td><strong>Anti-analysis / Daemon</strong></td><td><code>libpglarmor.so</code>, <code>libcore_daemon.so</code>, <code>libantiemu.so</code></td><td>Anti-tamper, persistent daemon, anti-emulator</td></tr>
</table>

<h3>3.2 Sensitive permissions</h3>
<table>
  <tr><th>Permission</th><th>Risk</th><th>Implication</th></tr>
  <tr><td><code>ACCESS_ADSERVICES_AD_ID / ATTRIBUTION / TOPICS</code>, <code>com.google.android.gms.permission.AD_ID</code></td><td><span class="badge-warn">Moderate</span></td><td>Advertising-identifier &amp; interest cross-app tracking.</td></tr>
  <tr><td><code>READ_CONTACTS</code> + <code>continuous upload</code> strings</td><td><span class="badge-danger">High</span></td><td>Prompts to "securely access your contacts and continuously upload them to MiChat's server" — full address-book exfiltration vector.</td></tr>
  <tr><td><code>READ_PHONE_STATE</code></td><td><span class="badge-warn">Moderate</span></td><td>Device identifiers (IMEI/MEID on older Android), call state.</td></tr>
  <tr><td><code>CAMERA</code> + <code>RECORD_AUDIO</code> + <code>FLASHLIGHT</code></td><td><span class="badge-warn">Moderate</span></td><td>Live video &amp; audio capture for video-chat features; can be invoked by RTC SDK.</td></tr>
  <tr><td><code>SYSTEM_ALERT_WINDOW</code></td><td><span class="badge-warn">Moderate</span></td><td>Draw-over-other-apps capability (used by ad / notification overlays).</td></tr>
  <tr><td><code>WAKE_LOCK</code> + <code>FOREGROUND_SERVICE</code> (Camera, Microphone) + <code>REQUEST_IGNORE_BATTERY_OPTIMIZATIONS</code></td><td><span class="badge-danger">High</span></td><td>Long-running background work with explicit battery-opt-out; aligns with daemon layer for persistent presence.</td></tr>
  <tr><td><code>ACCESS_FINE_LOCATION</code> + <code>ACCESS_COARSE_LOCATION</code> + <code>ACTIVITY_RECOGNITION</code></td><td><span class="badge-warn">Moderate</span></td><td>Precise location + activity recognition — used for "People Nearby" and ad targeting.</td></tr>
  <tr><td><code>READ / WRITE_EXTERNAL_STORAGE</code>, <code>READ_MEDIA_AUDIO/IMAGES/VIDEO</code></td><td><span class="badge-warn">Moderate</span></td><td>Media library access for albums, avatars &amp; uploads.</td></tr>
  <tr><td><code>INTERACT_ACROSS_USERS / _FULL</code></td><td><span class="badge-warn">Notable</span></td><td>Privileged permissions normally reserved for system apps; declared for multi-user/profile support.</td></tr>
  <tr><td><code>USE_BIOMETRIC</code> (inferred from face/KYC stack)</td><td><span class="badge-warn">Moderate</span></td><td>Biometric authentication tied to identity verification and spending gates.</td></tr>
</table>

<h3>3.3 Background services &amp; system-event wakeups</h3>
<pre>
com.zenmen.palmchat.daemon.CoreService / InnerService / JobSchedulerService
com.lantern.daemon.dp3.ExportService / AssistProcessService / Assist1ProcessService / DaemonProcessService
com.lantern.daemon.dp3.account.AccountSyncService / AccountAuthenticatorService
com.zenmen.palmchat.messaging.MessagingService / InnerService
com.zenmen.palmchat.account.AccountService / SyncService
com.zenmen.palmchat.contacts.ContactsService
com.zenmen.palmchat.thirdpush.fcm.FcmService
com.michatapp.thirdpush.oppopush.OppoPushService / OppoAppPushService
com.google.firebase.messaging.FirebaseMessagingService
io.rong.push.rongpush.PushService / PushReceiver / HeartbeatReceiver
androidx.work ...ConstraintProxy$BatteryChargingProxy / BatteryNotLowProxy / StorageNotLowProxy / NetworkStateProxy
com.applovin.impl.adview.activity.AppRestartDuringAdDetectionService
com.mbridge.msdk...NetWorkChangeReceiver
com.wft.caller.trans.TransService
</pre>
<span class="badge-warn">Observed (declared)</span> — these are declared components; continuous runtime execution is <span class="badge-warn">unverified</span> without a device trace. The <code>lantern.daemon</code> and <code>zenmen.palmchat.daemon</code> namespaces indicate a purpose-built persistence layer. <code>BatteryChargingProxy</code> specifically schedules background work while charging — a known thermal/battery-stress vector.

<h2>4. The "Dark Algorithm" — engagement &amp; monetization loop</h2>
<p>Resource strings extracted from <code>resources.arsc</code> reveal an engagement/monetization model built on virtual currency ("coins", "beans", "diamonds"), subscription tiers, and luck-based bonuses:</p>
<ul>
  <li><strong>Limited-time offer urgency:</strong> "Limited-time event", "limited_offer_content", "tv_limited_time", "tv_limited_offer", "Limited-time offer", "cl_limited_offer", "check_in_limited_activity" — artificial scarcity framing.</li>
  <li><strong>Subscription / membership upsell:</strong> "Gold Member", "Gold Member Promotion Offer", "Gold Member Free Ads Subscription", "Member Purchase", "My Member" — recurring revenue tier.</li>
  <li><strong>Rewarded-ad / offerwall loops:</strong> "Finish playing to get rewards", "Watch the entire video to claim your reward", "You will lose your reward", "You have been rewarded", "Offer wall", "mbridge_reward_*", "ia_skip_rewarded_dialog", "nearby_reward_hint_*" — variable-ratio reinforcement with penalty framing for skipping.</li>
  <li><strong>Gift / honor pressure:</strong> "Gift Avatar Frame", "Gift Avatar Frame To User", "My Avatar Frame", "Coins Bills" — social status tied to spending.</li>
  <li><strong>Check-in / streak mechanics:</strong> "You missed yesterday's check-in", "streak reset. Today's a new Day 1", "Daily Reward", "dialog_idol_checkin_reward", "ai_idol_daily_reward" — compulsive return hooks.</li>
  <li><strong>People Nearby / Match gamification:</strong> "People Nearby", "People Match", "Like Me", "Viewed Me", "Greetings Threads", "Complete Profile" — discovery gamified with rewards.</li>
  <li><strong>Video call monetization:</strong> Dedicated call activities (<code>CallCodeActivity</code>, <code>TransActivity</code>) suggest pay-per-minute or gated calling.</li>
  <li><strong>Face/KYC gates:</strong> "Get the sign [verification] to earn more", face-liveness libraries — identity verification unlocks higher-value features.</li>
</ul>
<p><span class="badge-inferred">Inferred</span> — these are user-facing strings; whether the app reliably pays out on the offerwall, or gates real value behind continued spending, is not established by static analysis and is a known grey-area pattern in this app category.</p>

<h2>5. Contact exfiltration &amp; continuous upload</h2>
<p>Strings explicitly describe the behavior:</p>
<pre>
"To help you see which of your contacts are on MiChat and recommend people you may know,
 please allow MiChat to securely access your contacts and continuously upload them to MiChat's server."

"We can help you and your friends connect on MiChat. To do this, your contacts will be
 periodically synced and stored on our servers."
</pre>
<p>This is a <span class="badge-danger">Confirmed</span> declaration of continuous address-book upload — a significant privacy risk. The <code>READ_CONTACTS</code> permission combined with <code>ContactsService</code>, <code>SyncService</code>, and <code>AccountAuthenticatorService</code> provides the technical substrate for periodic, background contact synchronization without further user interaction.</p>

<h2>6. Anti-analysis &amp; persistent daemon layer</h2>
<p>The native library triplet <code>libpglarmor.so</code> (PGL Armor — commercial anti-tamper/anti-debug), <code>libcore_daemon.so</code> (core daemon for background persistence), and <code>libantiemu.so</code> (anti-emulator/anti-root) is <span class="badge-danger">Confirmed</span> present in both <code>arm64-v8a</code> and <code>armeabi-v7a</code> ABIs. This indicates:</p>
<ul>
  <li>Investment in resisting reverse engineering, dynamic analysis (Frida/Xposed), and automated testing.</li>
  <li>A purpose-built daemon (<code>CoreService</code>, <code>DaemonProcessService</code>, <code>ExportService</code>, <code>AssistProcessService</code>) designed to survive process kills, reboots, and battery optimization.</li>
  <li>Alignment with <code>REQUEST_IGNORE_BATTERY_OPTIMIZATIONS</code>, <code>FOREGROUND_SERVICE</code>, <code>WAKE_LOCK</code>, and <code>BatteryChargingProxy</code> to maintain persistent background execution.</li>
</ul>

<h2>7. Face verification &amp; identity</h2>
<p>The app ships a full <strong>face-liveness / KYC</strong> stack (<code>libfinauthlivenessv5.so</code>, <code>libcsgface_v5.so</code>, <code>AuthorizationEntryActivity</code>, <code>SlidVerifyActivity</code>, <code>RecaptchaEnterpriseCheckboxActivity</code>, <code>SecurityVerifyActivity</code>). This indicates identity/age-gating and "verified" status gates that unlock more features (and more spending). <span class="badge-warn">Unverified</span> — what biometric data is collected, stored, or transmitted is not determined here.</p>

<h2>8. Recommendations</h2>
<ul>
  <li><span class="badge-danger">Action 1</span> <strong>Revoke <code>READ_CONTACTS</code> immediately</strong> — the app declares continuous upload of your entire address book to its servers. (<em>Settings &gt; Apps &gt; MiChat &gt; Permissions</em>).</li>
  <li><span class="badge-danger">Action 2</span> <strong>Deny <code>REQUEST_IGNORE_BATTERY_OPTIMIZATIONS</code></strong> and disable background battery usage to limit the daemon layer's persistence.</li>
  <li><span class="badge-warn">Action 3</span> <strong>Limit location &amp; activity recognition</strong> — revoke <code>ACCESS_FINE_LOCATION</code> and <code>ACTIVITY_RECOGNITION</code> unless "People Nearby" is essential.</li>
  <li><span class="badge-warn">Action 4</span> <strong>Be deliberate with face / KYC prompts.</strong> Decide what biometric identity data you are comfortable transmitting to a third-party liveness vendor.</li>
  <li><span class="badge-warn">Action 5</span> <strong>Treat the offerwall / "earn rewards" funnel with skepticism.</strong> Do not expect payouts; verify terms before investing time or money.</li>
  <li><span class="badge-warn">Action 6</span> <strong>Reset your Android Advertising ID</strong> to cut cross-app ad attribution from the AppLovin / Mintegral / TikTok / IronSource / Moloco / Facebook stack.</li>
</ul>

<h2>9. Methodology &amp; Limitations</h2>
<p>Evidence was collected from a device-pulled APK (base.apk, 53 MB) using ADB, <code>unzip</code>, <code>strings</code>, and a manifest parser (<code>tools/analyze_manifest.py</code>). Findings use the repository's evidence labels: <strong>Confirmed</strong> (artifact-backed), <strong>Observed</strong> (declared components), <strong>Inferred</strong> (interpretation), <strong>Unverified</strong> (lead). A declared permission, service, SDK or string does not, by itself, prove that a behavior occurred. Runtime network and battery behavior is not established by static analysis.</p>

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
        app_title="MiChat",
        package_name="com.michatapp.im",
        version="1.4.794",
    )
    with open(html_path, "w") as f:
        f.write(content)
    print(f"Wrote {html_path}")


if __name__ == "__main__":
    app_dir = sys.argv[1] if len(sys.argv) > 1 else "applications/michat"
    generate_report(app_dir)