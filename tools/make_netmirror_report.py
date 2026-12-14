import sys
import os

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{app_title} — Security & Privacy Analysis Report</title>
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
  .footer {{ margin-top: 50px; font-size: 12px; color: #6a737d; text-align: center; border-top: 1px solid #eaeaea; padding-top: 20px; }}
</style>
</head>
<body>

<div class="header-box">
  <h1>Security & Privacy Analysis Report</h1>
  <div style="font-size: 18px; font-weight: 600; color: #24292e;">{app_title}</div>
  <div style="color: #586069; font-size: 14px; margin-top: 5px;">Package: <code>{package_name}</code> &bull; Date: December 14, 2026</div>

  <div class="meta-grid">
    <div><strong>Version:</strong> {version}</div>
    <div><strong>Framework:</strong> Flutter (Dart Native Runtime)</div>
    <div><strong>SHA256 (Base):</strong> <code>8f106be8... (see artifacts.sha256)</code></div>
    <div><strong>Architecture:</strong> Cross-platform mobile media stream app</div>
  </div>
</div>

<h2>1. Executive Summary</h2>
<p><strong>NetMirror (StreamHub)</strong> is a media streaming application built using the <strong>Flutter framework</strong>. Unlike native or Unity-based hyper-casual games, its primary architecture revolves around WebView embedding (<code>flutter_inappwebview</code>), Firebase cloud messaging, and local notification scheduling. Static analysis reveals extensive file storage permissions, persistent background execution via WorkManager, and built-in WebView tracking hooks.</p>

<h2>2. Architectural Analysis & Framework</h2>
<ul>
  <li><strong>Framework:</strong> Flutter (Dart) with native Android bindings.</li>
  <li><strong>Core UI / Embedding:</strong> Relies heavily on <code>com.pichillilorenzo.flutter_inappwebview_android</code>, turning the app into an embedded browser/streaming container.</li>
  <li><strong>Notifications & Messaging:</strong> Integrated with Firebase Messaging (<code>FlutterFirebaseMessagingService</code>) and local notification foreground services (<code>dexterous.flutterlocalnotifications</code>).</li>
</ul>

<h2>3. Technical Security & Privacy Findings</h2>
<h3>3.1 Sensitive Permissions & Capabilities</h3>
<table>
  <tr><th>Permission</th><th>Risk Level</th><th>Purpose / Implication</th></tr>
  <tr><td><code>READ_EXTERNAL_STORAGE</code> / <code>READ_MEDIA_*</code></td><td><span class="badge-warn">Moderate</span></td><td>Grants access to local device media (audio, images, video).</td></tr>
  <tr><td><code>REQUEST_INSTALL_PACKAGES</code></td><td><span class="badge-danger">High</span></td><td>Allows the app to prompt installation of external APK files (sideloading capability).</td></tr>
  <tr><td><code>WAKE_LOCK</code> & <code>RECEIVE_BOOT_COMPLETED</code></td><td><span class="badge-warn">Moderate</span></td><td>Enables persistent background execution and automatic launch on device startup.</td></tr>
  <tr><td><code>ACCESS_ADSERVICES_AD_ID</code></td><td><span class="badge-warn">Moderate</span></td><td>Accesses advertising identifiers for cross-app tracking.</td></tr>
</table>

<h3>3.2 Background Services & Wakes</h3>
<pre>
FlutterFirebaseMessagingService -> Cloud push notifications & background message handling
ForegroundService               -> Persistent local notification runner
SystemJobService                -> WorkManager scheduled background tasks
ConstraintProxy$BatteryChargingProxy -> Battery-aware background task scheduling
</pre>

<h2>4. Privacy & Tracking Assessment</h2>
<p>NetMirror acts primarily as a media stream / WebView wrapper. While it lacks heavy ad-mediation networks like AppLovin or Mintegral (common in hyper-casual games), it includes:</p>
<ul>
  <li><strong>Google Firebase Analytics & Messaging:</strong> Standard telemetry and push notification infrastructure.</li>
  <li><strong>In-App Browsing:</strong> Full Chrome Custom Tabs and Trusted Web Activity support via Flutter InAppWebView, allowing dynamic remote web content rendering inside the app container.</li>
</ul>

<h2>5. Recommendations</h2>
<ul>
  <li><span class="badge-warn">Action 1</span> <strong>Exercise Caution with Sideloading:</strong> The <code>REQUEST_INSTALL_PACKAGES</code> permission warrants care; ensure updates come from trusted sources.</li>
  <li><span class="badge-warn">Action 2</span> <strong>Review Storage Permissions:</strong> Restrict media access permissions in Android Settings if streaming does not strictly require local file browsing.</li>
</ul>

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
        app_title="NetMirror (StreamHub)",
        package_name="com.streamhub.streamhub_app",
        version="3.2.0"
    )
    with open(html_path, "w") as f:
        f.write(content)
    print(f"Wrote {html_path}")

if __name__ == "__main__":
    app_dir = sys.argv[1] if len(sys.argv) > 1 else "applications/netmirror"
    generate_report(app_dir)
