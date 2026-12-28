# Plena Legal Site

Static legal pages for Plena by Meroviq. GitHub Pages deploys `public/` on pushes to `main` through `.github/workflows/pages.yml`. CNAME remains `plena.meroviq.com`.

| Document | Current version | Document date | Languages |
| --- | --- | --- | --- |
| Privacy | 1.5 | December 26, 2026 | KO / EN / ES / FR / PT-BR / DE / JA / ID / HI / BN-BD / MR-IN / TE-IN / TA-IN / TR / VI |
| Terms | 1.5 | December 26, 2026 | KO / EN / ES / FR / PT-BR / DE / JA / ID / HI / BN-BD / MR-IN / TE-IN / TA-IN / TR / VI |
| Licenses | 1.3 | December 26, 2026 | KO / EN / ES / FR / PT-BR / DE / JA / ID / HI / BN-BD / MR-IN / TE-IN / TA-IN / TR / VI |

Stable public URLs: https://plena.meroviq.com/privacy, https://plena.meroviq.com/terms, https://plena.meroviq.com/licenses.
Entry pages use the browser language (`ko`, `es`, `fr`, `pt`, `de`, `ja`, `id`, `hi`, `bn`, `mr`, `te`, `ta`, `tr`, `vi`, otherwise `en`). `?lang=id` (or `ko` / `en` / `es` / `fr` / `pt` / `de` / `ja` / `hi` / `bn` / `mr` / `te` / `ta` / `tr` / `vi`) selects a language; `?choose` leaves the accessible manual selector visible. Translated document links remain in the selected language. Previous published Privacy 1.0/1.1 and Terms 1.0 pages are unchanged; the original bilingual Licenses 1.0 page is preserved at `/licenses/v1.0/`. The unpublished Spanish Terms 1.0 draft was superseded by 1.1 and removed.

## Dependency baseline

App HEAD: `35596b94258d3d7c6b6e628685fc4c53a178656c`.
Audit: October 26, 2026. User-supplied `DEPENDENCY_INVENTORY.md` and `inventory.json` from `plena-spanish-integration-20261026/dependency-inventory` are the dependency source of truth. No app repository files are modified by this site.

`public/licenses/data/inventory.json` is the normalized runtime/native inventory (134 Dart runtime entries, 123 Android entries including desugaring, three Swift packages), plus audited SDK/font notices. Original texts are deduplicated under `public/licenses/texts/` and keep content SHA-256 filenames. Fonts reused from the existing Legal audit were accepted only after matching exact Plena font hashes. `scripts/render-licenses.py` regenerates the thirteen Licenses 1.1 pages from that data. Do not translate upstream license originals or relabel Google SDK binaries as open-source Flutter plugins.

Validation: `python3 tests/validate.py`. It checks local links, dates, versions, inventory parity and original text hashes; browser locale routing, mobile layout, public HTTP and Pages deployment are also checked before completion.

Contact: plena@meroviq.com

## French translation (October 27, 2026)

French Privacy 1.2, Terms 1.1 and Licenses 1.1 translate the existing current policies. Their policy versions and effective dates remain unchanged; October 27 is the translation publication date, not a new policy effective date. Original third-party license texts, audited dependency versions and published archives are preserved. `scripts/licenses-fr.json` extends the existing notices renderer. No French-specific jurisdiction, rights, obligations or governing-law clause has been added. App French implementation and validation are separate from this Legal translation.

## Brazilian Portuguese translation (October 28, 2026)

Privacy 1.2, Terms 1.1 and Licenses 1.1 now include plain Brazilian Portuguese at `/privacy/pt/v1.2/`, `/terms/pt/v1.1/` and `/licenses/pt/v1.1/`. HTML language is `pt-BR`; browser `pt`, `pt-BR` and `pt-PT` use this same Brazilian translation, not a separate European translation. `?lang=pt-BR` works with the existing selector. Policy versions/effective dates, existing translations, archives and dependency evidence are unchanged. No Brazil-specific jurisdiction, rights, obligations or legal claims have been added. `scripts/licenses-pt.json` reuses the existing renderer. App Portuguese implementation is separate; this website does not certify an updated app binary.

## German translation (October 28, 2026)

Privacy 1.2, Terms 1.1 and Licenses 1.1 are available at `/privacy/de/v1.2/`, `/terms/de/v1.1/` and `/licenses/de/v1.1/`. Standard German uses the same informal address as the app. Browser `de`, `de-DE`, `de-AT` and `de-CH` use the shared German text; no jurisdiction-specific edition is implied. `?lang=de` explicitly selects it. Policy versions/effective dates, all five prior translations, archives, CNAME and dependency evidence remain unchanged. No German-specific governing law, collection purpose, legal basis or rights provision has been added. `scripts/licenses-de.json` reuses the existing renderer. App German implementation and Legal-link integration are separate from this website translation.

