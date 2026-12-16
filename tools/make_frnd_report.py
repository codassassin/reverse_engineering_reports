#!/usr/bin/env python3
"""Generate the FRND (com.dating.for.all) HTML security & privacy report.
Usage: python3 tools/make_frnd_report.py [app_dir]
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
  <div style="font-size: 18px; font-weight: 600; color: #24292e;">{app_title} (com.dating.for.all)</div>
  <div style="color: #586069; font-size: 14px; margin-top: 5px;">Package: <code>com.dating.for.all</code> &bull; Date: December 16, 2026</div>

  <div class="meta-grid">
    <div><strong>Version:</strong> 2.374.2 (versionCode 23742)</div>
    <div><strong>Min / Target SDK:</strong> 32 / 37</div>
    <div><strong>Engine:</strong> Native Android/Kotlin + Agora RTC + LiveKit (WebRTC)</div>
    <div><strong>SHA256 (Base):</strong> <code>19ba02b8...7df081c</code></div>
    <div><strong>SHA256 (Arm64):</strong> <code>25981a82...11fa33b</code></div>
    <div><strong>SHA256 (xxhdpi):</strong> <code>fda0aa9c...03e13d</code></div>
  </div>
</div>

<h2>1. Executive Summary</h2>
<p><strong>FRND</strong> (package <code>com.dating.for.all</code>, splash <code>com.dating.chat.splash.SplashActivity</code>) is a native Android/Kotlin social-dating and "live-chat" application built around real-time voice/video calling, social games, a virtual-coin reward economy, and multi-gateway payments with a bank-level <strong>withdrawal (cash-out) flow</strong>. It uses <strong>Agora RTC</strong> (with video-effects and background-segmentation native libraries) and <strong>LiveKit (WebRTC)</strong> for media, bundles <strong>Truecaller + Otpless One-Tap</strong> for phone-number identity, and integrates <strong>Cashfree, Juspay, Razorpay, and Dodo Payments</strong> alongside Google Play Billing.</p>
<p>Static inspection reveals a heavy <strong>ad/attribution/analytics stack (AdMob, Facebook Ads, AppsFlyer, CleverTap, Amplitude, Sentry, Crashlytics)</strong>, a <strong>Zoho LiveChat/SalesIQ keep-alive worker</strong>, an on-device <strong>ASR transcription pipeline</strong> with chat-transcript email sharing, and a <strong>large reward/streak/coin/limited-offer engagement layer</strong> (dozens of <code>api/claim*Reward</code>, <code>api/*Streak</code>, <code>api/getLimitedDiscountPackage</code> endpoints). Combined with <code>WAKE_LOCK</code>, four typed <code>FOREGROUND_SERVICE</code> variants, persistent call/keep-alive services, and battery-charging-aware wake proxies, the app is structured for continuous presence, real-time calling monetization, user profiling, and cash-in/cash-out. <span class="badge-inferred">Inferred</span> — runtime confirmation is required to establish actual data exfiltration, payout reliability, and battery impact.</p>

<h2>2. Architecture &amp; Framework</h2>
<ul>
  <li><strong>Media / RTC:</strong> <strong>Agora</strong> (<code>libagora-rtc-sdk.so</code> 28 MB, <code>libagora-ffmpeg.so</code>, <code>libagora-soundtouch.so</code>, <code>libagora_clear_vision_extension.so</code> video effects, <code>libagora_segmentation_extension.so</code> background segmentation) and <strong>LiveKit / WebRTC</strong> (<code>liblkjingle_peerconnection_so.so</code>, <code>io.livekit.android.room.*</code>, <code>livekit.org.webrtc.*</code>) — dual real-time-media stacks.</li>
  <li><strong>On-device ML:</strong> <code>libtensorflowlite_jni_gms_client.so</code> + ML Kit face detection (<code>libimage_processing_util_jni.so</code>, <code>animation_face_detection.webp</code>) and an <strong>ASR speech-to-text pipeline</strong> (<code>com.dating.transcription.engine.AsrDecodeService</code>, <code>DecodeWorker</code>, <code>UploadWorker</code>, <code>ModelDownloadWorker</code>).</li>
  <li><strong>Identity / Auth:</strong> <strong>Truecaller SDK</strong> (<code>com.truecaller.android.sdk.*</code>, 226 string refs; manifest perm <code>com.truecaller.permission.sdk.internal.read_account_state</code>) and <strong>Otpless One-Tap / auto-read</strong> (<code>com.otpless.*</code>, 157 refs; <code>com.otpless.autoread.main.OtplessAutoReadZeroTapReceiver</code>) for phone-number login without OTP entry.</li>
  <li><strong>Payments / Wallet:</strong> <strong>Cashfree</strong> (<code>com.cashfree.pg.*</code>, 835 refs, native+web checkout, subscriptions, UPI), <strong>Juspay HyperSDK</strong> (<code>in.juspay.hypersdk.*</code>, 725 refs, NFC <code>in.juspay.hypernfc.NfcActivity</code>, <code>SmsRetrieverReceiver</code>), <strong>Razorpay</strong> (<code>com.razorpay.*</code>, 263 refs, UPI deeplink), <strong>Dodo Payments</strong> (<code>com.dating.chat.purchase.payment.DodoRedirectHandlerActivity</code>), plus <strong>Google Play Billing</strong>.</li>
  <li><strong>Withdrawal (cash-out):</strong> <code>com.dating.chat.withdraw.*</code> — <code>AddBankDetailsActivity</code>, <code>WithdrawScreenVideoPlayerActivity</code>, <code>BankDocumentUploadService</code>.</li>
  <li><strong>Support / Chat:</strong> <strong>Zoho LiveChat / SalesIQ</strong> (<code>com.zoho.livechat.android.*</code>, <code>com.zoho.salesiqembed.*</code>, 1099 refs; <code>com.zoho.messenger.api.WebSocketKeepAliveWorker</code>).</li>
</ul>

<h2>3. Technical Security &amp; Privacy Findings</h2>

<h3>3.1 Third-party SDK / tracking inventory <span class="badge-ok">Confirmed</span></h3>
<p>Component declarations in the decoded manifest and string evidence in <code>base.apk</code> confirm the following SDKs are bundled. A bundled SDK does not, by itself, prove that every feature is active or that data is transmitted.</p>
<table>
  <tr><th>SDK / Library</th><th>Component / File</th><th>Function</th></tr>
  <tr><td><strong>Google AdMob / Ads</strong></td><td><code>com.google.android.gms.ads.*</code>, <code>com.google.android.gms.ads.AdActivity</code></td><td>Interstitial, rewarded video, out-of-context testing; 982 string refs</td></tr>
  <tr><td><strong>Facebook / Meta Ads SDK</strong></td><td><code>com.facebook.ads.AudienceNetworkActivity</code>, <code>com.facebook.CustomTabActivity</code></td><td>Cross-app behavioral tracking, ad audience network, login; 223 string refs</td></tr>
  <tr><td><strong>AppsFlyer</strong></td><td><code>com.appsflyer.*</code></td><td>Install attribution &amp; user profiling; 717 string refs</td></tr>
  <tr><td><strong>CleverTap / Amplitude</strong></td><td><code>com.clevertap.*</code>, <code>com.amplitude.*</code></td><td>Behavioral analytics / segmentation</td></tr>
  <tr><td><strong>Sentry / Firebase Crashlytics</strong></td><td><code>libsentry*.so</code>, <code>libcrashlytics*.so</code></td><td>Crash / error telemetry</td></tr>
  <tr><td><strong>Truecaller SDK</strong></td><td><code>com.truecaller.android.sdk.*</code></td><td>Phone-number-based login &amp; identity (226 refs)</td></tr>
  <tr><td><strong>Otpless One-Tap</strong></td><td><code>com.otpless.*</code>, <code>OtplessAutoReadZeroTapReceiver</code></td><td>Zero-tap / auto-read SMS &amp; OTP-based auth (157 refs)</td></tr>
  <tr><td><strong>Juspay HyperSDK</strong></td><td><code>in.juspay.hypersdk.*</code>, <code>in.juspay.hypersmshandler.SmsRetrieverReceiver</code></td><td>Payment orchestration, NFC, SMS-OTP capture</td></tr>
  <tr><td><strong>Zoho LiveChat / SalesIQ</strong></td><td><code>com.zoho.livechat.android.*</code>, <code>WebSocketKeepAliveWorker</code></td><td>In-app support chat + persistent websocket keep-alive</td></tr>
  <tr><td><strong>Agora / LiveKit RTC</strong></td><td><code>libagora-rtc-sdk.so</code>, <code>liblkjingle_peerconnection_so.so</code></td><td>Real-time audio/video calling, effects, segmentation</td></tr>
</table>

<h3>3.2 Sensitive permissions <span class="badge-ok">Confirmed (declared)</span></h3>
<table>
  <tr><th>Permission</th><th>Risk</th><th>Implication</th></tr>
  <tr><td><code>ACCESS_ADSERVICES_AD_ID / ATTRIBUTION / CUSTOM_AUDIENCE / TOPICS</code> + <code>com.google.android.gms.permission.AD_ID</code></td><td><span class="badge-warn">Moderate</span></td><td>Advertising-identifier &amp; interest cross-app tracking / attribution.</td></tr>
  <tr><td><code>CAMERA</code> + <code>RECORD_AUDIO</code> + 4× <code>FOREGROUND_SERVICE</code> typed variants</td><td><span class="badge-danger">High</span></td><td>Live media capture for calls, kept active via foreground services; aligns with voice/video verification.</td></tr>
  <tr><td><code>READ_CONTACTS</code> + <code>READ_PHONE_STATE</code> + <code>READ_BASIC_PHONE_STATE</code></td><td><span class="badge-warn">Moderate–High</span></td><td>Contact-graph and device-identifier access, aligned with Truecaller/Otpless phone-auth.</td></tr>
  <tr><td><code>ACCESS_FINE_LOCATION</code> + <code>ACCESS_COARSE_LOCATION</code></td><td><span class="badge-warn">Moderate</span></td><td>Precise location — social matching or ad targeting.</td></tr>
  <tr><td><code>WAKE_LOCK</code> + <code>USE_BIOMETRIC</code> / <code>USE_FINGERPRINT</code> + <code>SYSTEM_ALERT_WINDOW</code></td><td><span class="badge-warn">Moderate</span></td><td>Persistent background presence; frictionless biometric billing; overlay UI.</td></tr>
  <tr><td><code>NFC</code> + <code>MANAGE_OWN_CALLS</code> + <code>GET_TASKS</code></td><td><span class="badge-warn">Low–Moderate</span></td><td>Juspay NFC payments; call-state handling; task enumeration.</td></tr>
  <tr><td><code>com.dating.for.all.permission.WRITE_SCHEDULE</code> (custom)</td><td><span class="badge-warn">Low</span></td><td>App-defined scheduling permission bound to a background schedule service.</td></tr>
</table>

<h3>3.3 Background services &amp; system-event wakeups <span class="badge-warn">Confirmed (declared)</span></h3>
<pre>
com.dating.chat.chat.voice.CallService
com.dating.chat.chat.video.VideoCallService
com.dating.chat.games.superfrnd.base.SuperFrndCallService / AudioGameService
com.dating.device.notification.TimerNotificationService
com.dating.transcription.engine.AsrDecodeService
com.dating.chat.withdraw.BankDocumentUploadService
com.zoho.messenger.api.WebSocketKeepAliveWorker   (Zoho persistent keep-alive)
androidx.work.impl.foreground.SystemForegroundService
androidx.work.impl.background.systemalarm.ConstraintProxy$BatteryChargingProxy
com.google.firebase.messaging.FirebaseMessagingService
com.google.android.gms.measurement.AppMeasurementService / AppMeasurementJobService
com.otpless.autoread.main.OtplessAutoReadZeroTapReceiver   (SMS auto-read)
in.juspay.hypersmshandler.SmsRetrieverReceiver             (OTP capture)
com.razorpay.UpiChooserSelectionReceiver
</pre>
<span class="badge-inferred">Inferred</span> — <code>CallService</code>/<code>VideoCallService</code>/<code>SuperFrndCallService</code> + <code>BatteryChargingProxy</code> + typed <code>FOREGROUND_SERVICE</code> indicate a purpose-built persistence layer for incoming-call availability and background ASR. Continuous runtime execution is <span class="badge-warn">Unverified</span> without a device trace.

<h3>3.4 On-device ASR &amp; transcript sharing <span class="badge-warn">Confirmed (declared)</span></h3>
<p>The app bundles an ASR pipeline (<code>AsrDecodeService</code>, <code>DecodeWorker</code>, <code>UploadWorker</code>, <code>ModelDownloadWorker</code>) and a user-facing string: <em>"You are about to email this chat transcript to %1$s."</em> <span class="badge-inferred">Inferred</span> — this implies call/conversation audio is transcribed and can be exported by the user; whether transcripts are retained or uploaded to the vendor's backend by default is not established by static analysis.</p>

<h2>4. The "Dark Algorithm" — engagement &amp; monetization loop</h2>
<p>Resource strings and <code>api/</code> endpoints extracted from <code>resources.arsc</code> reveal a monetization model built on <strong>streaks, daily rewards, virtual coins, limited-time discounts, and gender-targeted cash-back</strong>:</p>
<ul>
  <li><strong>Streak &amp; daily-reward compulsion:</strong> <code>api/getStreak</code>, <code>api/ackStreakAnimation</code>, <code>api/v1/ad-streak/*</code>, and copy — <em>"Claim your reward daily so streak doesn't break."</em></li>
  <li><strong>Multi-layer reward economy:</strong> <code>api/claimDailyYrReward</code>, <code>api/claimFrndGoldReward</code>, <code>api/claimLevelUpReward</code>, <code>api/claimCoinSpendReward</code>, <code>api/claimSegmentReward</code>, <code>api/getRewardForTask</code>, <code>api/collectRedeemableUserRewards</code> — task-gated, coin- and level-tiered payouts.</li>
  <li><strong>Gender-targeted cash-back &amp; urgency:</strong> <code>api/claimCashBackOfMaleReward</code>, <code>com.dating.chat.main.game.CashBackOfferViewModel</code>, <code>api/checkDiscount</code>, <code>api/getLimitedDiscountPackage</code> — time-limited offers and discount-gating.</li>
  <li><strong>Missed-call &amp; free-call nudges:</strong> <em>"No missed calls yet!"</em>, <code>api/getMissedCalls</code>, <code>ShowMissedCallsNudge</code>, <code>tom_free_call_missing__*</code> — social-pressure + free-call hooks.</li>
  <li><strong>Withdrawal (cash-out) friction &amp; verification:</strong> <code>AddBankDetailsActivity</code>, <code>WithdrawScreenVideoPlayerActivity</code>, <code>BankDocumentUploadService</code> — bank + video KYC required to cash out earned coins/rewards.</li>
</ul>
<p><span class="badge-inferred">Inferred</span> — these are user-facing strings and endpoint identifiers. Whether the app reliably pays out, or gates real value behind continued spending, is not established by static analysis and is a known grey-area pattern in "live-chat / dating-reward" apps.</p>

<h2>5. Payment gateway sprawl &amp; financial data surface</h2>
<p>The app integrates <strong>four payment gateways</strong> (Cashfree, Juspay, Razorpay, Dodo) plus <strong>Google Play Billing</strong> and a <strong>bank-level withdrawal flow</strong> — an unusually large financial surface for a single social app. Each gateway brings its own WebView/redirect flows, tokenization, and data handling:</p>
<ul>
  <li><strong>Cashfree:</strong> Native + web checkout, UPI, subscriptions, verification (<code>CashfreeSubscriptionVerificationActivity</code>).</li>
  <li><strong>Juspay HyperSDK:</strong> Payment orchestration, NFC (<code>in.juspay.hypernfc.NfcActivity</code>), SMS-OTP capture via <code>SmsRetrieverReceiver</code>.</li>
  <li><strong>Razorpay:</strong> UPI chooser + deeplink (<code>com.razorpay.UpiChooserSelectionReceiver</code>, <code>com.razorpay.DeeplinkActivity</code>).</li>
  <li><strong>Dodo Payments:</strong> Browser-based checkout + redirect (<code>DodoRedirectHandlerActivity</code>).</li>
</ul>
<p><span class="badge-warn">Unverified</span> — PCI-DSS scope, tokenization practices, and whether sensitive card/bank data ever touches the app process are not determined by static analysis. The multiplicity of gateways plus a KYC-backed withdrawal flow increases the financial attack surface and complicates data-flow accountability.</p>

<h2>6. Recommendations</h2>
<ul>
  <li><span class="badge-danger">Action 1</span> <strong>Revoke <code>CAMERA</code>, <code>RECORD_AUDIO</code>, and <code>READ_CONTACTS</code></strong> unless actively using live calls; the typed foreground-service variants can keep capture pathways alive.</li>
  <li><span class="badge-danger">Action 2</span> <strong>Deny <code>ACCESS_FINE_LOCATION</code> and <code>READ_PHONE_STATE</code></strong> — not required for core chat functionality.</li>
  <li><span class="badge-warn">Action 3</span> <strong>Do not complete bank/KYC withdrawal flows</strong> unless you trust the vendor's payout terms; the withdraw flow requests bank details + video verification.</li>
  <li><span class="badge-warn">Action 4</span> <strong>Treat coin/reward/streak funnels with skepticism.</strong> Verify payout terms before adding funds or expecting cash-out.</li>
  <li><span class="badge-warn">Action 5</span> <strong>Limit background presence:</strong> disable "Allow background usage" / battery-optimization exemption for FRND to constrain the keep-alive layer.</li>
  <li><span class="badge-warn">Action 6</span> <strong>Reset your Android Advertising ID</strong> to cut cross-app attribution from the AdMob/Facebook/AppsFlyer/CleverTap stack.</li>
  <li><span class="badge-warn">Action 7</span> <strong>Be deliberate with Truecaller/Otpless One-Tap login.</strong> It links your FRND identity to your phone number / Truecaller graph and auto-reads SMS.</li>
</ul>

<h2>7. Methodology &amp; Limitations</h2>
<p>Evidence was collected from a device-pulled APK split set (<strong>base</strong> 89.6 MB, <strong>arm64_v8a</strong> 59.2 MB, <strong>xxhdpi</strong> 0.5 MB) using ADB (<code>adb pull</code>), <code>unzip</code>, <code>strings</code>, and a manifest parser (<code>tools/analyze_manifest.py</code>). Manifest findings: 46 permissions, 27 services, 14 receivers, 113 activities. Findings use the repository's evidence labels: <strong>Confirmed</strong> (artifact-backed), <strong>Observed</strong> (declared components / device install), <strong>Inferred</strong> (interpretation), <strong>Unverified</strong> (lead). A declared permission, service, SDK, or string does not, by itself, prove that a behavior occurred. Runtime network, battery, and payout behavior are not established by static analysis. Device: OnePlus CPH2527, Android targetSdk 37; app installed 2026-12-16.</p>

<div class="footer">
  Reverse Engineering Reports Project &bull; Generated via PROTOCOL.md analysis &bull; Licensed under MIT
</div>

</body>
</html>
"""


def generate_report(app_dir):
    os.makedirs(app_dir, exist_ok=True)
    html_path = os.path.join(app_dir, "report.html")
    content = HTML_TEMPLATE.format(app_title="FRND")
    with open(html_path, "w") as f:
        f.write(content)
    print(f"Wrote {html_path}")


if __name__ == "__main__":
    app_dir = sys.argv[1] if len(sys.argv) > 1 else "applications/frnd"
    generate_report(app_dir)
