#!/usr/bin/env python3
"""Apply DK Mod branding to a clean Morphe Manager source checkout.

Upstream copyright headers, LICENSE, NOTICE and package namespaces are intentionally
preserved. Only user-visible branding and this fork's application ID are changed.
"""
from pathlib import Path
import re
import base64

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "upstream"

def replace_once(path: Path, old: str, new: str):
    text = path.read_text(encoding="utf-8-sig")
    if old not in text:
        raise SystemExit(f"Expected branding marker not found in {path}: {old!r}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")

# App display name and the independent installation identity.
replace_once(SOURCE / "settings.gradle.kts", 'rootProject.name = "morphe-manager"', 'rootProject.name = "DK-Mod"')
build_file = SOURCE / "app/build.gradle.kts"
build = build_file.read_text(encoding="utf-8")
build, count = re.subn(r'applicationId = "app\.morphe\.manager"', 'applicationId = "app.dkmod.manager"', build, count=1)
if count != 1:
    raise SystemExit("Could not locate the upstream applicationId")
# Use the supplied illustration as the first/default adaptive launcher mark.
build, count = re.subn(r'"color" to "ic_launcher_foreground"', '"color" to "dk_mod_icon"', build, count=1)
if count != 1:
    raise SystemExit("Could not locate the launcher icon mark catalog")
build_file.write_text(build, encoding="utf-8")

# Replace the upstream brand in all shipped translated UI strings. Internal Kotlin
# package names, permission names, URLs and copyright/license notices remain untouched.
for strings_file in (SOURCE / "app/src/main/res").glob("values*/strings.xml"):
    content = strings_file.read_text(encoding="utf-8-sig")
    content = content.replace("Morphe", "DK Mod")
    strings_file.write_text(content, encoding="utf-8")

base_strings = SOURCE / "app/src/main/res/values/strings.xml"
content = base_strings.read_text(encoding="utf-8")
content = re.sub(r'(<string name="app_name"[^>]*>).*?(</string>)', r'\1DK Mod\2', content, count=1)
content = re.sub(r'(<string name="about_component"[^>]*>).*?(</string>)', r'\1DK Mod • by DK\2', content, count=1)
base_strings.write_text(content, encoding="utf-8")

# The supplied outdoor portrait is the subtle wallpaper under the existing animated
# backgrounds, so the app keeps its existing motion and readability.
drawable = SOURCE / "app/src/main/res/drawable-nodpi"
drawable.mkdir(parents=True, exist_ok=True)
(drawable / "dk_mod_background.webp").write_bytes(base64.b64decode((ROOT / "assets/dk_mod_background.webp.b64").read_text(encoding="ascii")))
(drawable / "dk_mod_icon.webp").write_bytes(base64.b64decode((ROOT / "assets/dk_mod_icon.webp.b64").read_text(encoding="ascii")) )

animated = SOURCE / "app/src/main/java/app/morphe/manager/ui/screen/shared/AnimatedBackground.kt"
code = animated.read_text(encoding="utf-8")
imports = "import androidx.compose.foundation.layout.Box"
if imports not in code:
    raise SystemExit("AnimatedBackground import anchor not found")
code = code.replace(imports, "import androidx.compose.foundation.Image\n" + imports, 1)
code = code.replace("import androidx.compose.ui.Modifier", "import androidx.compose.ui.Modifier\nimport androidx.compose.ui.draw.alpha\nimport androidx.compose.ui.layout.ContentScale\nimport androidx.compose.ui.res.painterResource", 1)
anchor = """    ) {
        when (effectiveType) {"""
wallpaper = """    ) {
        Image(
            painter = painterResource(R.drawable.dk_mod_background),
            contentDescription = null,
            contentScale = ContentScale.Crop,
            modifier = Modifier.fillMaxSize().alpha(0.38f)
        )
        when (effectiveType) {"""
if anchor not in code:
    raise SystemExit("AnimatedBackground content anchor not found")
code = code.replace(anchor, wallpaper, 1)
animated.write_text(code, encoding="utf-8")

# Replace the old wordmark in the About dialog with the supplied launcher artwork.
about = SOURCE / "app/src/main/java/app/morphe/manager/ui/screen/settings/system/AboutDialog.kt"
code = about.read_text(encoding="utf-8")
code = code.replace("import androidx.compose.foundation.background", "import androidx.compose.foundation.Image\nimport androidx.compose.foundation.background", 1)
code = code.replace("import androidx.compose.ui.graphics.Color", "import androidx.compose.ui.graphics.Color\nimport androidx.compose.ui.layout.ContentScale\nimport androidx.compose.ui.res.painterResource", 1)
code = code.replace("MorpheLauncherLogo(modifier = Modifier.fillMaxSize())", """Image(
                painter = painterResource(R.drawable.dk_mod_icon),
                contentDescription = null,
                contentScale = ContentScale.Crop,
                modifier = Modifier.fillMaxSize()
            )""", 1)
about.write_text(code, encoding="utf-8")

print("DK Mod branding overlay applied.")