## Japanese translation (October 28, 2026)

Privacy 1.2, Terms 1.1 and Licenses 1.1 add standard Japanese at `/privacy/ja/v1.2/`, `/terms/ja/v1.1/` and `/licenses/ja/v1.1/`. Browser `ja`, `ja-JP` and other Japanese regional tags share this text; `?lang=ja` explicitly selects it. Policy versions and effective dates remain unchanged, as do existing translations, archives, dependency records and original license texts. No Japan-specific governing law, obligations, collection purpose or rights have been added. `scripts/licenses-ja.json` reuses the existing notices renderer. The license audit still describes app commit `35596b9`, not an unverified newer app binary. App Japanese implementation and Legal-link integration are separate.

## Indonesian translation (October 28, 2026)

Privacy 1.2, Terms 1.1 and Licenses 1.1 add Bahasa Indonesia at `/privacy/id/v1.2/`, `/terms/id/v1.1/` and `/licenses/id/v1.1/`. Browser `id` and `id-ID`, and explicit `?lang=id`, use this translation. Policy dates, versions, prior translations, archives and dependency evidence stay unchanged. No Indonesian jurisdiction-specific provisions or obligations are added. The existing renderer uses `scripts/licenses-id.json`; the license audit still describes app commit `35596b9`. App integration is separate.

## Hindi translation (October 29, 2026)

Privacy 1.2, Terms 1.1 and Licenses 1.1 add Hindi at `/privacy/hi/v1.2/`, `/terms/hi/v1.1/` and `/licenses/hi/v1.1/`. Browser `hi` / `hi-IN` and explicit `?lang=hi-IN` use the shared Hindi text. Existing policy versions, effective dates, archives, audited inventory and original third-party texts remain unchanged. No India-specific legal obligations, jurisdiction or rights are added. The dependency baseline remains app commit `35596b9`; this translation does not certify a newer binary. The existing renderer uses `scripts/licenses-hi.json`. App locale selection and Legal-link integration are separate.

## Bengali translation (November 4, 2026)

Privacy 1.2, Terms 1.1 and Licenses 1.1 add Bangladeshi Bengali at `/privacy/bn/v1.2/`, `/terms/bn/v1.1/` and `/licenses/bn/v1.1/`. HTML language is `bn-BD`. Browser `bn`, `bn-BD`, `bn-IN` and explicit `?lang=bn-BD` use the shared Bengali text; this does not create a separate Indian legal edition. Existing policy versions, effective dates, nine prior policy bodies, archives, audited inventory and original third-party texts are unchanged. No Bangladesh-specific governing law, obligations or rights are added. The dependency baseline remains app commit `35596b9`; this translation does not certify a newer binary. The existing renderer uses `scripts/licenses-bn.json`. App language implementation and Legal-link integration remain separate.

## Marathi translation (November 4, 2026)

Privacy 1.2, Terms 1.1 and Licenses 1.1 add Marathi at /privacy/mr/v1.2/, /terms/mr/v1.1/ and /licenses/mr/v1.1/. HTML language is mr-IN; browser mr / mr-IN and explicit ?lang=mr-IN use the shared Marathi text. Policy versions, effective dates, ten prior document bodies, archives, CNAME, audited inventory and original license texts remain unchanged. No India-specific governing law, obligations or rights are added. The dependency baseline remains app commit 35596b9; this translation does not certify a newer binary. scripts/licenses-mr.json extends the existing notices renderer. App Marathi support and Legal-link integration are separate.

## Telugu translation (November 4, 2026)

Privacy 1.2, Terms 1.1 and Licenses 1.1 add Telugu at /privacy/te/v1.2/, /terms/te/v1.1/ and /licenses/te/v1.1/. HTML language is te-IN; browser te / te-IN and explicit ?lang=te-IN use the shared Telugu text. Existing policy versions, effective dates, eleven prior document bodies, archives, CNAME, audited inventory and original license texts are preserved. No India-specific governing law, obligations or rights are added. The dependency baseline remains app commit 35596b9; this translation does not certify a newer binary. scripts/licenses-te.json reuses the existing renderer. App Telugu support and Legal-link integration are separate.

## Tamil translation (November 4, 2026)

