#!/usr/bin/env bash
# Takes the store screenshots on a running emulator: installs the debug APK, loads the invented demo
# documents (DemoActivity), and photographs the eight store screens in Ukrainian and in English into
# fastlane/.../phoneScreenshots, numbered in the order people see them: the shelf, a Word document,
# the document inspector, a book with marked passages, reading aloud, the shelf at night (the default
# Beeswax and Spruce themes), the themes, About. (They are taken in a different order: the book is
# opened first, so the shelf shows it under «Reading now».)
# Then, for review only (review/, never in the store): a narrow phone with a large font and a tablet.
#   bash scripts/screenshots/shoot.sh path/to/app-debug.apk
set -euo pipefail
APK="$1"; PKG=ua.hramota; HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$HERE/../.."
TMP="$(mktemp -d)"

adb install -r "$APK" >/dev/null
# A tidy status bar: fixed clock, full battery, no notifications.
adb shell settings put global sysui_demo_allowed 1
demo() { adb shell am broadcast -a com.android.systemui.demo -e command "$@" >/dev/null; }
# 24-hour time, so the clock reads 14:05 in English too
adb shell settings put system time_12_24 24
demo enter; demo clock -e hhmm 1405; demo battery -e level 100 -e plugged false
demo network -e wifi show -e level 4; demo network -e mobile show -e level 4; demo notifications -e visible false

