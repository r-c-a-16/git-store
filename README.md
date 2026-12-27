<div align="center">

# Git Store

**متجر تطبيقات مفتوحة المصدر، واجهته موقع وملفاته من GitHub**

An app store for GitHub Releases · Une boutique d'applications basée sur GitHub Releases

### [🌐 افتح المتجر · Open the store · Ouvrir](https://r-c-a-16.github.io/git-store/)

<img src="docs/home.png" width="32%" alt="الصفحة الرئيسية"> <img src="docs/app.png" width="32%" alt="صفحة التطبيق"> <img src="docs/dark.png" width="32%" alt="الوضع الداكن">

</div>

## المميزات
- تطبيقات ويندوز وماك ولينكس وأندرويد، تُحمَّل مباشرة من GitHub
- العربية والإنجليزية والفرنسية، مع وضع فاتح وداكن
- بحث وتصنيفات ومفضلة
- اكتشاف تطبيقات جديدة كل 6 ساعات، ولوحة تحكم للإضافة والحذف
- بدون سيرفر وبدون قاعدة بيانات

## English
Browse, search and download open-source apps from GitHub Releases. Static site, updated by GitHub Actions. Auto-discovered apps are marked and **not reviewed**.

## Français
Parcourez et téléchargez des applications open source depuis GitHub Releases. Site statique mis à jour par GitHub Actions. Les applications ajoutées automatiquement **ne sont pas vérifiées**.

## أنشئ متجرك
1. اعمل Fork للمستودع.
2. من Settings ثم Pages اختر Source: GitHub Actions.
3. من تبويب Actions فعّل سير العمل وشغّله.
4. عدّل `apps.json`، واحذف محتوى `found.json` و `state.json` إن أردت البدء من جديد.
5. غيّر روابط المطور في `index.html`، واسم المستودع في `admin.html`.

## الملفات
| الملف | وظيفته |
|---|---|
| `index.html` | المتجر |
| `admin.html` | لوحة التحكم |
| `apps.json` | التطبيقات المضافة يدوياً |
| `discover.py` | البحث الآلي |
| `update.py` | جلب آخر الإصدارات |
| `blocked.json` | التطبيقات المحظورة |

## المطور · Developer
**Ricardo** — [Telegram](https://t.me/r_c_a16) · [X](https://x.com/r_c_a_16) · [Facebook](https://www.facebook.com/share/1A414X3Rw9/)

## الرخصة
[MIT](LICENSE). كل تطبيق في المتجر يخضع لرخصة أصحابه.
