#!/usr/bin/env python3
"""Generate the Dostt HTML security & privacy report.
Usage: python3 tools/make_dostt_report.py [app_dir]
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
    <div><strong>Engine:</strong> React Native (Expo) + Hermes + Native modules</div>
    <div><strong>SHA256 (Base):</strong> <code>ee2a55e2...4bddff</code></div>
    <div><strong>SHA256 (Arm64):</strong> <code>0e4371e8...464e</code></div>
    <div><strong>SHA256 (en):</strong> <code>49244d7d...20a5</code></div>
    <div><strong>SHA256 (xxhdpi):</strong> <code>148cb7b4...3974c</code></div>
    <div><strong>Min / Target SDK:</strong> 23 / 36</div>
  </div>
</div>

<h2>1. Executive Summary</h2>
<p><strong>Dostt</strong> (package <code>live.friend.dostt</code>) is a React Native (Expo) social/entertainment application built around <strong>expert-on-demand video/voice chat</strong> — "listeners" and "experts" (astrologers, tarot readers, counselors) offering per-minute consultations, with a <strong>gifting/virtual-currency economy, subscription upsells, and multiple payment gateway integrations</strong>. The app uses <strong>GetStream / Stream Video (RTC)</strong> for WebRTC calling, <strong>Hermes bytecode</strong> for JS logic, and bundles <strong>Cashfree, Razorpay, Juspay, Dodo Payments</strong> for payments plus <strong>Truecaller SDK</strong> for phone-based auth.</p>
<p>Static inspection reveals a monetization architecture built on <strong>per-minute expert consultations, virtual coins/packages, subscription plans, recharge alerts, and a "listener earnings" leaderboard</strong>. Combined with <strong>ad-identifier permissions, location, camera/microphone, persistent background services (WorkManager, KeepAlive, ForegroundService), and battery-charging-aware wake proxies</strong>, the app is structured for continuous presence, real-time calling monetization, and user profiling. <span class="badge-warn">Inferred</span> — runtime confirmation is required to establish actual data flows, payout reliability, and battery impact.</p>

<h2>2. Architecture &amp; Framework</h2>
<ul>
  <li><strong>Framework:</strong> React Native (Expo SDK) — <code>libreactnative.so</code>, <code>libhermesvm.so</code>, <code>libjsi.so</code>, <code>libfbjni.so</code>, <code>libreanimated.so</code>, <code>librnworklets.so</code>, <code>librnscreens.so</code>, Expo modules (audio, location, taskManager, notifications, imagepicker, video, camera).</li>
  <li><strong>RTC / Video Calling:</strong> GetStream / Stream Video (<code>libjingle_peerconnection_so.so</code>, <code>io.getstream.rn.callingx.*</code>, <code>com.streamvideo.reactnative.keepalive.StreamCallKeepAliveHeadlessService</code>) — WebRTC-based real-time audio/video with headless keep-alive service.</li>
  <li><strong>Payments / Wallet:</strong> <strong>Cashfree</strong> (<code>com.cashfree.pg.*</code>, subscriptions, UPI, wallet), <strong>Razorpay</strong> (<code>com.razorpay.*</code>), <strong>Juspay</strong> (<code>in.juspay.hypersdk.*</code>, <code>in.juspay.hypercheckoutlite.*</code>), <strong>Dodo Payments</strong> (<code>com.dodopayments.checkout.*</code>) — four gateway integrations for cards, UPI, netbanking, wallets, EMI.</li>
  <li><strong>Auth / Identity:</strong> <strong>Truecaller SDK</strong> (<code>com.truecaller.android.sdk.*</code>, <code>com.ajit.reactnativetruecaller.TruecallerModule</code>) — phone-number-based login with consent UI; <strong>Firebase Auth</strong> (Recaptcha, GenericIdp); <strong>Google Play Services Wallet</strong>.</li>
  <li><strong>Analytics / Engagement / Crash:</strong> <strong>MoEngage</strong> (<code>com.moengage.*</code>) — push, in-app, segmentation; <strong>Notifee</strong> (<code>app.notifee.*</code>) — rich notifications; <strong>Sentry</strong> (<code>libsentry*.so</code>) — error tracking; <strong>Firebase Analytics/Crashlytics/Sessions</strong> (<code>libcrashlytics*.so</code>, <code>com.google.firebase.*</code>); <strong>Facebook SDK</strong> (<code>com.facebook.*</code>); <strong>Signoz</strong> (OpenTelemetry endpoint).</li>
  <li><strong>Native capabilities:</strong> <code>libVisionCamera.so</code> (frame-processor camera), <code>libface_detector_v2_jni.so</code> (ML Kit face detection), <code>libimagepipeline.so</code> (Fresco), <code>libpdfium.so</code>, <code>libxeno_native.so</code>, <code>libzstd-kmp.so</code>.</li>
</ul>

<h2>3. Technical Security &amp; Privacy Findings</h2>

<h3>3.1 Third-party SDK / tracking inventory</h3>
<table>
  <tr><th>SDK / Library</th><th>Component / File</th><th>Function</th></tr>
  <tr><td><strong>GetStream / Stream Video</strong></td><td><code>io.getstream.rn.callingx.*</code>, <code>libjingle_peerconnection_so.so</code></td><td>WebRTC real-time calling, headless keep-alive, call notifications</td></tr>
  <tr><td><strong>Cashfree Payments</strong></td><td><code>com.cashfree.pg.*</code></td><td>Cards, UPI, netbanking, wallet, subscriptions, EMI</td></tr>
  <tr><td><strong>Razorpay</strong></td><td><code>com.razorpay.*</code></td><td>Checkout, UPI, cards, MagicX, deeplink</td></tr>
  <tr><td><strong>Juspay HyperSDK</strong></td><td><code>in.juspay.hypersdk.*</code>, <code>in.juspay.hypercheckoutlite.*</code></td><td>Payment orchestration, lite checkout, NFC</td></tr>
  <tr><td><strong>Dodo Payments</strong></td><td><code>com.dodopayments.checkout.*</code></td><td>Browser-based checkout &amp; redirect flows</td></tr>
  <tr><td><strong>Truecaller SDK</strong></td><td><code>com.truecaller.android.sdk.*</code>, <code>com.ajit.reactnativetruecaller.*</code></td><td>Phone-based OAuth login, consent screens</td></tr>
  <tr><td><strong>MoEngage</strong></td><td><code>com.moengage.*</code></td><td>Push, in-app messaging, user segmentation, event tracking</td></tr>
  <tr><td><strong>Notifee</strong></td><td><code>app.notifee.*</code></td><td>Rich notifications, foreground service, alarm receivers</td></tr>
  <tr><td><strong>Sentry</strong></td><td><code>libsentry*.so</code></td><td>Error/performance monitoring</td></tr>
  <tr><td><strong>Firebase (Analytics, Crashlytics, Messaging, Sessions, Auth, ML Kit)</strong></td><td><code>libcrashlytics*.so</code>, <code>com.google.firebase.*</code>, <code>com.google.mlkit.*</code></td><td>Full behavioral telemetry, crash reporting, push, remote config, face detection</td></tr>
  <tr><td><strong>Facebook / Meta SDK</strong></td><td><code>com.facebook.*</code></td><td>Cross-app/web behavioral tracking, login, attribution</td></tr>
  <tr><td><strong>Google Play Services Wallet / Ads</strong></td><td><code>com.google.android.gms.wallet.*</code>, <code>com.google.android.gms.permission.AD_ID</code></td><td>Google Pay integration, ad identifier</td></tr>
  <tr><td><strong>Expo Modules</strong></td><td><code>expo.modules.*</code></td><td>Audio, location, taskManager, notifications, camera, video, imagepicker</td></tr>
  <tr><td><strong>Signoz / OpenTelemetry</strong></td><td>Endpoints: <code>dev-signoz-ingest.getlokalapp.com</code>, <code>prod-signoz-ingest.getlokalapp.com</code></td><td>Distributed tracing / observability</td></tr>
</table>

<h3>3.2 Sensitive permissions</h3>
<table>
  <tr><th>Permission</th><th>Risk</th><th>Implication</th></tr>
  <tr><td><code>ACCESS_ADSERVICES_AD_ID / ATTRIBUTION / CUSTOM_AUDIENCE / TOPICS</code>, <code>com.google.android.gms.permission.AD_ID</code></td><td><span class="badge-warn">Moderate</span></td><td>Advertising-identifier &amp; interest cross-app tracking.</td></tr>
  <tr><td><code>CAMERA</code> + <code>RECORD_AUDIO</code> + <code>FOREGROUND_SERVICE_CAMERA</code> + <code>FOREGROUND_SERVICE_MICROPHONE</code></td><td><span class="badge-warn">Moderate</span></td><td>Live video &amp; audio capture for expert consultations; foreground service can keep capture active.</td></tr>
  <tr><td><code>ACCESS_FINE_LOCATION</code> + <code>ACCESS_COARSE_LOCATION</code></td><td><span class="badge-warn">Moderate</span></td><td>Precise location — often used for regional expert matching or ad targeting.</td></tr>
  <tr><td><code>READ_PHONE_STATE</code> + <code>READ_BASIC_PHONE_STATE</code></td><td><span class="badge-warn">Moderate</span></td><td>Device identifiers, call state — aligned with Truecaller phone-auth flow.</td></tr>
  <tr><td><code>WAKE_LOCK</code> + <code>FOREGROUND_SERVICE</code> (8 typed variants) + <code>SCHEDULE_EXACT_ALARM</code> + <code>REQUEST_IGNORE_BATTERY_OPTIMIZATIONS</code> (implied by WorkManager)</td><td><span class="badge-danger">High</span></td><td>Persistent background execution; battery-charging-aware wakeups; keep-alive for incoming calls.</td></tr>
  <tr><td><code>SYSTEM_ALERT_WINDOW</code> + <code>USE_FULL_SCREEN_INTENT</code> + <code>BROADCAST_CLOSE_SYSTEM_DIALOGS</code></td><td><span class="badge-warn">Moderate</span></td><td>Overlay UI for incoming-call screens, notification bubbles.</td></tr>
  <tr><td><code>RECEIVE_BOOT_COMPLETED</code> + multiple reboot receivers</td><td><span class="badge-warn">Moderate</span></td><td>Auto-restart background services on boot.</td></tr>
  <tr><td><code>NFC</code></td><td><span class="badge-warn">Low</span></td><td>Juspay HyperSDK NFC payment support.</td></tr>
  <tr><td><code>DETECT_SCREEN_CAPTURE</code></td><td><span class="badge-warn">Low–Moderate</span></td><td>Can detect screen recording/screenshot — privacy-relevant for consultations.</td></tr>
  <tr><td><code>BLUETOOTH_CONNECT</code> + <code>BLUETOOTH_ADMIN</code></td><td><span class="badge-warn">Low</span></td><td>Bluetooth device access — may support headset calling.</td></tr>
</table>

<h3>3.3 Background services &amp; system-event wakeups</h3>
<pre>
com.streamvideo.reactnative.keepalive.StreamCallKeepAliveHeadlessService
com.oney.WebRTCModule.MediaProjectionService
expo.modules.location.services.LocationTaskService
expo.modules.taskManager.TaskJobService
androidx.work.impl.background.systemalarm.SystemAlarmService
androidx.work.impl.background.systemjob.SystemJobService
androidx.work.impl.foreground.SystemForegroundService
androidx.work.impl.background.systemalarm.ConstraintProxy$BatteryChargingProxy
androidx.work.impl.background.systemalarm.ConstraintProxy$BatteryNotLowProxy
androidx.work.impl.background.systemalarm.ConstraintProxy$StorageNotLowProxy
androidx.work.impl.background.systemalarm.ConstraintProxy$NetworkStateProxy
com.supersami.foregroundservice.ForegroundService / ForegroundServiceTask
app.notifee.core.ForegroundService / ReceiverService
app.notifee.core.RebootBroadcastReceiver / AlarmPermissionBroadcastReceiver / NotificationAlarmReceiver / BlockStateBroadcastReceiver
live.friend.dostt.DosttFirebaseMessagingService
io.getstream.rn.callingx.notifications.NotificationReceiverService
io.getstream.rn.callingx.CallService
io.invertase.firebase.messaging.ReactNativeFirebaseMessagingHeadlessService
com.google.firebase.messaging.FirebaseMessagingService
com.google.firebase.sessions.SessionLifecycleService
com.moengage.pushbase.internal.MoEPushWorker
com.google.android.gms.measurement.AppMeasurementService / AppMeasurementJobService
</pre>
<span class="badge-warn">Observed (declared)</span> — these are declared components; continuous runtime execution is <span class="badge-warn">unverified</span> without a device trace. <code>StreamCallKeepAliveHeadlessService</code> + <code>BatteryChargingProxy</code> + typed <code>FOREGROUND_SERVICE</code> indicates a purpose-built persistence layer for incoming-call availability. Notifee's receivers handle notification actions and alarm permissions.

<h2>4. The "Dark Algorithm" — engagement &amp; monetization loop</h2>
<p>Resource strings and code identifiers extracted from <code>resources.arsc</code> and Hermes bytecode reveal a monetization model built on <strong>expert-on-demand consultations</strong> with per-minute pricing, virtual currency, and subscription tiers:</p>
<ul>
  <li><strong>Per-minute expert consultations:</strong> Strings reference "ExpertRealtimeStatus", "min_answer_duration", "call_ended_ws", "per_minute" (6 occurrences), "PER_MINUTE" (4) — variable pricing per expert.</li>
  <li><strong>Virtual coin economy:</strong> "coins_bottom_sheet_coin_package", "Coin", "COIN", "wallet", "WALLET", "recharge_alert_critical", "recharge packages available", "CFWallet", "SUBSCRIPTION" (Cashfree subscription flow) — coin packages, wallet balance, subscription verification.</li>
  <li><strong>Listener/Expert earnings &amp; leaderboards:</strong> "Listener earnings", "ListDashes", "af_spent_credits", "AddToFavouriteBanner", "Meet Star Listeners! Warm talks, stronger connections." — social status tied to spending/receiving.</li>
  <li><strong>Subscription upsells:</strong> Cashfree subscription sessions (<code>CFSubscriptionSession</code>, <code>CFSubsPayment</code>, <code>CFSubsUpi</code>, <code>CFSubsCard</code>), verification activities (<code>activity_cf_subscription_verification</code>), "SUBSCRIPTION_CARD_PAYMENT_WEB_AUTHENTICATION_SENT".</li>
  <li><strong>Recharge urgency / low-balance pressure:</strong> "recharge_alert_critical", "recharge_alert.mp3" sound asset, "LowBalancePackagesResponse" — auditory + visual low-balance nudges.</li>
  <li><strong>Gifting economy:</strong> "gift_animation_sound", "GIFT", "COIN", "gifts" — virtual gifting during calls.</li>
  <li><strong>AI chat / onboarding funnel:</strong> "AI_ONBOARDING_VERIFIED", "apps_dostt_src_features_aichat_assets_ai_tab_gradient", "session with AI Dostt is currently unavailable" — AI-driven engagement to prime paid expert upsell.</li>
  <li><strong>Expert certificates / verification:</strong> "libs_expertscertificates_src_utils_assets_certificateicon", "ExpertOnboardingApprovedScreen", "ExpertFaceCapture" — identity verification for experts unlocks monetization.</li>
</ul>
<p><span class="badge-inferred">Inferred</span> — these are user-facing strings and code identifiers; whether the app reliably pays out experts/listeners, or gates real value behind continued spending, is not established by static analysis and is a known grey-area pattern in "expert-on-demand" apps.</p>

<h2>5. Payment gateway sprawl &amp; financial data surface</h2>
<p>The app integrates <strong>four distinct payment gateways</strong> (Cashfree, Razorpay, Juspay HyperSDK, Dodo Payments) plus Google Pay Wallet and Truecaller OAuth — an unusually large financial surface for a single app. Each gateway brings its own WebView/redirect flows, tokenization, and data handling:</p>
<ul>
  <li><strong>Cashfree:</strong> Full subscription stack (cards, UPI, netbanking, wallet, EMI), subscription verification activities, webhook endpoints (<code>api.cashfree.com/pg/sdk/subscriptions/...</code>).</li>
  <li><strong>Razorpay:</strong> Checkout, MagicX (tokenized UPI), deeplink handling.</li>
  <li><strong>Juspay HyperSDK:</strong> Full payment orchestration, lite checkout, NFC support, custom tab activities.</li>
  <li><strong>Dodo Payments:</strong> Browser-based checkout + redirect flow.</li>
</ul>
<p><span class="badge-warn">Unverified</span> — PCI-DSS scope, tokenization practices, and whether sensitive card data ever touches the app process are not determined by static analysis. The multiplicity of gateways increases attack surface and complicates data-flow accountability.</p>

<h2>6. Truecaller SDK &amp; phone-identity linkage</h2>
<p>The app bundles the <strong>Truecaller Android SDK</strong> (<code>com.truecaller.android.sdk.oAuth</code>, <code>com.ajit.reactnativetruecaller.TruecallerModule</code>) with consent screens ("TRUECALLER_ANDROID_CONSENT_HEADING_REGISTER_WITH", "CHECKOUT_WITH", "CONTINUE_WITH"). This ties the user's Dostt account to their Truecaller identity (phone number, name, potentially Truecaller's contact graph). <span class="badge-warn">Unverified</span> — what profile data is exchanged, stored, or shared with Truecaller is not established here.</p>

<h2>7. Persistent background presence (keep-alive)</h2>
<p>The combination of <code>StreamCallKeepAliveHeadlessService</code> (GetStream headless keep-alive), <code>BatteryChargingProxy</code> (WorkManager schedules heavy work while charging), <code>MediaProjectionService</code> (screen capture/recording for WebRTC), typed <code>FOREGROUND_SERVICE</code> variants, <code>SCHEDULE_EXACT_ALARM</code>, and Notifee's alarm/reboot receivers forms a <span class="badge-inferred">Inferred</span> persistence layer designed to ensure the app can receive incoming calls and push notifications at any time, at the cost of continuous background resource consumption.</p>

<h2>8. Recommendations</h2>
<ul>
  <li><span class="badge-danger">Action 1</span> <strong>Revoke <code>CAMERA</code> and <code>RECORD_AUDIO</code> unless actively using expert calls.</strong> The foreground-service variants can keep capture pathways alive in background.</li>
  <li><span class="badge-danger">Action 2</span> <strong>Deny <code>ACCESS_FINE_LOCATION</code></strong> — precise location is not required for core chat functionality.</li>
  <li><span class="badge-warn">Action 3</span> <strong>Disable "Allow background usage" / battery optimization exemption</strong> for Dostt to limit the keep-alive layer's persistence (<em>Settings &gt; Apps &gt; Dostt &gt; Battery</em>).</li>
  <li><span class="badge-warn">Action 4</span> <strong>Revoke <code>SYSTEM_ALERT_WINDOW</code></strong> if you do not need the floating incoming-call overlay.</li>
  <li><span class="badge-warn">Action 5</span> <strong>Treat the coin/recharge/expert-payment funnel with skepticism.</strong> Do not expect refunds or reliable payouts; verify terms before adding funds.</li>
  <li><span class="badge-warn">Action 6</span> <strong>Reset your Android Advertising ID</strong> to cut cross-app attribution from the Firebase/Facebook/MoEngage/Sentry/Signoz stack.</li>
  <li><span class="badge-warn">Action 7</span> <strong>Be deliberate with Truecaller login.</strong> It links your Dostt identity to Truecaller's phone/identity graph.</li>
</ul>

<h2>9. Methodology &amp; Limitations</h2>
<p>Evidence was collected from a device-pulled APK split set (base + arm64_v8a + en + xxhdpi, ~138 MB total) using ADB, <code>unzip</code>, <code>strings</code>, and a manifest parser (<code>tools/analyze_manifest.py</code>). Findings use the repository's evidence labels: <strong>Confirmed</strong> (artifact-backed), <strong>Observed</strong> (declared components), <strong>Inferred</strong> (interpretation), <strong>Unverified</strong> (lead). A declared permission, service, SDK or string does not, by itself, prove that a behavior occurred. Runtime network and battery behavior is not established by static analysis. Hermes bytecode was not decompiled; string mining was performed on the raw APK.</p>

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
        app_title="Dostt",
        package_name="live.friend.dostt",
        version="1.1.45",
    )
    with open(html_path, "w") as f:
        f.write(content)
    print(f"Wrote {html_path}")


if __name__ == "__main__":
    app_dir = sys.argv[1] if len(sys.argv) > 1 else "applications/dostt"
    generate_report(app_dir)