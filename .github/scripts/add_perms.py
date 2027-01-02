from pathlib import Path

manifest_path = Path("android/app/src/main/AndroidManifest.xml")
if manifest_path.exists():
    content = manifest_path.read_text(encoding="utf-8")
    permissions = [
        "ACCESS_FINE_LOCATION",
        "ACCESS_COARSE_LOCATION",
        "ACCESS_BACKGROUND_LOCATION",
        "FOREGROUND_SERVICE",
        "FOREGROUND_SERVICE_LOCATION",
    ]
    missing = [
        f'    <uses-permission android:name="android.permission.{perm}" />'
        for perm in permissions
        if perm not in content
    ]
    if missing and "<application" in content:
        content = content.replace("<application", "\n".join(missing) + "\n    <application", 1)
        manifest_path.write_text(content, encoding="utf-8")