dump() { adb shell rm -f /sdcard/ui.xml >/dev/null 2>&1 || true; rm -f "$TMP/ui.xml"; adb shell uiautomator dump /sdcard/ui.xml >/dev/null 2>&1 || true; adb pull /sdcard/ui.xml "$TMP/ui.xml" >/dev/null 2>&1 || true; }
# Taps the label; with a second argument, that many pixels above it (a cover above its title)
tap() {
  for i in 1 2 3 4 5; do
    dump
    if XY=$(python3 "$HERE/find.py" "$TMP/ui.xml" "$1"); then
      adb shell input tap ${XY% *} $(( ${XY#* } - ${2:-0} )); sleep 2; return 0
    fi
    sleep 2
  done
  echo "::error::'$1' not found on screen"; grep -o 'text="[^"]\{1,40\}\|content-desc="[^"]\{1,40\}' "$TMP/ui.xml" | head -40 || true
  adb exec-out screencap -p > "$OUT/missing.png" || true; return 1
}
shot() { sleep 2; adb exec-out screencap -p > "$OUT/$1.png"; echo "shot $LANG_DIR/$1"; }
up() { adb shell input swipe 540 1900 540 $((1900 - ${UP_DY:-1000})) 800; sleep 2; }
# Scrolls until the label is on screen, then brings it up near the top.
to_top() {  # label [target y]
  local TARGET="${2:-380}"
  for i in $(seq 1 ${MAX_UP:-15}); do
    dump
    if XY=$(python3 "$HERE/find.py" "$TMP/ui.xml" "$1"); then
      Y=${XY#* }
      # Too near the bottom edge: a drag from there is the system's «Home» gesture, so scroll first
      if [ "$Y" -gt 2000 ]; then up; continue; fi
      if [ "$Y" -gt $((TARGET + 40)) ]; then adb shell input swipe 540 "$Y" 540 "$TARGET" 1500; fi
      sleep 2; return 0
    fi
    up
  done
  adb exec-out screencap -p > "$OUT/missing.png" || true
  grep -o 'text="[^"]\{1,40\}' "$TMP/ui.xml" | head -40 || true
  echo "::error::'$1' not found while scrolling"; return 1
}
back() { adb shell input keyevent KEYCODE_BACK; sleep 2; }
start_app() { adb shell am force-stop $PKG; adb shell am start -W -n $PKG/.MainActivity >/dev/null; sleep 6; }
# The home screen opens on «Recent»: the shelf is the other tab (six demo documents)
shelf() { tap "$(s ${RES:-values} shelf | sed 's/%1$d/6/')"; }
# Turns the book's pages forward
next_page() { adb shell input swipe 900 1300 150 1300 300; sleep 2; }

s() { grep -o "name=\"$2\">[^<]*" "$ROOT/app/src/main/res/$1/strings.xml" | cut -d'>' -f2 | sed "s/\\\\'/'/g"; }

run() {
  local LOCALE="$1" RES="$3" BOOK="$4" PLAN="$5" LEASE="$6"; LANG_DIR="$2"
  OUT="$ROOT/fastlane/metadata/android/$LANG_DIR/images/phoneScreenshots"
  rm -rf "$OUT"; mkdir -p "$OUT"
  adb shell am force-stop $PKG
  # The whole phone in this language, as people have it (a restart of the Android framework).
  adb root >/dev/null; sleep 3
  adb shell "setprop persist.sys.locale $LOCALE; setprop ctl.restart zygote"
  sleep 10; adb wait-for-device
  for i in $(seq 1 60); do [ "$(adb shell getprop sys.boot_completed | tr -d '\r')" = 1 ] && break; sleep 3; done
  sleep 15
  demo enter; demo clock -e hhmm 1405; demo notifications -e visible false
  adb shell cmd uimode night no >/dev/null
  adb shell am start -W -n $PKG/.DemoActivity >/dev/null
  sleep 8; start_app; shelf
  # The book: a few pages in, where the marked passages are
  tap "$BOOK" 150; sleep 4; next_page; shot 04_book
  # Reading aloud a page further on, so the book stays under «Reading now» afterwards
  next_page; tap "$(s $RES more)"; tap "$(s $RES read_aloud_start)"; sleep 6; shot 05_read_aloud
  tap "$(s $RES read_stop)" || true; back
  start_app; shelf; shot 01_home
  tap "$PLAN" 150; sleep 4; shot 02_document; back
  tap "$LEASE" 150; sleep 4; tap "$(s $RES insp_more)"; shot 03_inspector
  tap "$(s $RES insp_close)" || true; back; shelf
  # The same shelf at night: the app follows the phone, in the Spruce theme
  adb shell cmd uimode night yes >/dev/null; start_app; shelf; shot 06_home_night
  adb shell cmd uimode night no >/dev/null; start_app
  tap "$(s $RES settings)"; to_top "$(s $RES settings_look)" 420; shot 07_themes
  to_top "$(s $RES settings_about)" 460; shot 08_about
}

# For review: a narrow phone with a large font, and a tablet by day and at night.
review() {
  local RES=values BOOK="$1" PLAN="$2"
  OUT="$ROOT/review"; rm -rf "$OUT"; mkdir -p "$OUT"
  adb shell settings put system font_scale 1.3; adb shell wm density 480   # about 360 dp wide
  start_app; shelf || true; shot narrow_big_font_home
  tap "$(s $RES settings)" || true; shot narrow_big_font_settings; back
  adb shell settings put system font_scale 2.0; start_app; shelf || true; shot narrow_font_2x_home
  adb shell settings put system font_scale 1.0; adb shell wm size 1600x2560; adb shell wm density 320
  start_app; shelf || true; shot tablet_home
  tap "$PLAN" 150 || true; sleep 4; shot tablet_document; back
  adb shell cmd uimode night yes >/dev/null; start_app; shelf || true; shot tablet_home_night
  adb shell cmd uimode night no >/dev/null
  adb shell wm size 2560x1600; start_app; shelf || true; shot tablet_landscape_home
  adb shell wm size reset; adb shell wm density reset
}

run uk-UA uk values-uk "Сад над рікою" "План ремонту кухні" "Договір оренди (чернетка)"
run en-US en-US values "The Garden above the River" "Kitchen renovation plan" "Lease agreement (draft)"
LANG_DIR=review review "The Garden above the River" "Kitchen renovation plan"