Privacy 1.2, Terms 1.1 and Licenses 1.1 add Tamil at `/privacy/ta/v1.2/`, `/terms/ta/v1.1/` and `/licenses/ta/v1.1/`. HTML language is `ta-IN`; browser `ta`, `ta-IN`, `ta-LK`, `ta-SG`, `ta-MY` and explicit `?lang=ta-IN` use the shared Tamil text, without creating jurisdiction-specific editions. Existing policy versions, effective dates, twelve prior document bodies, archives, CNAME, audited inventory and original license texts are preserved. No new jurisdiction, obligations or rights are added. The dependency baseline remains app commit `35596b9`; this translation does not certify a newer binary. `scripts/licenses-ta.json` reuses the existing renderer. App Tamil support and actual in-app Legal-link verification are separate.

## Privacy 1.3 (November 16, 2026)

Section 11 describes backup creation and restoration in Plena for iOS 1.0.0. The existing privacy URL and language selector resolve to 1.3 in all thirteen languages. The version 1.2 archives remain available at their published URLs.

## Terms 1.2 (November 17, 2026)

The terms identify Google Maps features and content and link to the applicable Google Maps End User Additional Terms of Service and Google Privacy Policy in all thirteen languages. The stable terms URL serves version 1.2. Version 1.1 remains available at its published URLs.

## Online place search (November 18, 2026)

Privacy 1.4, Terms 1.3 and Licenses 1.2 cover Geoapify-enabled versions in all thirteen languages. The dependency inventory and its audit date are carried forward. Earlier versions retain their published URLs.

## Terms 1.4 (November 20, 2026)

Section 7 describes the free features of Plena 1.0.0 (build 13) on Android and iOS. Section 16 identifies the law of the Republic of Korea and preserves mandatory consumer protections and the right to bring a claim locally where applicable. The previous Terms 1.3 remain available in all thirteen languages.


## Turkish translation (December 26, 2026)

The latest Privacy 1.4, Terms 1.4 and Licenses 1.2 documents include Turkish at `/privacy/tr/v1.4/`, `/terms/tr/v1.4/` and `/licenses/tr/v1.2/`. Browser `tr`, `tr-TR` and explicit `?lang=tr` select these pages. Other language selectors link to the same policy versions. Earlier versions are linked in English; the new translation does not create historical Turkish editions. Policy text, dates, the existing dependency audit and original license notices are preserved. No Türkiye-specific legal provisions or new data practices are introduced. The existing 1.1 license renderer remains an archive generator; the new static page follows the current 1.2 English notice, retaining the existing audited inventory. Actual public deployment requires separate approval.


## Current app functionality revision (December 26, 2026; pending publication)

All fourteen languages receive Privacy 1.5, Terms 1.5 and Licenses 1.3. The stable entry URLs and current language navigation point to the new documents. The previous policy pages, original audited inventory and notices are retained. The privacy and terms revisions reflect free access without trial or purchase, legacy Pro badges, store purchase/update checks, manual and optional scheduled backups with attachments, the unencrypted portable backup format and legacy encrypted restore limitations, and on-screen notification/widget visibility. Privacy also clarifies derived place-search terms. Existing jurisdiction and mandatory consumer-rights clauses are unchanged.

Licenses 1.3 supplements the original October 26 audit with the Android 1.0.0 build 16 release AAB dependency metadata (124 records, 122 unchanged and two newly identified Play Core components). The separate desugaring dependency remains documented. Dart and iOS Swift dependency locks were checked against the prior audit, with no version changes. The new inventory, `public/licenses/data/inventory-v1.3.json`, preserves all 265 prior records and adds app-update 2.1.0 and core-common 2.0.3; their original notices come from binary AARs whose hashes match the released dependency metadata. Evidence hashes and verification scope are recorded in the inventory. This is not a fresh release binary certification. No jurisdiction-specific provisions, new subscriptions or new data-processing features are introduced by this document revision. Publication requires separate approval.


## Vietnamese translation (December 27, 2026)

Vietnamese is available at `/privacy/vi/v1.5/`, `/terms/vi/v1.5/` and `/licenses/vi/v1.3/`. Browser `vi` and `vi-VN`, and explicit `?lang=vi`, select these pages. The December 26 document dates, governing law, audited dependencies and original license notices remain unchanged. Previously published documents stay available. Links to older versions open the published English archives.

## Malay translation (December 28, 2026)

Bahasa Melayu is available at `/privacy/ms/v1.5/`, `/terms/ms/v1.5/` and `/licenses/ms/v1.3/`. Browser locales `ms` and `ms-MY`, and explicit `?lang=ms`, select the Malay documents. The December 26 document dates, governing law, audited dependency inventory and original license notices remain unchanged. Links to earlier versions open the published English archives.
