# এডিট গাইড

## একবারের সেটআপ
1. GitHub-এ **public** রিপোজিটরি বানাও। নাম হতে হবে `<তোমার-ইউজারনেম>.github.io` (যেমন `samiahmeddigital.github.io`)।
2. এই ফোল্ডারের সব ফাইল ওই রিপোতে আপলোড করো (branch: `main`)।
3. Settings → Pages → Source: **GitHub Actions** সিলেক্ট করো।
4. `content/settings.json` এ `site_url` তোমার আসল URL দাও (যেমন `https://samiahmeddigital.github.io`)।
5. ফর্মের জন্য https://web3forms.com এ তোমার ইমেইল দিয়ে access key নাও, `web3forms_key` এ বসাও।
6. Google Search Console → URL prefix property → HTML tag verification code `google_site_verification` এ বসাও। তারপর `https://.../sitemap.xml` সাবমিট করো।

## নতুন ব্লগ পোস্ট
`content/blog/` এ `YYYY-MM-DD-slug.md` ফাইল বানাও (আগের দুটো কপি করে নাও)। Commit করলে ১-২ মিনিটে লাইভ। `draft: true` দিলে লুকানো থাকবে।

## পেজ কনটেন্ট
- সার্ভিস: `content/services.json`
- FAQ: `content/faq.json`
- Results স্লাইডার: `content/results.json` + ছবি `assets/results/`
- নিজের CSS: `assets/custom.css`
- হোম/About এর টেক্সট এখনো `generator/build_site.py` এ (দ্বিতীয় ধাপে JSON এ নেওয়া যাবে)।

## ডোমেইন বদলালে (samiahmedgrowth.com)
`settings.json` এ `custom_domain` ও `site_url` বদলাও, DNS সেট করো, Pages সেটিংসে Custom domain দাও, Search Console এ নতুন property যোগ করো।
