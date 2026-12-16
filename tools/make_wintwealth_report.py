#!/usr/bin/env python3
"""Generate the Wint Wealth (com.fourdegreewater.wintwealth) HTML security & privacy report.
Usage: python3 tools/make_wintwealth_report.py [app_dir]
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
  <div style="font-size: 18px; font-weight: 600; color: #24292e;">{app_title} (com.fourdegreewater.wintwealth)</div>
  <div style="color: #586069; font-size: 14px; margin-top: 5px;">Package: <code>com.fourdegreewater.wintwealth</code> &bull; Date: December 16, 2026</div>

  <div class="meta-grid">
    <div><strong>Version:</strong> 4.3.6.0 (versionCode 4030600)</div>
    <div><strong>Min / Target SDK:</strong> 32 / 36</div>
    <div><strong>Engine:</strong> Native Android/Kotlin + Jetpack Compose</div>
    <div><strong>SHA256 (Base):</strong> <code>7e928f23...b4cd808</code></div>
    <div><strong>SHA256 (Arm64):</strong> <code>15303398...58b38da</code></div>
    <div><strong>SHA256 (en):</strong> <code>040a251d...3271b3</code></div>
    <div><strong>SHA256 (xxhdpi):</strong> <code>5ef69960...18e9cc</code></div>
  </div>
</div>

<h2>1. Executive Summary</h2>
<p><strong>Wint Wealth</strong> (package <code>com.fourdegreewater.wintwealth</code>, main activity <code>com.fourdegreewater.wintwealth.view.WintActivity</code>) is a regulated Indian fintech/investment application offering high-yield corporate bonds, fixed deposits (FDs), securitized debt instruments (PTC), and SIP debt products. Technical analysis of the APK reveals an advanced identity/KYC infrastructure (<strong>HyperVerge HyperKYC &amp; HyperSnap SDK</strong>, DigiLocker integration, Aadhaar e-Sign, face liveness detection), multiple payment gateways (Cashfree, Razorpay, UPI), and strict SEBI/brokerage disclosures.</p>
<p>However, static inspection also reveals privacy-sensitive implementation choices: the app bundles <strong>UXCam session replay</strong> (screen recording with AI text occlusion) and <strong>Sentry screenshot capture</strong>, declares <code>SEND_SMS</code> permission alongside <code>RECEIVE_BOOT_COMPLETED</code>, <code>USE_BIOMETRIC</code>, <code>CAMERA</code>, <code>RECORD_AUDIO</code>, <code>ACCESS_FINE_LOCATION</code>, and bundles a multi-vendor analytics/attribution stack (AppsFlyer, Facebook SDK, CleverTap, Amplitude). <span class="badge-inferred">Inferred</span> — while session replay is typically used for UX debugging, recording user interactions inside a financial app handling PAN, bank accounts, portfolio values, and e-sign documents creates a significant privacy surface if sensitive fields are not rigorously redacted at runtime.</p>

<h2>2. Architecture &amp; Framework</h2>
<ul>
  <li><strong>Framework:</strong> Native Android / Kotlin + Jetpack Compose UI (<code>libandroidx.graphics.path.so</code>, <code>libsurface_util_jni.so</code>, <code>libdatastore_shared_counter.so</code>).</li>
  <li><strong>KYC &amp; Identity Verification:</strong> <strong>HyperVerge HyperKYC &amp; HyperSnap SDK</strong> (<code>co.hyperverge.hyperkyc.*</code>, <code>co.hyperverge.hypersnapsdk.*</code>, endpoint <code>ind-faceid.hyperverge.co/v1/</code>) for face capture, liveness detection, QR scanning, and DigiLocker/Aadhaar e-sign workflows (<code>AadhaarESignActivity</code>, <code>Form15GhESignActivity</code>, <code>DDPIDigilockerEsignActivity</code>, <code>KycV2DigiLockerActivity</code>, <code>KycV2ChangeBankESignActivity</code>).</li>
  <li><strong>Session Replay &amp; Telemetry:</strong> <strong>UXCam</strong> (<code>com.uxcam.*</code>, 74 string refs, <code>UXCamAES</code>, <code>UploadService</code>, <code>UXCamAITextOcclusion</code>) for recording user screen interactions; <strong>Sentry Android</strong> (<code>libsentry.so</code>, <code>libsentry-android.so</code>, 1136 string refs, <code>ScreenshotEventProcessor</code>); <strong>CleverTap</strong> (66 string refs, push templates, inbox UI); <strong>AppsFlyer</strong> (562 string refs); <strong>Facebook SDK</strong> (302 string refs); <strong>Amplitude</strong> (4 string refs).</li>
  <li><strong>Payments &amp; Settlement:</strong> <strong>Cashfree Payments</strong> (<code>CFCheckoutActivity</code>), <strong>Razorpay</strong> (<code>OTCBondsStandardCheckoutActivity</code>, <code>RazorpayNativeStandardCheckoutActivity</code>), and UPI integration.</li>
</ul>

<h2>3. Technical Security &amp; Privacy Findings</h2>

<h3>3.1 Third-party SDK / tracking inventory <span class="badge-ok">Confirmed</span></h3>
<table>
  <tr><th>SDK / Library</th><th>Component / File</th><th>Function</th></tr>
  <tr><td><strong>UXCam</strong></td><td><code>com.uxcam.service.UploadService</code>, <code>UXCamContentProvider</code></td><td>Full-session video replay, screen recording, UX touch tracking (74 refs)</td></tr>
  <tr><td><strong>Sentry Android</strong></td><td><code>libsentry.so</code>, <code>ScreenshotEventProcessor</code></td><td>Error tracking, crash reporting, screenshot capture on crash (1136 refs)</td></tr>
  <tr><td><strong>AppsFlyer</strong></td><td><code>com.appsflyer.*</code></td><td>Install attribution, campaign tracking, user profiling (562 refs)</td></tr>
  <tr><td><strong>CleverTap</strong></td><td><code>com.clevertap.android.sdk.*</code>, <code>CTPushNotificationReceiver</code></td><td>In-app notifications, user segmentation, push messaging (66 refs)</td></tr>
  <tr><td><strong>HyperVerge HyperKYC / HyperSnap</strong></td><td><code>co.hyperverge.hyperkyc.*</code>, <code>co.hyperverge.hypersnapsdk.*</code></td><td>Face liveness capture, document scanning, DigiLocker KYC</td></tr>
  <tr><td><strong>Facebook SDK</strong></td><td><code>com.facebook.*</code>, <code>FacebookActivity</code></td><td>Behavioral event logging, social login, attribution (302 refs)</td></tr>
  <tr><td><strong>Cashfree / Razorpay</strong></td><td><code>CFCheckoutActivity</code>, <code>RazorpayNativeStandardCheckoutActivity</code></td><td>Payment checkout, UPI, netbanking</td></tr>
</table>

<h3>3.2 Sensitive permissions <span class="badge-ok">Confirmed (declared)</span></h3>
<table>
  <tr><th>Permission</th><th>Risk</th><th>Implication</th></tr>
  <tr><td><code>SEND_SMS</code></td><td><span class="badge-danger">High</span></td><td>Can send SMS messages directly; typically used for bank account verification / device binding via SMS, but presents high potential abuse risk if mishandled.</td></tr>
  <tr><td><code>USE_BIOMETRIC</code> / <code>USE_FINGERPRINT</code></td><td><span class="badge-warn">Moderate</span></td><td>Enables biometric app lock / quick transaction authentication.</td></tr>
  <tr><td><code>CAMERA</code> + <code>RECORD_AUDIO</code></td><td><span class="badge-warn">Moderate–High</span></td><td>Required for HyperVerge face liveness detection &amp; video KYC; can capture photos/audio.</td></tr>
  <tr><td><code>ACCESS_FINE_LOCATION</code> + <code>ACCESS_COARSE_LOCATION</code></td><td><span class="badge-warn">Moderate</span></td><td>Location capture; referenced in <code>hyperKycConfig.setUseLocation(true)</code> during KYC.</td></tr>
  <tr><td><code>READ_PHONE_STATE</code></td><td><span class="badge-warn">Moderate</span></td><td>Device ID / SIM status capture for identity binding.</td></tr>
  <tr><td><code>RECEIVE_BOOT_COMPLETED</code> + <code>WAKE_LOCK</code> + <code>FOREGROUND_SERVICE</code></td><td><span class="badge-warn">Moderate</span></td><td>Background persistence, boot auto-start for notifications/sync.</td></tr>
  <tr><td><code>ACCESS_ADSERVICES_AD_ID / ATTRIBUTION</code> + <code>com.google.android.gms.permission.AD_ID</code></td><td><span class="badge-warn">Moderate</span></td><td>Advertising ID tracking across financial campaigns.</td></tr>
</table>

<h3>3.3 UXCam Session Replay &amp; Sentry Screen Recording Surface <span class="badge-warn">Confirmed (declared)</span></h3>
<p>The APK embeds UXCam's session replay framework (<code>com.uxcam.screenaction.*</code>, <code>UXCamAES::createCypherOutputStream()</code>, <code>[UPLOAD_TRIGGER] ScreenRecording=</code>, <code>UXCamAITextOcclusion</code>). In addition, Sentry includes <code>ScreenshotEventProcessor</code>. <span class="badge-inferred">Inferred</span> — session replay tools capture visual user flows and touch actions. In a financial application displaying investment amounts, bank account numbers, PAN details, and e-sign documents, unmasked session recording poses a high privacy exposure risk. While UXCam provides AI text occlusion classes (<code>UXCamOccludeAllTextFields</code>), static analysis cannot verify whether all sensitive financial inputs are correctly masked in production builds.</p>

<h3>3.4 HyperVerge Face-KYC &amp; DigiLocker E-Sign Integration <span class="badge-ok">Confirmed</span></h3>
<p>The app contains extensive HyperVerge SDK components (<code>co.hyperverge.hyperkyc.ui.HKMainActivity</code>, <code>HVFaceActivity</code>, <code>HVQRScannerActivityInternal</code>, endpoint <code>ind-faceid.hyperverge.co/v1/</code>). String references confirm location enforcement during KYC (<code>hyperKycConfig.setUseLocation(true)</code>) and integration with Indian government e-sign infrastructure (DigiLocker e-sign, Aadhaar e-sign, Form 15G/H tax declarations, nominee e-sign, DDPI e-sign).</p>

<h2>4. Financial Transparency &amp; Engagement Model</h2>
<p>String mining reveals explicit financial disclosure terms alongside referral engagement hooks:</p>
<ul>
  <li><strong>Brokerage &amp; Fee Transparency:</strong> Disclosures specify Wint Wealth's fee model — <em>"Brokerage is the amount charged by Wint Wealth for offering bonds/PTC on the platform as a broker. Wint charges upto 0.25% YTM... ensuring a net yield."</em></li>
  <li><strong>SEBI Risk Disclaimers:</strong> Mandatory debt risk warnings — <em>"Disclaimer: Investments in debt securities... are subject to risks, including delay and/or default in payment. Read all offer-related documents carefully."</em></li>
  <li><strong>Referral Cash Rewards:</strong> <code>Get cash reward directly in your bank account</code>, <code>https://www.wintwealth.com/app/rewards</code> — cash-reward referral incentives for inviting investors.</li>
  <li><strong>Product Selection:</strong> Senior Secured Bonds, FDs (Fincare, Unity), Asset-Backed PTCs, 15G/15H tax exemption forms, Nominee change e-sign flows.</li>
</ul>

<h2>5. Recommendations</h2>
<ul>
  <li><span class="badge-danger">Action 1</span> <strong>Exercise caution regarding session replay:</strong> Users sensitive to session recording of financial data should be aware that UXCam is active in the app.</li>
  <li><span class="badge-warn">Action 2</span> <strong>Verify SMS permissions:</strong> Ensure <code>SEND_SMS</code> is only granted when performing bank-account verification / device binding.</li>
  <li><span class="badge-warn">Action 3</span> <strong>Revoke <code>CAMERA</code>, <code>RECORD_AUDIO</code>, and Location permissions</strong> when not actively completing KYC verification.</li>
  <li><span class="badge-warn">Action 4</span> <strong>Reset your Android Advertising ID:</strong> Go to <em>Settings &gt; Google &gt; Ads &gt; Reset advertising ID</em> to reduce cross-campaign tracking by AppsFlyer, Facebook, and CleverTap.</li>
</ul>

<h2>6. Methodology &amp; Limitations</h2>
<p>Evidence was collected from a device-pulled APK split set (<strong>base</strong> 60.5 MB, <strong>arm64_v8a</strong> 1.0 MB, <strong>en</strong> 78 KB, <strong>xxhdpi</strong> 110 KB) using ADB (<code>adb pull</code>), <code>unzip</code>, <code>strings</code>, and a manifest parser (<code>tools/analyze_manifest.py</code>). Manifest findings: 26 permissions, 18 services, 18 receivers, 47 activities. Findings use repository evidence labels: <strong>Confirmed</strong> (artifact-backed), <strong>Observed</strong> (declared components / device install), <strong>Inferred</strong> (interpretation), <strong>Unverified</strong> (lead). A declared permission or SDK does not prove misuse. Runtime network and video-masking behavior are not established by static analysis. Device: OnePlus CPH2527; app installed 2026-12-16.</p>

<div class="footer">
  Reverse Engineering Reports Project &bull; Generated via PROTOCOL.md analysis &bull; Licensed under MIT
</div>

</body>
</html>
"""


def generate_report(app_dir):
    os.makedirs(app_dir, exist_ok=True)
    html_path = os.path.join(app_dir, "report.html")
    content = HTML_TEMPLATE.format(app_title="Wint Wealth")
    with open(html_path, "w") as f:
        f.write(content)
    print(f"Wrote {html_path}")


if __name__ == "__main__":
    app_dir = sys.argv[1] if len(sys.argv) > 1 else "applications/wintwealth"
    generate_report(app_dir)
