# Безпека · Security

**Українською**

**Як повідомити про вразливість.** Приватно, через GitHub: вкладка Security → «Report a vulnerability» у цьому репозиторії. Будь ласка, не пишіть про вразливість у звичайних Issues, поки її не виправлено.

**Строки.**
- Підтвердження, що звіт отримано, — протягом 3 днів.
- Критичну вразливість (доступ до чужих даних, обхід захисту, підроблене оновлення) виправляю протягом 7 днів.
- Решту — у найближчому випуску.

**Що підтримується.** Лише остання версія з [Releases](https://github.com/marybezuhla/hramota/releases/latest). Виправлення виходять новою версією; старі не оновлюються.

**Мінімальна версія Android — 12** (API 31): кольори телефона (Material You) працюють з Android 12, і сховище під замком спирається на ключ, що відкривається блокуванням екрана; одна межа простіша для перевірки, ніж дві.

**Як перевірити, що APK справжній.** Сертифікат підпису має SHA-256 `01:AD:19:74:BE:98:AD:F3:0F:05:FB:7E:82:0E:18:5F:E2:72:E8:74:6D:77:50:64:65:F8:4F:68:12:87:7E:BD`. Перевірка: `apksigner verify --print-certs hramota-<версія>.apk` (apksigner є в Android SDK Build Tools).

---

**In English**

**How to report a vulnerability.** Privately, through GitHub: the Security tab → Report a vulnerability in this repository. Please do not describe it in public Issues until it is fixed.

**Timelines.**
- Receipt is confirmed within 3 days.
- A critical vulnerability (access to someone's data, bypassing protection, a forged update) is fixed within 7 days.
- Others in the next release.

**Supported versions.** Only the latest one in [Releases](https://github.com/marybezuhla/hramota/releases/latest). Fixes come as a new version; older ones are not updated.

**Minimum Android version: 12** (API 31). The phone's colours (Material You) need Android 12, and locked storage relies on a key opened by the screen lock; one floor is simpler to test than two.

**How to check that an APK is genuine.** The signing certificate's SHA-256 is `01:AD:19:74:BE:98:AD:F3:0F:05:FB:7E:82:0E:18:5F:E2:72:E8:74:6D:77:50:64:65:F8:4F:68:12:87:7E:BD`. Check: `apksigner verify --print-certs hramota-<version>.apk` (apksigner comes with the Android SDK Build Tools).
