#!/usr/bin/env python3
"""Generate the Dico (org.dico.dream.android) HTML security & privacy report.
Usage: python3 tools/make_dico_report.py [app_dir]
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
  <div style="font-size: 18px; font-weight: 600; color: #24292e;">{app_title} (org.dico.dream.android)</div>
  <div style="color: #586069; font-size: 14px; margin-top: 5px;">Package: <code>org.dico.dream.android</code> &bull; Date: December 16, 2026</div>

  <div class="meta-grid">
    <div><strong>Version:</strong> 2.2.4 (versionCode 62)</div>
    <div><strong>Min / Target SDK:</strong> 24 / 36</div>
    <div><strong>Engine:</strong> Flutter (Dart) + Agora RTC + Alibaba Cloud RTC + DT-Face (Toyger)</div>
    <div><strong>SHA256 (Base):</strong> <code>PLACEHOLDER_BASE</code></div>
    <div><strong>SHA256 (Arm64):</strong> <code>PLACEHOLDER_ARM64</code></div>
    <div><strong>SHA256 (xxhdpi):</strong> <code>PLACEHOLDER_XXHDPI</code></div>
  </div>
</div>

<h2>1. Executive Summary</h2>
<p><strong>Dico</strong> (package <code>org.dico.dream.android</code>, main activity <code>com.example.flutter_dico.MainActivity</code>) is a <strong>Flutter-based live-streaming / social-dating application</strong> built around real-time video calling, live rooms, instant messaging, and a virtual-gift/diamond monetization economy. It uses a dual real-time-media stack — <strong>Agora RTC</strong> (with video-effects and background-segmentation native libraries) and <strong>Alibaba Cloud RTC</strong> (<code>libartemis.so</code>, <code>libquicclient-jni.so</code>) — plus an <strong>Alipay Zoloz / Toyger (DT-Face)</strong> liveness-detection SDK (<code>com.alipay.zoloz.toyger</code>, <code>com.dtf.face.ui.*</code>) for face-verification and <code>com.alipay.deviceid</code> token capture. Messaging is provided by the <strong>NetEase NIM (NiuNiu IM)</strong> SDK (<code>com.netease.nimlib.*</code>, 8,946 string references) for private chat, team channels, and push.</p>
<p>Static inspection reveals a <strong>large ad/attribution/analytics SDK stack (Facebook SDK, AdMob, AppsFlyer, CleverTap, Amplitude, Sentry)</strong>, a <strong>gift/diamond/virtual-currency economy with recharge and withdrawal mechanics</strong>, persistent <strong>foreground services, battery-charging-aware wake proxies, and boot-time recovery</strong>, and an unusually high native-library footprint (a 117 MB arm64 split). <span class="badge-inferred">Inferred</span> — runtime confirmation is required to establish actual data exfiltration, monetization payouts, and battery impact.</p>

<h2>2. Architecture &amp; Framework</h2>
<ul>
  <li><strong>Framework:</strong> <strong>Flutter (Dart)</strong> — <code>libflutter.so</code>, <code>libdartjni.so</code>, <code>libapp.so</code> (Dart bytecode in AOT .so), <code>flutter_assets/</code> (fonts, JSON assets, lottie icons).</li>
  <li><strong>Media / RTC:</strong> <strong>Agora</strong> (<code>libagora-rtc-sdk.so</code> 28 MB, <code>libagora-ffmpeg.so</code>, <code>libagora-soundtouch.so</code>, <code>libagora_clear_vision_extension.so</code> video effects, <code>libagora_segmentation_extension.so</code> background segmentation) and <strong>Alibaba Cloud RTC</strong> (<code>libartemis.so</code>, <code>libquicclient-jni.so</code>, <code>libvideo_dec.so</code>/<code>libvideo_enc.so</code>, <code>libne_audio.so</code> Netease audio) — dual real-time-media stacks.</li>
  <li><strong>Liveness / Face Verification:</strong> <strong>DT-Face / Alipay Zoloz Toyger</strong> (<code>com.alipay.zoloz.toyger</code>, <code>libtoyger.so</code>, <code>libfacedevice.so</code>, <code>com.dtf.face.ui.*</code> activities) — face liveness / identity verification plus <code>com.alipay.deviceid</code> device-token capture; <strong>NetEase</strong> auth signing (<code>libsigner.so</code>). <code>libzkfv_tj.so</code>, <code>libfuai.so</code>, <code>libCNamaSDK.so</code> indicate additional on-device identity/face-SDKs.</li>
  <li><strong>IM / Chat:</strong> <strong>NetEase NIM (NiuNiu IM)</strong> — <code>com.netease.nimlib.*</code> (<code>NimService</code>, <code>NimServiceV2</code>, <code>FCMTokenService</code>, <code>QChat*</code> chatroom classes) for 1:1, team/channel, and AI-stream chat; FCM push tokens.</li>
  <li><strong>Payment / Monetization:</strong> <strong>Google Play Billing</strong> (<code>com.android.billingclient.api.ProxyBillingActivity</code>) + <strong>Alipay/Alipay objects</strong> (<code>gw.alipayobjects.com</code>, <code>render.alipay.com</code>) — cross-market virtual-currency (diamond/coin) recharge; <strong>gift economy</strong> during live streams.</li>
</ul>

<h2>3. Technical Security &amp; Privacy Findings</h2>

<h3>3.1 Third-party SDK / tracking inventory <span class="badge-ok">Confirmed</span></h3>
<p>Component declarations in the decoded manifest and string evidence in <code>base.apk</code> confirm the following SDKs are bundled. A bundled SDK does not, by itself, prove that every feature is active or that data is transmitted.</p>
<table>
  <tr><th>SDK / Library</th><th>Component / File</th><th>Function</th></tr>
  <tr><td><strong>NetEase NIM (IM)</strong></td><td><code>com.netease.nimlib.*</code>, <code>NimService</code>/<code>NimServiceV2</code>, <code>FCMTokenService</code></td><td>1:1, team/channel chat, AI-stream chat, push delivery (8,946 refs)</td></tr>
  <tr><td><strong>Facebook / Meta SDK</strong></td><td><code>com.facebook.*</code>, <code>FacebookActivity</code>, <code>CustomTabActivity</code></td><td>Cross-app behavioral tracking, ad audience network, login (2,000 refs)</td></tr>
  <tr><td><strong>Agora / Alibaba Cloud RTC</strong></td><td><code>libagora-rtc-sdk.so</code>, <code>libartemis.so</code>, <code>libquicclient-jni.so</code></td><td>Real-time audio/video, live rooms, call signaling</td></tr>
  <tr><td><strong>Alipay Zoloz Toyger (DT-Face) / Alipay device-id</strong></td><td><code>com.alipay.zoloz.toyger</code>, <code>libtoyger.so</code>, <code>libfacedevice.so</code>, <code>com.dtf.face.ui.*</code>, <code>com.alipay.deviceid</code></td><td>Face liveness / identity verification + device-token capture</td></tr>
  <tr><td><strong>AppsFlyer / Amplitude / CleverTap</strong></td><td><code>com.appsflyer.*</code>, <code>com.amplitude.*</code>, <code>com.clevertap.*</code></td><td>Install attribution, behavioral analytics, segmentation</td></tr>
  <tr><td><strong>Google AdMob / Analytics / Firebase</strong></td><td><code>com.google.android.gms.ads.*</code>, <code>FirebaseMessagingService</code>, <code>AppMeasurementService</code></td><td>Ad delivery, push, full behavioral telemetry</td></tr>
  <tr><td><strong>Sentry</strong></td><td><code>libsentry*.so</code></td><td>Error / crash telemetry</td></tr>
</table>

<h3>3.2 Sensitive permissions <span class="badge-ok">Confirmed (declared)</span></h3>
<table>
  <tr><th>Permission</th><th>Risk</th><th>Implication</th></tr>
  <tr><td><code>ACCESS_ADSERVICES_AD_ID / ATTRIBUTION</code> + <code>com.google.android.gms.permission.AD_ID</code></td><td><span class="badge-warn">Moderate</span></td><td>Advertising-identifier &amp; interest cross-app tracking / attribution.</td></tr>
  <tr><td><code>CAMERA</code> + <code>RECORD_AUDIO</code> + <code>FOREGROUND_SERVICE</code> + <code>SYSTEM_ALERT_WINDOW</code> + <code>SYSTEM_OVERLAY_WINDOW</code></td><td><span class="badge-danger">High</span></td><td>Live media capture for calls/live rooms, kept active via foreground services; overlay UI on top of other apps.</td></tr>
  <tr><td><code>READ_PHONE_STATE</code> + <code>RECEIVE_BOOT_COMPLETED</code> + <code>WAKE_LOCK</code></td><td><span class="badge-warn">Moderate–High</span></td><td>Device identifiers, call-state, auto-restart on boot, persistent background presence.</td></tr>
  <tr><td><code>BLUETOOTH</code> + <code>BLUETOOTH_SCAN</code> + <code>BLUETOOTH_CONNECT</code></td><td><span class="badge-warn">Moderate</span></td><td>Bluetooth device enumeration / nearby-device scan — possible proximity discovery or headset calling.</td></tr>
  <tr><td><code>READ_EXTERNAL_STORAGE</code> + <code>WRITE_EXTERNAL_STORAGE</code></td><td><span class="badge-warn">Low–Moderate</span></td><td>Media read/write for avatar/video upload.</td></tr>
  <tr><td><code>FLASHLIGHT</code> + <code>MODIFY_AUDIO_SETTINGS</code></td><td><span class="badge-warn">Low</span></td><td>Camera flash + audio control for live video.</td></tr>
</table>

<h3>3.3 Background services &amp; system-event wakeups <span class="badge-warn">Confirmed (declared)</span></h3>
<pre>
com.netease.nimlib.service.NimService / NimServiceV2       (IM presence &amp; reconnect)
com.netease.nimlib.mixpush.fcm.FCMTokenService             (FCM push token)
io.flutter.plugins.firebase.messaging.FlutterFirebaseMessagingBackgroundService
androidx.work.impl.background.systemalarm.ConstraintProxy$BatteryChargingProxy
androidx.work.impl.background.systemalarm.ConstraintProxy$BatteryNotLowProxy
androidx.work.impl.background.systemalarm.ConstraintProxy$NetworkStateProxy
com.bbflight.background_downloader.NotificationReceiver    (background download)
androidx.work.impl.foreground.SystemForegroundService
</pre>
<span class="badge-inferred">Inferred</span> — <code>NimService</code>/<code>NimServiceV2</code> + <code>FCMTokenService</code> + <code>BatteryChargingProxy</code> + typed <code>FOREGROUND_SERVICE</code> + <code>RECEIVE_BOOT_COMPLETED</code> indicate a purpose-built persistence layer for IM presence, push delivery, and incoming live-room/call availability. Continuous runtime execution is <span class="badge-warn">Unverified</span> without a device trace.

<h2>4. The "Dark Algorithm" — engagement &amp; monetization loop</h2>
<p>Resource strings, Flutter asset names, and endpoint identifiers reveal a live-streaming monetization model built on <strong>virtual gifts, diamonds/coins, recharge funnels, and live-room follow/like loops</strong>:</p>
<ul>
  <li><strong>Virtual-gift / diamond economy:</strong> <code>dico_match.json</code>, <code>match_button.json</code>, <code>video_icon.json</code> lottie assets + gift/reward strings; cross-market recharge via Google Play Billing + Alipay.</li>
  <li><strong>Follow / like / live-room loops:</strong> <code>chat_follow</code>/<code>chat_unfollow</code> assets, <code>EVENT_LIKE_VIEW_DID_PRESENT_FALLBACK</code>, <code>EXTRA_LIKE_COUNT</code> — social-status + engagement hooks tied to spending.</li>
  <li><strong>AI-stream engagement:</strong> <code>NIM_MESSAGE_AI_STREAM_STATUS_UPDATED</code> — AI-driven live content to retain users between human host interactions.</li>
  <li><strong>Live-room channel management:</strong> <code>QChatCreateChannelCategoryParam</code>, <code>QChatChannelBlackWhiteOperateTypeMap</code>, <code>QChatChannelMuteMemberByPageParam</code> — host-moderated paid/vip channels.</li>
</ul>
<p><span class="badge-inferred">Inferred</span> — these are asset names, SDK event identifiers, and endpoint references; whether the app reliably pays out streamers, or gates real value behind continued gifting, is not established by static analysis and is a known grey-area pattern in "live-streaming / dating" apps.</p>

<h2>5. Recommendations</h2>
<ul>
  <li><span class="badge-danger">Action 1</span> <strong>Revoke <code>CAMERA</code>, <code>RECORD_AUDIO</code>, and <code>READ_PHONE_STATE</code></strong> when not actively using live rooms; the foreground-service variants can keep capture pathways alive in background.</li>
  <li><span class="badge-danger">Action 2</span> <strong>Revoke <code>SYSTEM_ALERT_WINDOW</code> / <code>SYSTEM_OVERLAY_WINDOW</code></strong> — these allow the app to draw over other apps, a common vector for ad overlays and permission phishing.</li>
  <li><span class="badge-warn">Action 3</span> <strong>Disable "Allow background usage" / battery-optimization exemption</strong> for Dico to limit the NIM keep-alive + boot-recovery layer's persistence.</li>
  <li><span class="badge-warn">Action 4</span> <strong>Treat the gift/diamond/recharge funnel with skepticism.</strong> Do not expect refunds or reliable payouts; verify terms before topping up.</li>
  <li><span class="badge-warn">Action 5</span> <strong>Reset your Android Advertising ID</strong> to cut cross-app attribution from the Facebook/AdMob/AppsFlyer/CleverTap stack.</li>
</ul>

<h2>6. Methodology &amp; Limitations</h2>
<p>Evidence was collected from a device-pulled APK split set (<strong>base</strong> 65.8 MB, <strong>arm64_v8a</strong> 117 MB, <strong>xxhdpi</strong> 0.2 MB) using ADB (<code>adb pull</code>), <code>unzip</code>, <code>strings</code>, and a manifest parser (<code>tools/analyze_manifest.py</code>). Manifest findings: 29 permissions, 18 services, 17 receivers, 17 activities. Findings use the repository's evidence labels: <strong>Confirmed</strong> (artifact-backed), <strong>Observed</strong> (declared components / device install), <strong>Inferred</strong> (interpretation), <strong>Unverified</strong> (lead). A declared permission, service, SDK, or string does not, by itself, prove that a behavior occurred. Runtime network, battery, and payout behavior are not established by static analysis. Flutter/Dart bytecode was not decompiled; string mining was performed on the raw APK. Device: OnePlus CPH2527; app installed 2026-12-16.</p>

<div class="footer">
  Reverse Engineering Reports Project &bull; Generated via PROTOCOL.md analysis &bull; Licensed under MIT
</div>

</body>
</html>
"""


def generate_report(app_dir, hashes):
    os.makedirs(app_dir, exist_ok=True)
    html_path = os.path.join(app_dir, "report.html")
    content = (
        HTML_TEMPLATE
        .format(app_title="Dico")
        .replace("PLACEHOLDER_BASE", hashes["base"])
        .replace("PLACEHOLDER_ARM64", hashes["arm64"])
        .replace("PLACEHOLDER_XXHDPI", hashes["xxhdpi"])
    )
    with open(html_path, "w") as f:
        f.write(content)
    print(f"Wrote {html_path}")


if __name__ == "__main__":
    app_dir = sys.argv[1] if len(sys.argv) > 1 else "applications/dico"
    # Read the artifacts.sha256 file for the hash prefixes
    import hashlib
    def short_hash(path):
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        d = h.hexdigest()
        return d[:8] + "..." + d[-7:]
    hashes = {
        "base": short_hash(os.path.join(app_dir, "base.apk")),
        "arm64": short_hash(os.path.join(app_dir, "split_config.arm64_v8a.apk")),
        "xxhdpi": short_hash(os.path.join(app_dir, "split_config.xxhdpi.apk")),
    }
    generate_report(app_dir, hashes)
