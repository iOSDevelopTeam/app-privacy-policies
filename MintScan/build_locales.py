#!/usr/bin/env python3
"""Generate MintScan site pages for the seven additional interface languages."""
from __future__ import annotations

from pathlib import Path

from legal_i18n import PRIVACY, TERMS

ROOT = Path(__file__).resolve().parent
SITE = "https://justdoios.top/MintScan"

LOCALES = [
    ("zh-Hans", "zh-CN", "简体中文", "index.html", "privacy-policy.html", "support.html", "terms-of-use.html"),
    ("zh-Hant", "zh-Hant", "繁體中文", "index-zh-Hant.html", "privacy-policy-zh-Hant.html", "support-zh-Hant.html", "terms-of-use-zh-Hant.html"),
    ("en", "en", "English", "index-en.html", "privacy-policy-en.html", "support-en.html", "terms-of-use-en.html"),
    ("ja", "ja", "日本語", "index-ja.html", "privacy-policy-ja.html", "support-ja.html", "terms-of-use-ja.html"),
    ("ko", "ko", "한국어", "index-ko.html", "privacy-policy-ko.html", "support-ko.html", "terms-of-use-ko.html"),
    ("de", "de", "Deutsch", "index-de.html", "privacy-policy-de.html", "support-de.html", "terms-of-use-de.html"),
    ("fr", "fr", "Français", "index-fr.html", "privacy-policy-fr.html", "support-fr.html", "terms-of-use-fr.html"),
    ("es", "es", "Español", "index-es.html", "privacy-policy-es.html", "support-es.html", "terms-of-use-es.html"),
    ("pt-BR", "pt-BR", "Português", "index-pt-BR.html", "privacy-policy-pt-BR.html", "support-pt-BR.html", "terms-of-use-pt-BR.html"),
]

COPY = {
    "zh-Hant": {
        "brand": "薄荷掃描",
        "title": "薄荷掃描 · 本機文件掃描與整理",
        "desc": "薄荷掃描是 iPhone 上的文件掃描 App：拍照找邊、矯正增強、辨識文字、匯出 PDF。掃描檔保存在本機，無需註冊。",
        "skip": "跳到正文",
        "nav_features": "功能",
        "nav_help": "說明",
        "nav_privacy": "隱私權政策",
        "nav_terms": "使用條款",
        "nav_home": "首頁",
        "lang": "語言",
        "meta": "iPhone · 介面支援 9 種語言",
        "h1": "紙上的文件，<br>掃進手機裡。",
        "lead1": "薄荷掃描幫你把紙本文件拍成清楚的掃描檔：自動找邊、透視矯正、去陰影增強，再整理成多頁文件，匯出 PDF 或圖片。",
        "lead2": "掃描檔、辨識文字和簽名都存在這台裝置上。不用註冊帳號，也不會上傳到我們的伺服器。",
        "download": "在 App Store 下載",
        "require": "免費下載 · 需要 iOS 18.0 或更高版本",
        "fig1": "文件庫：資料夾與掃描檔",
        "alt1": "薄荷掃描文件庫",
        "use_h": "怎麼用",
        "use_p": "拍、整、匯，三件事。",
        "m1": "拍", "h_scan": "拍照掃描，或從相簿匯入",
        "scan": ["即時顯示文件邊框，穩定後可自動拍照，支援連拍多頁。", "相簿匯入同樣會找邊、矯正和套用濾鏡。", "證件、書籍、白板等模式依場景取景。"],
        "fig2": "掃描檔閱讀與整理",
        "m2": "整", "h_org": "矯正、增強、整理多頁",
        "org": ["透視拉正；原圖 / 增強 / 灰階 / 黑白濾鏡。", "四角可手動微調；頁面可排序、刪除、重拍、追加。", "資料夾整理，可依標題和辨識文字搜尋。"],
        "m3": "匯", "h_exp": "匯出 PDF、圖片，在本機分享",
        "exp": ["免費匯出 PDF、JPG、長圖，可用系統分享面板送出。", "可選證件防盜浮水印、PDF 開啟密碼；支援本機完整備份（ZIP）。", "簽名、標註、隱私遮擋可直接使用。"],
        "fig3": "匯出 PDF 與圖片",
        "pro_h": "薄荷 Pro",
        "pro_p": "掃描與匯出免費；進階整理按需開通。",
        "pro_item": "可選升級",
        "pro": ["每天可免費複製 5 頁辨識文字；Pro 不限次數。", "校對、重新辨識、可搜尋 PDF、轉 Word / Excel / PPT、編輯原文、文件翻譯。", "證件照去背與預覽免費，儲存或匯出需 Pro。", "方案：年訂閱（符合資格時含 7 天試用）或終身買斷。購買由 Apple 處理。"],
        "fig4": "薄荷 Pro",
        "priv_h": "隱私",
        "priv_p": "本機處理，不強迫註冊。",
        "priv": "沒有帳號體系，沒有自有業務伺服器，也不接入廣告 SDK。購買由 Apple 處理，權益經 RevenueCat 校驗；掃描檔仍只留在本機。",
        "footer": "薄荷掃描 · 適用於 iPhone，需要 iOS 18.0 或更高版本",
        "mail": "來信",
        "help_h": "使用說明",
        "help_lead": "下面是常被問到的問題。沒找到答案，請寫信到",
        "contact": "聯絡我們",
        "contact_p": "來信時請寫上裝置型號、系統版本、薄荷掃描版本（在「設定」頁），以及出問題前做了哪幾步。",
        "scan_h": "掃描與整理",
        "q1": "怎麼開始掃描？",
        "a1": "打開 App 後點掃描入口，對準紙本文件。螢幕上會顯示邊框；穩定後可以自動拍照，也可以手動快門。一次可以連拍多頁。",
        "q2": "找邊不準怎麼辦？",
        "a2": "拍完後進入調角，拖動四個角點再確認。背景雜亂時手動調角通常更穩。",
        "q3": "能從相簿匯入嗎？",
        "a3": "可以。匯入後同樣會走找邊、矯正和濾鏡流程。匯入使用系統照片選擇器，不會讀取整個相簿。",
        "q4": "哪些匯出格式免費？",
        "a4": "免費支援 PDF、JPG 和長圖，透過系統分享面板傳送。需要可搜尋 PDF、轉 Word / Excel / PPT 等進階功能時，使用薄荷 Pro。",
        "bak_h": "備份與 App 鎖",
        "q5": "怎麼備份？",
        "a5": "在設定裡可以建立本機完整備份（未加密 ZIP，含原件與辨識原文），建議存放在受保護的位置。目前版本未啟用跨裝置 iCloud 同步。",
        "q6": "App 鎖是做什麼的？",
        "a6": "開啟後，從背景回到 App 需要 Face ID / Touch ID 或裝置密碼。開啟期間，系統搜尋不會顯示文件內容。",
        "proq_h": "薄荷 Pro 與訂閱",
        "q7": "換了裝置，怎麼找回已購的 Pro？",
        "a7": "在新裝置上登入同一個 Apple 帳戶，打開會員頁或設定中的回復購買。",
        "q8": "怎麼取消年費訂閱？",
        "a8": "打開 iPhone「設定」→ 你的名字 →「訂閱」，選薄荷掃描，即可查看續訂日期或取消。試用期內取消不會扣款。",
        "q9": "買斷之後，年費還會繼續扣嗎？",
        "a9": "會。Apple 不會自動取消原來的年費訂閱。買斷後請到「訂閱」裡關掉自動續訂。",
        "q10": "退款",
        "a10": "退款由 Apple 處理，請到 reportaproblem.apple.com 申請。",
    },
    "ja": {
        "brand": "MintScan",
        "title": "MintScan · 端末内の書類スキャン",
        "desc": "MintScanはiPhoneの書類スキャナーです。撮影、傾き補正、文字認識、PDF書き出しに対応。ファイルは端末内に保存され、登録は不要です。",
        "skip": "本文へ",
        "nav_features": "機能",
        "nav_help": "ヘルプ",
        "nav_privacy": "プライバシー",
        "nav_terms": "利用規約",
        "nav_home": "ホーム",
        "lang": "言語",
        "meta": "iPhone · 画面表示は9言語",
        "h1": "紙の書類を、<br>端末の中へ。",
        "lead1": "MintScanは紙の書類をきれいなスキャンにします。端の検出、傾き補正、影の除去を行い、複数ページをPDFや画像として書き出せます。",
        "lead2": "スキャン、認識した文字、署名はこの端末に残ります。アカウントは不要で、開発者のサーバーへ送ることもありません。",
        "download": "App Storeでダウンロード",
        "require": "無料 · iOS 18.0以降",
        "fig1": "ライブラリ：フォルダとスキャン",
        "alt1": "MintScanのライブラリ",
        "use_h": "使い方",
        "use_p": "撮る、整える、書き出す。",
        "m1": "1", "h_scan": "カメラで撮るか、写真から読み込む",
        "scan": ["書類の枠を表示し、安定すると自動撮影できます。複数ページの連続撮影にも対応します。", "写真の読み込みでも、同じ切り抜きとフィルターを使います。", "身分証、本、ホワイトボードなど、場面ごとの撮影モードがあります。"],
        "fig2": "スキャンしたページを読む",
        "m2": "2", "h_org": "補正し、整え、ページを管理する",
        "org": ["傾き補正。オリジナル / 強調 / グレー / 白黒のフィルター。", "四隅は手動で直せます。並べ替え、削除、撮り直し、追加ができます。", "フォルダで整理し、タイトルや認識した文字で検索できます。"],
        "m3": "3", "h_exp": "PDFや画像を書き出し、端末から共有",
        "exp": ["PDF、JPG、長尺画像の書き出しは無料です。システムの共有シートから送れます。", "身分証の透かしとPDFの開封パスワードを付けられます。端末内の完全バックアップ（ZIP）にも対応します。", "署名、注釈、プライバシーの塗りつぶしが使えます。"],
        "fig3": "PDFと画像の書き出し",
        "pro_h": "MintScan Pro",
        "pro_p": "スキャンと書き出しは無料です。必要なときだけ追加機能を使えます。",
        "pro_item": "任意のアップグレード",
        "pro": ["認識した文字は1日5ページまで無料でコピーできます。Proでは回数制限がありません。", "校正、再認識、検索可能なPDF、Word / Excel / PPT変換、原文の編集、翻訳。", "証明写真の切り抜きとプレビューは無料です。保存と書き出しにはProが必要です。", "年額プラン（対象なら7日間の無料体験）または買い切り。購入はAppleが処理します。"],
        "fig4": "MintScan Pro",
        "priv_h": "プライバシー",
        "priv_p": "端末内で処理し、登録を求めません。",
        "priv": "アカウントも開発者のサーバーも広告SDKもありません。購入はAppleが処理し、権利はRevenueCatで確認します。スキャンは端末内に残ります。",
        "footer": "MintScan · iPhone向け、iOS 18.0以降",
        "mail": "連絡先",
        "help_h": "ヘルプ",
        "help_lead": "よくある質問です。見つからない場合は次の宛先へ書いてください。",
        "contact": "お問い合わせ",
        "contact_p": "端末の機種、iOSのバージョン、MintScanのバージョン（設定画面）、問題が起きるまでの操作を書いてください。",
        "scan_h": "スキャンと整理",
        "q1": "スキャンはどう始めますか？",
        "a1": "スキャンを開き、紙に向けます。枠が表示されます。安定したら自動撮影するか、シャッターを押します。続けて複数ページを撮れます。",
        "q2": "端がうまく取れないときは？",
        "a2": "撮影後に四隅を動かして確定します。背景が複雑なときは、手動のほうが安定します。",
        "q3": "写真から読み込めますか？",
        "a3": "できます。読み込み後も同じ切り抜きとフィルターを使います。システムの写真ピッカーを使うため、ライブラリ全体へのアクセスは求めません。",
        "q4": "無料で書き出せる形式は？",
        "a4": "PDF、JPG、長尺画像を、システムの共有シートから送れます。検索可能なPDFやWord / Excel / PPT変換はMintScan Proです。",
        "bak_h": "バックアップとアプリロック",
        "q5": "バックアップはどうしますか？",
        "a5": "設定から端末内の完全バックアップ（暗号化されていないZIP。原本と認識した文字を含む）を作成できます。保護された場所に保管してください。端末間のiCloud同期は、現在の版では有効になっていません。",
        "q6": "アプリロックは何をしますか？",
        "a6": "オンにすると、バックグラウンドから戻るときにFace ID / Touch IDまたはパスコードが必要です。オンのあいだ、システム検索に書類の内容は出ません。",
        "proq_h": "MintScan Proと定期購入",
        "q7": "機種変更後、Proを戻すには？",
        "a7": "同じApple Accountでサインインし、購入画面か設定の「購入を復元」を使います。",
        "q8": "年額プランの解約方法は？",
        "a8": "iPhoneの設定 → 自分の名前 → サブスクリプション → MintScan。無料体験中に解約すれば請求されません。",
        "q9": "買い切り後も年額は続きますか？",
        "a9": "自動では止まりません。買い切りのあと、サブスクリプションで年額の自動更新をオフにしてください。",
        "q10": "返金",
        "a10": "返金はAppleが扱います。reportaproblem.apple.com から申請してください。",
    },
}

# Remaining locales are filled below from compact translations.
COPY["ko"] = {
    **{k: v for k, v in COPY["ja"].items()},
    "brand": "MintScan",
    "title": "MintScan · 기기 안 문서 스캔",
    "desc": "MintScan은 iPhone 문서 스캐너입니다. 촬영, 기울기 보정, 문자 인식, PDF 내보내기를 지원합니다. 파일은 기기에 남고 가입이 필요 없습니다.",
    "skip": "본문으로",
    "nav_features": "기능", "nav_help": "도움말", "nav_privacy": "개인정보", "nav_terms": "이용 약관", "nav_home": "홈", "lang": "언어",
    "meta": "iPhone · 화면 언어 9개",
    "h1": "종이 문서를,<br>기기 안으로.",
    "lead1": "MintScan은 종이 문서를 깨끗한 스캔으로 만듭니다. 가장자리를 찾고, 기울기를 바로잡고, 그림자를 정리한 뒤 여러 페이지를 PDF나 이미지로 내보냅니다.",
    "lead2": "스캔, 인식한 글자, 서명은 이 기기에 남습니다. 계정이 필요 없고 개발자 서버로 보내지 않습니다.",
    "download": "App Store에서 다운로드", "require": "무료 · iOS 18.0 이상",
    "fig1": "보관함: 폴더와 스캔", "alt1": "MintScan 보관함",
    "use_h": "사용 방법", "use_p": "찍고, 정리하고, 내보내기.",
    "h_scan": "카메라로 찍거나 사진에서 가져오기",
    "scan": ["문서 테두리를 보여 주고, 안정되면 자동으로 찍을 수 있습니다. 여러 페이지를 이어서 찍을 수 있습니다.", "사진 가져오기도 같은 자르기와 필터를 사용합니다.", "신분증, 책, 화이트보드처럼 장면에 맞는 촬영 모드가 있습니다."],
    "fig2": "스캔한 페이지 보기",
    "h_org": "보정하고, 정리하고, 페이지 관리",
    "org": ["기울기 보정. 원본 / 강조 / 회색 / 흑백 필터.", "네 모서리를 직접 조정할 수 있습니다. 순서 변경, 삭제, 다시 찍기, 추가가 됩니다.", "폴더로 정리하고 제목이나 인식한 글로 검색할 수 있습니다."],
    "h_exp": "PDF나 이미지를 내보내고 기기에서 공유",
    "exp": ["PDF, JPG, 긴 이미지 내보내기는 무료입니다. 시스템 공유 시트로 보낼 수 있습니다.", "신분증 워터마크와 PDF 열기 암호를 넣을 수 있습니다. 기기 전체 백업(ZIP)도 지원합니다.", "서명, 주석, 개인정보 가리기를 사용할 수 있습니다."],
    "fig3": "PDF와 이미지 내보내기",
    "pro_p": "스캔과 내보내기는 무료입니다. 필요할 때만 추가 기능을 켭니다.",
    "pro_item": "선택 업그레이드",
    "pro": ["인식한 글은 하루 5페이지까지 무료로 복사할 수 있습니다. Pro는 제한이 없습니다.", "교정, 다시 인식, 검색 가능한 PDF, Word / Excel / PPT 변환, 원문 편집, 번역.", "증명사진 배경 제거와 미리보기는 무료입니다. 저장이나 내보내기는 Pro가 필요합니다.", "연간 구독(자격이 되면 7일 무료 체험) 또는 평생 이용권. 구매는 Apple이 처리합니다."],
    "priv_h": "개인정보", "priv_p": "기기에서 처리하고, 가입을 요구하지 않습니다.",
    "priv": "계정, 개발자 서버, 광고 SDK가 없습니다. 구매는 Apple이 처리하고 권한은 RevenueCat으로 확인합니다. 스캔은 기기에 남습니다.",
    "footer": "MintScan · iPhone용, iOS 18.0 이상", "mail": "문의",
    "help_h": "도움말", "help_lead": "자주 묻는 질문입니다. 답이 없으면 다음 주소로 보내 주세요.",
    "contact": "문의", "contact_p": "기기 모델, iOS 버전, MintScan 버전(설정 화면), 문제가 생기기 전 단계를 적어 주세요.",
    "scan_h": "스캔과 정리",
    "q1": "스캔은 어떻게 시작하나요?", "a1": "스캔을 열고 종이를 비춥니다. 테두리가 나타납니다. 안정되면 자동으로 찍거나 셔터를 누릅니다. 여러 페이지를 이어서 찍을 수 있습니다.",
    "q2": "가장자리가 맞지 않으면?", "a2": "촬영 후 네 모서리를 옮기고 확인합니다. 배경이 복잡하면 직접 맞추는 편이 더 안정적입니다.",
    "q3": "사진에서 가져올 수 있나요?", "a3": "가능합니다. 가져온 뒤에도 같은 자르기와 필터를 사용합니다. 시스템 사진 선택기를 쓰므로 전체 보관함 접근을 요구하지 않습니다.",
    "q4": "무료로 내보낼 수 있는 형식은?", "a4": "PDF, JPG, 긴 이미지를 시스템 공유 시트로 보낼 수 있습니다. 검색 가능한 PDF와 Word / Excel / PPT 변환은 MintScan Pro입니다.",
    "bak_h": "백업과 앱 잠금",
    "q5": "백업은 어떻게 하나요?", "a5": "설정에서 기기 전체 백업(암호화되지 않은 ZIP, 원본과 인식한 글 포함)을 만들 수 있습니다. 보호된 위치에 보관하세요. 기기 간 iCloud 동기화는 현재 버전에서 켜져 있지 않습니다.",
    "q6": "앱 잠금은 무엇을 하나요?", "a6": "켜면 백그라운드에서 돌아올 때 Face ID / Touch ID 또는 기기 암호가 필요합니다. 켜져 있는 동안 시스템 검색에 문서 내용이 나오지 않습니다.",
    "proq_h": "MintScan Pro와 구독",
    "q7": "기기를 바꾼 뒤 Pro를 어떻게 되돌리나요?", "a7": "같은 Apple 계정으로 로그인한 뒤 구매 화면이나 설정의 구입 항목 복원을 사용합니다.",
    "q8": "연간 구독은 어떻게 해지하나요?", "a8": "iPhone 설정 → 이름 → 구독 → MintScan. 무료 체험 중에 해지하면 요금이 청구되지 않습니다.",
    "q9": "평생 이용권을 사면 연간 결제가 멈추나요?", "a9": "자동으로 멈추지 않습니다. 평생 이용권 구매 후 구독에서 연간 자동 갱신을 끄세요.",
    "q10": "환불", "a10": "환불은 Apple이 처리합니다. reportaproblem.apple.com에서 신청하세요.",
}

def latin_pack(**kwargs):
    base = dict(COPY["ja"])
    base.update(kwargs)
    return base

COPY["de"] = latin_pack(
    title="MintScan · Dokumente auf dem Gerät scannen",
    desc="MintScan ist ein Dokumentenscanner für das iPhone: aufnehmen, Kanten finden, begradigen, Text erkennen und als PDF exportieren. Dateien bleiben auf dem Gerät, ohne Konto.",
    skip="Zum Inhalt", nav_features="Funktionen", nav_help="Hilfe", nav_privacy="Datenschutz", nav_terms="Nutzungsbedingungen", nav_home="Start", lang="Sprache",
    meta="iPhone · Oberfläche in 9 Sprachen",
    h1="Papier rein.<br>Saubere Scans raus.",
    lead1="MintScan macht aus Papier klare Seiten: Kantenerkennung, Perspektivenkorrektur, Schatten entfernen, mehrere Seiten ordnen und als PDF oder Bild exportieren.",
    lead2="Scans, erkannter Text und Unterschriften bleiben auf diesem Gerät. Kein Konto, kein Upload auf unsere Server.",
    download="Im App Store laden", require="Kostenlos · erfordert iOS 18.0 oder neuer",
    fig1="Bibliothek: Ordner und Scans", alt1="MintScan-Bibliothek",
    use_h="So geht’s", use_p="Aufnehmen, ordnen, exportieren.",
    h_scan="Mit der Kamera scannen oder Fotos importieren",
    scan=["Live-Kantenführung mit optionaler automatischer Aufnahme und mehreren Seiten.", "Fotoimporte nutzen denselben Zuschnitt und dieselben Filter.", "Modi für Ausweise, Bücher, Whiteboards und mehr."],
    fig2="Gescannte Seite im Leser",
    h_org="Begradigen, verbessern, Seiten verwalten",
    org=["Perspektivkorrektur; Original / Verbessert / Graustufen / Schwarzweiß.", "Ecken manuell anpassen; sortieren, löschen, neu aufnehmen oder ergänzen.", "Ordner sowie Suche nach Titel und erkanntem Text."],
    h_exp="PDF oder Bilder exportieren und lokal teilen",
    exp=["Kostenloser Export als PDF, JPG und langes Bild über das Teilen-Menü.", "Optionale Ausweis-Wasserzeichen und PDF-Öffnungspasswörter; lokale Vollbackups als ZIP.", "Unterschriften, Anmerkungen und Schwärzungen sind enthalten."],
    fig3="PDF und Bilder exportieren",
    pro_p="Scannen und Export bleiben kostenlos. Zusätze nur, wenn Sie sie brauchen.",
    pro_item="Optionales Upgrade",
    pro=["Bis zu 5 Seiten erkannten Text pro Tag kostenlos kopieren; mit Pro ohne Limit.", "Korrektur, erneute OCR, durchsuchbares PDF, Word / Excel / PPT, Textbearbeitung, Übersetzung.", "Passfoto-Freistellen und Vorschau sind kostenlos; Speichern oder Export braucht Pro.", "Jahresabo (7 Tage Test, wenn berechtigt) oder einmaliger Kauf. Käufe laufen über Apple."],
    priv_h="Datenschutz", priv_p="Verarbeitung auf dem Gerät. Kein Kontozwang.",
    priv="Kein Kontosystem, kein eigener Server und keine Werbe-SDKs. Käufe laufen über Apple, Berechtigungen prüft RevenueCat. Scans bleiben auf dem Gerät.",
    footer="MintScan · Für iPhone, erfordert iOS 18.0 oder neuer", mail="Schreiben Sie an",
    help_h="Hilfe", help_lead="Häufige Fragen. Wenn etwas fehlt, schreiben Sie an",
    contact="Kontakt", contact_p="Bitte nennen Sie Gerätemodell, iOS-Version, MintScan-Version (unter Einstellungen) und die Schritte vor dem Problem.",
    scan_h="Scannen und ordnen",
    q1="Wie starte ich einen Scan?", a1="Öffnen Sie die Scan-Kamera und richten Sie sie auf die Seite. Die Kantenführung erscheint. Bei ruhiger Hand kann automatisch ausgelöst werden, sonst tippen Sie auf den Auslöser. Mehrere Seiten sind in einem Durchgang möglich.",
    q2="Die Kanten stimmen nicht", a2="Nach der Aufnahme die vier Ecken ziehen und bestätigen. Auf unruhigem Hintergrund sind manuelle Ecken oft zuverlässiger.",
    q3="Kann ich aus Fotos importieren?", a3="Ja. Importe nutzen denselben Zuschnitt und dieselben Filter. Die App verwendet die Systemauswahl und erhält keinen Zugriff auf die gesamte Mediathek.",
    q4="Welche Exporte sind kostenlos?", a4="PDF, JPG und langes Bild über das Teilen-Menü. Durchsuchbares PDF und Office-Umwandlung brauchen MintScan Pro.",
    bak_h="Backup und App-Sperre",
    q5="Wie sichere ich?", a5="Unter Einstellungen können Sie ein lokales Vollbackup erstellen (unverschlüsseltes ZIP mit Originalen und erkanntem Text). Bewahren Sie es an einem geschützten Ort auf. iCloud-Sync zwischen Geräten ist in der aktuellen Version nicht aktiv.",
    q6="Was macht die App-Sperre?", a6="Ist sie an, verlangt die Rückkehr aus dem Hintergrund Face ID / Touch ID oder den Gerätecode. Solange sie aktiv ist, zeigt die Systemsuche keine Dokumentinhalte.",
    proq_h="MintScan Pro und Abos",
    q7="Wie stelle ich Pro auf einem neuen Gerät wieder her?", a7="Mit demselben Apple Account anmelden und Käufe wiederherstellen auf der Kaufseite oder in den Einstellungen verwenden.",
    q8="Wie kündige ich das Jahresabo?", a8="iPhone-Einstellungen → Ihr Name → Abonnements → MintScan. Kündigung in der Testphase verhindert die Abbuchung.",
    q9="Stoppt der Jahresbeitrag nach dem Einmalkauf?", a9="Nicht automatisch. Schalten Sie die jährliche Verlängerung nach dem Kauf in den Abonnements aus.",
    q10="Erstattungen", a10="Erstattungen bearbeitet Apple unter reportaproblem.apple.com.",
)
COPY["fr"] = latin_pack(
    title="MintScan · Numérisation de documents sur l’appareil",
    desc="MintScan est un scanner de documents pour iPhone : prise de vue, bords, redressement, OCR et export PDF. Les fichiers restent sur l’appareil, sans compte.",
    skip="Aller au contenu", nav_features="Fonctions", nav_help="Aide", nav_privacy="Confidentialité", nav_terms="Conditions", nav_home="Accueil", lang="Langue",
    meta="iPhone · interface en 9 langues",
    h1="Le papier entre.<br>Le scan sort net.",
    lead1="MintScan transforme le papier en pages nettes : détection des bords, correction de perspective, ombres atténuées, pages multiples, puis export PDF ou image.",
    lead2="Les scans, le texte reconnu et les signatures restent sur cet appareil. Pas de compte, rien n’est envoyé à nos serveurs.",
    download="Télécharger dans l’App Store", require="Gratuit · nécessite iOS 18.0 ou version ultérieure",
    fig1="Bibliothèque : dossiers et scans", alt1="Bibliothèque MintScan",
    use_h="Utilisation", use_p="Capturer, ranger, exporter.",
    h_scan="Scanner avec l’appareil photo ou importer des photos",
    scan=["Guide de bords en direct, capture automatique possible, plusieurs pages d’affilée.", "Les imports photo utilisent le même recadrage et les mêmes filtres.", "Modes pour pièces d’identité, livres, tableaux et d’autres scènes."],
    fig2="Page scannée dans le lecteur",
    h_org="Redresser, améliorer, gérer les pages",
    org=["Correction de perspective ; original / amélioré / niveaux de gris / noir et blanc.", "Coins réglables à la main ; réordonner, supprimer, reprendre ou ajouter.", "Dossiers et recherche par titre ou texte reconnu."],
    h_exp="Exporter en PDF ou image et partager depuis l’appareil",
    exp=["Export PDF, JPG et image longue gratuit, via la feuille de partage.", "Filigrane d’identité et mot de passe d’ouverture du PDF facultatifs ; sauvegarde locale complète (ZIP).", "Signatures, annotations et masquage sont inclus."],
    fig3="Export PDF et images",
    pro_p="Le scan et l’export restent gratuits. Les extras s’activent seulement si vous en avez besoin.",
    pro_item="Mise à niveau facultative",
    pro=["Copie gratuite jusqu’à 5 pages de texte reconnu par jour ; Pro est illimité.", "Relecture, nouvelle OCR, PDF consultable, conversion Word / Excel / PPT, modification du texte, traduction.", "Le détourage et l’aperçu de photo d’identité sont gratuits ; l’enregistrement ou l’export demande Pro.", "Abonnement annuel (essai de 7 jours si éligible) ou achat unique. Les achats passent par Apple."],
    priv_h="Confidentialité", priv_p="Traitement sur l’appareil. Pas de compte obligatoire.",
    priv="Pas de compte, pas de serveur développeur, pas de SDK publicitaire. Les achats passent par Apple ; les droits sont vérifiés avec RevenueCat. Les scans restent sur l’appareil.",
    footer="MintScan · Pour iPhone, nécessite iOS 18.0 ou version ultérieure", mail="Écrire à",
    help_h="Aide", help_lead="Questions fréquentes. Sinon, écrivez à",
    contact="Contact", contact_p="Indiquez le modèle, la version d’iOS, la version de MintScan (dans Réglages) et les étapes avant le problème.",
    scan_h="Numérisation et rangement",
    q1="Comment démarrer un scan ?", a1="Ouvrez l’appareil de scan et visez la page. Le guide de bords apparaît. La capture peut être automatique si l’appareil est stable, sinon touchez le déclencheur. Plusieurs pages sont possibles d’affilée.",
    q2="Les bords sont faux", a2="Après la prise, déplacez les quatre coins puis confirmez. Sur un fond chargé, le réglage manuel est souvent plus sûr.",
    q3="Puis-je importer depuis Photos ?", a3="Oui. L’import utilise le même recadrage et les mêmes filtres. L’app passe par le sélecteur système et n’accède pas à toute la photothèque.",
    q4="Quels exports sont gratuits ?", a4="PDF, JPG et image longue via la feuille de partage. Le PDF consultable et la conversion Office demandent MintScan Pro.",
    bak_h="Sauvegarde et verrouillage",
    q5="Comment sauvegarder ?", a5="Créez une sauvegarde locale complète dans Réglages (ZIP non chiffré contenant les originaux et le texte reconnu), puis rangez-la dans un endroit protégé. La synchro iCloud entre appareils n’est pas activée dans la version actuelle.",
    q6="À quoi sert le verrouillage ?", a6="Une fois activé, le retour depuis l’arrière-plan demande Face ID / Touch ID ou le code de l’appareil. Tant qu’il est actif, la recherche système n’affiche pas le contenu des documents.",
    proq_h="MintScan Pro et abonnements",
    q7="Comment récupérer Pro sur un nouvel appareil ?", a7="Connectez-vous avec le même compte Apple, puis utilisez Restaurer les achats sur l’écran d’achat ou dans Réglages.",
    q8="Comment annuler l’abonnement annuel ?", a8="Réglages iPhone → votre nom → Abonnements → MintScan. Annuler pendant l’essai évite le prélèvement.",
    q9="L’achat unique arrête-t-il l’abonnement annuel ?", a9="Pas automatiquement. Après l’achat unique, désactivez le renouvellement annuel dans Abonnements.",
    q10="Remboursements", a10="Apple traite les remboursements sur reportaproblem.apple.com.",
)
COPY["es"] = latin_pack(
    title="MintScan · Escaneo de documentos en el dispositivo",
    desc="MintScan es un escáner de documentos para iPhone: captura, bordes, enderezado, OCR y exportación a PDF. Los archivos se quedan en el dispositivo, sin cuenta.",
    skip="Saltar al contenido", nav_features="Funciones", nav_help="Ayuda", nav_privacy="Privacidad", nav_terms="Términos", nav_home="Inicio", lang="Idioma",
    meta="iPhone · interfaz en 9 idiomas",
    h1="El papel entra.<br>El escaneo sale limpio.",
    lead1="MintScan convierte el papel en páginas claras: detecta bordes, corrige la perspectiva, reduce sombras, ordena varias páginas y exporta PDF o imagen.",
    lead2="Los escaneos, el texto reconocido y las firmas se quedan en este dispositivo. Sin cuenta y sin envío a nuestros servidores.",
    download="Descargar en el App Store", require="Gratis · requiere iOS 18.0 o posterior",
    fig1="Biblioteca: carpetas y escaneos", alt1="Biblioteca de MintScan",
    use_h="Cómo se usa", use_p="Capturar, ordenar, exportar.",
    h_scan="Escanear con la cámara o importar fotos",
    scan=["Guía de bordes en vivo, captura automática opcional y varias páginas seguidas.", "Las fotos importadas usan el mismo recorte y los mismos filtros.", "Modos para documentos de identidad, libros, pizarras y otras escenas."],
    fig2="Página escaneada en el lector",
    h_org="Enderezar, mejorar y gestionar páginas",
    org=["Corrección de perspectiva; original / mejorado / escala de grises / blanco y negro.", "Esquinas ajustables a mano; reordenar, borrar, repetir o añadir.", "Carpetas y búsqueda por título o texto reconocido."],
    h_exp="Exportar PDF o imágenes y compartir desde el dispositivo",
    exp=["La exportación a PDF, JPG e imagen larga es gratis, con la hoja de compartir.", "Marca de agua de identidad y contraseña de apertura del PDF opcionales; copia de seguridad local completa (ZIP).", "Firmas, anotaciones y ocultación de datos están incluidas."],
    fig3="Exportar PDF e imágenes",
    pro_p="El escaneo y la exportación siguen gratis. Los extras se activan solo si los necesitas.",
    pro_item="Mejora opcional",
    pro=["Copia gratis hasta 5 páginas de texto reconocido al día; Pro no tiene ese límite.", "Revisión, nuevo OCR, PDF con búsqueda, conversión a Word / Excel / PPT, edición del texto y traducción.", "El recorte y la vista previa de foto de carné son gratis; guardar o exportar requiere Pro.", "Suscripción anual (prueba de 7 días si corresponde) o compra única. Las compras las gestiona Apple."],
    priv_h="Privacidad", priv_p="Procesado en el dispositivo. Sin cuenta obligatoria.",
    priv="No hay cuentas, ni servidor propio, ni SDK de anuncios. Las compras las gestiona Apple y los derechos se validan con RevenueCat. Los escaneos se quedan en el dispositivo.",
    footer="MintScan · Para iPhone, requiere iOS 18.0 o posterior", mail="Escribe a",
    help_h="Ayuda", help_lead="Preguntas frecuentes. Si no encuentras la respuesta, escribe a",
    contact="Contacto", contact_p="Incluye el modelo, la versión de iOS, la versión de MintScan (en Ajustes) y los pasos anteriores al problema.",
    scan_h="Escaneo y organización",
    q1="¿Cómo empiezo un escaneo?", a1="Abre la cámara de escaneo y apunta a la página. Aparece la guía de bordes. Si el teléfono está estable puede capturar solo; si no, pulsa el disparador. Puedes hacer varias páginas seguidas.",
    q2="Los bordes no coinciden", a2="Después de capturar, mueve las cuatro esquinas y confirma. Con un fondo cargado, el ajuste manual suele ser más fiable.",
    q3="¿Puedo importar desde Fotos?", a3="Sí. La importación usa el mismo recorte y los mismos filtros. La app usa el selector del sistema y no accede a toda la fototeca.",
    q4="¿Qué exportaciones son gratis?", a4="PDF, JPG e imagen larga con la hoja de compartir. El PDF con búsqueda y la conversión a Office requieren MintScan Pro.",
    bak_h="Copia de seguridad y bloqueo",
    q5="¿Cómo hago una copia?", a5="Crea una copia local completa en Ajustes (ZIP sin cifrar con los originales y el texto reconocido) y guárdala en un lugar protegido. La sincronización de iCloud entre dispositivos no está activada en la versión actual.",
    q6="¿Qué hace el bloqueo de la app?", a6="Si está activo, al volver desde segundo plano pide Face ID / Touch ID o el código del dispositivo. Mientras está activo, la búsqueda del sistema no muestra el contenido de los documentos.",
    proq_h="MintScan Pro y suscripciones",
    q7="¿Cómo recupero Pro en un dispositivo nuevo?", a7="Inicia sesión con la misma cuenta de Apple y usa Restaurar compras en la pantalla de compra o en Ajustes.",
    q8="¿Cómo cancelo la suscripción anual?", a8="Ajustes del iPhone → tu nombre → Suscripciones → MintScan. Cancelar durante la prueba evita el cobro.",
    q9="Si compro el acceso de por vida, ¿se detiene el cobro anual?", a9="No se detiene solo. Después de la compra, desactiva la renovación anual en Suscripciones.",
    q10="Reembolsos", a10="Apple gestiona los reembolsos en reportaproblem.apple.com.",
)
COPY["pt-BR"] = latin_pack(
    title="MintScan · Digitalização de documentos no aparelho",
    desc="O MintScan é um scanner de documentos para iPhone: captura, bordas, alinhamento, OCR e exportação em PDF. Os arquivos ficam no aparelho, sem conta.",
    skip="Ir para o conteúdo", nav_features="Recursos", nav_help="Ajuda", nav_privacy="Privacidade", nav_terms="Termos", nav_home="Início", lang="Idioma",
    meta="iPhone · interface em 9 idiomas",
    h1="O papel entra.<br>A digitalização sai limpa.",
    lead1="O MintScan transforma papel em páginas nítidas: encontra bordas, corrige a perspectiva, reduz sombras, organiza várias páginas e exporta PDF ou imagem.",
    lead2="Digitalizações, texto reconhecido e assinaturas ficam neste aparelho. Sem conta e sem envio aos nossos servidores.",
    download="Baixar na App Store", require="Grátis · requer iOS 18.0 ou posterior",
    fig1="Biblioteca: pastas e digitalizações", alt1="Biblioteca do MintScan",
    use_h="Como usar", use_p="Capturar, organizar, exportar.",
    h_scan="Digitalizar com a câmera ou importar fotos",
    scan=["Guia de bordas ao vivo, captura automática opcional e várias páginas em sequência.", "Fotos importadas usam o mesmo recorte e os mesmos filtros.", "Modos para documentos, livros, quadros e outras cenas."],
    fig2="Página digitalizada no leitor",
    h_org="Alinhar, melhorar e gerenciar páginas",
    org=["Correção de perspectiva; original / aprimorado / tons de cinza / preto e branco.", "Cantos ajustáveis à mão; reordenar, apagar, refazer ou acrescentar.", "Pastas e busca por título ou texto reconhecido."],
    h_exp="Exportar PDF ou imagens e compartilhar pelo aparelho",
    exp=["Exportar PDF, JPG e imagem longa é grátis, pela folha de compartilhamento.", "Marca d’água de documento e senha de abertura do PDF opcionais; backup local completo (ZIP).", "Assinaturas, anotações e ocultação de dados estão incluídas."],
    fig3="Exportar PDF e imagens",
    pro_p="Digitalizar e exportar continua grátis. Os extras entram só quando você precisar.",
    pro_item="Upgrade opcional",
    pro=["Cópia grátis de até 5 páginas de texto reconhecido por dia; o Pro não tem esse limite.", "Revisão, novo OCR, PDF pesquisável, conversão para Word / Excel / PPT, edição do texto e tradução.", "O recorte e a prévia da foto 3x4 são grátis; salvar ou exportar exige o Pro.", "Assinatura anual (teste de 7 dias se elegível) ou compra única. As compras passam pela Apple."],
    priv_h="Privacidade", priv_p="Processamento no aparelho. Sem conta obrigatória.",
    priv="Não há contas, servidor próprio nem SDK de anúncios. As compras passam pela Apple e os direitos são validados com a RevenueCat. As digitalizações ficam no aparelho.",
    footer="MintScan · Para iPhone, requer iOS 18.0 ou posterior", mail="Escreva para",
    help_h="Ajuda", help_lead="Perguntas frequentes. Se não achar a resposta, escreva para",
    contact="Contato", contact_p="Inclua o modelo, a versão do iOS, a versão do MintScan (em Ajustes) e os passos antes do problema.",
    scan_h="Digitalização e organização",
    q1="Como começo uma digitalização?", a1="Abra a câmera de digitalização e aponte para a página. A guia de bordas aparece. Se o aparelho estiver estável, a captura pode ser automática; senão, toque no disparador. Dá para fazer várias páginas em sequência.",
    q2="As bordas não batem", a2="Depois da captura, mova os quatro cantos e confirme. Em fundo carregado, o ajuste manual costuma ser mais estável.",
    q3="Posso importar do app Fotos?", a3="Sim. A importação usa o mesmo recorte e os mesmos filtros. O app usa o seletor do sistema e não acessa a fototeca inteira.",
    q4="Quais exportações são grátis?", a4="PDF, JPG e imagem longa pela folha de compartilhamento. PDF pesquisável e conversão para Office exigem o MintScan Pro.",
    bak_h="Backup e bloqueio do app",
    q5="Como faço backup?", a5="Crie um backup local completo em Ajustes (ZIP sem criptografia, com os originais e o texto reconhecido) e guarde-o em um local protegido. A sincronização do iCloud entre aparelhos não está ativa na versão atual.",
    q6="O que o bloqueio do app faz?", a6="Quando está ligado, voltar do segundo plano pede Face ID / Touch ID ou o código do aparelho. Enquanto estiver ligado, a busca do sistema não mostra o conteúdo dos documentos.",
    proq_h="MintScan Pro e assinaturas",
    q7="Como recupero o Pro em um aparelho novo?", a7="Entre com a mesma Conta Apple e use Restaurar compras na tela de compra ou em Ajustes.",
    q8="Como cancelo a assinatura anual?", a8="Ajustes do iPhone → seu nome → Assinaturas → MintScan. Cancelar durante o teste evita a cobrança.",
    q9="Se eu comprar o acesso vitalício, a cobrança anual para?", a9="Não para sozinha. Depois da compra, desative a renovação anual em Assinaturas.",
    q10="Reembolsos", a10="A Apple trata reembolsos em reportaproblem.apple.com.",
)


def locale_row(code: str):
    return next(row for row in LOCALES if row[0] == code)


def hreflang_links(kind: str) -> str:
    index = {"home": 3, "privacy": 4, "support": 5, "terms": 6}[kind]
    lines = []
    for row in LOCALES:
        href = f"{SITE}/" if row[3] == "index.html" and kind == "home" else f"{SITE}/{row[index]}"
        lines.append(f'  <link rel="alternate" hreflang="{row[1]}" href="{href}">')
    lines.append(f'  <link rel="alternate" hreflang="x-default" href="{SITE}/">')
    return "\n".join(lines)


def lang_select(code: str, kind: str) -> str:
    index = {"home": 3, "privacy": 4, "support": 5, "terms": 6}[kind]
    current = locale_row(code)
    options = []
    for row in LOCALES:
        selected = " selected" if row[0] == code else ""
        options.append(f'<option value="{row[index]}"{selected}>{row[2]}</option>')
    label = COPY.get(code, {}).get("lang", "Language")
    return (
        f'<label class="lang"><span class="visually-hidden">{label}</span>'
        f'<select aria-label="{label}" onchange="if(this.value)location.href=this.value">'
        + "".join(options)
        + "</select></label>"
    )


UI_V110 = {
    "zh-Hant": {
        "meta": "iPhone · 版本 1.1.0",
        "footer": "薄荷掃描 1.1.0 · 適用於 iPhone，需要 iOS 18.0 或更高版本",
        "marks": ("01 · 拍", "02 · 整", "03 · 匯", "Pro · 進階辦公"),
        "trust": ("本機離線處理", "免費匯出 PDF / 圖片", "無廣告、無帳號體系"),
        "tiers": (
            ("免費版", "掃描找邊、多頁整理、濾鏡增強、匯出 PDF / JPG / 長圖"),
            ("薄荷 Pro", "年訂閱（含 7 天試用）或終身買斷 · 購買由 Apple 處理"),
        ),
        "facts": (
            ("無帳號體系", "打開即掃，不收集手機號、電子郵件或個人資料。"),
            ("無自有伺服器", "掃描檔、辨識文字與簽名預設只留在本機。"),
            ("無廣告 SDK", "不接入廣告追蹤，購買由 Apple 處理，權益經 RevenueCat 校驗。"),
        ),
    },
    "ja": {
        "meta": "iPhone · バージョン 1.1.0",
        "footer": "MintScan 1.1.0 · iPhone向け、iOS 18.0以降",
        "marks": ("01 · 撮る", "02 · 整える", "03 · 書き出す", "Pro"),
        "trust": ("端末内で完結", "PDF・画像を無料書き出し", "広告なし・アカウント不要"),
        "tiers": (
            ("無料", "スキャン、複数ページ整理、フィルター、PDF / JPG / 長尺画像"),
            ("MintScan Pro", "年額（7日間無料体験あり）または買い切り · Appleが処理"),
        ),
        "facts": (
            ("アカウント不要", "登録なしでそのまま撮影。個人情報は集めません。"),
            ("独自サーバーなし", "スキャン、認識文字、署名は端末内に留まります。"),
            ("広告SDKなし", "購入はAppleが処理し、権利はRevenueCatで確認します。"),
        ),
    },
    "ko": {
        "meta": "iPhone · 버전 1.1.0",
        "footer": "MintScan 1.1.0 · iPhone용, iOS 18.0 이상",
        "marks": ("01 · 촬영", "02 · 정리", "03 · 내보내기", "Pro"),
        "trust": ("기기 내 오프라인 처리", "PDF·이미지 무료 내보내기", "광고 없음·가입 불필요"),
        "tiers": (
            ("무료", "스캔, 여러 페이지 정리, 필터, PDF / JPG / 긴 이미지 내보내기"),
            ("MintScan Pro", "연간 구독(7일 체험) 또는 평생 이용권 · Apple 결제"),
        ),
        "facts": (
            ("계정 불필요", "회원가입 없이 바로 스캔하며 개인정보를 수집하지 않습니다."),
            ("개발자 서버 없음", "스캔, 인식한 글자, 서명은 기기에만 저장됩니다."),
            ("광고 SDK 없음", "구매는 Apple이 처리하고 권한은 RevenueCat으로 확인합니다."),
        ),
    },
    "de": {
        "meta": "iPhone · Version 1.1.0",
        "footer": "MintScan 1.1.0 · Für iPhone, erfordert iOS 18.0 oder neuer",
        "marks": ("01 · Aufnehmen", "02 · Ordnen", "03 · Export", "Pro"),
        "trust": ("Verarbeitung auf dem Gerät", "PDF & Bilder kostenlos", "Keine Werbung, kein Konto"),
        "tiers": (
            ("Kostenlos", "Scannen, mehrere Seiten, Filter, PDF / JPG / langes Bild"),
            ("MintScan Pro", "Jahresabo (7 Tage Test) oder Einmalkauf · über Apple"),
        ),
        "facts": (
            ("Kein Konto", "Sofort scannen, ohne Registrierung oder Nutzerprofil."),
            ("Kein eigener Server", "Scans, erkannter Text und Unterschriften bleiben lokal."),
            ("Keine Werbe-SDKs", "Käufe laufen über Apple, Berechtigungen prüft RevenueCat."),
        ),
    },
    "fr": {
        "meta": "iPhone · Version 1.1.0",
        "footer": "MintScan 1.1.0 · Pour iPhone, nécessite iOS 18.0 ou version ultérieure",
        "marks": ("01 · Capturer", "02 · Ranger", "03 · Exporter", "Pro"),
        "trust": ("Traitement sur l’appareil", "Export PDF et images gratuit", "Sans pub, sans compte"),
        "tiers": (
            ("Gratuit", "Scan, multi-pages, filtres, export PDF / JPG / image longue"),
            ("MintScan Pro", "Annuel (essai 7 jours) ou achat unique · facturé par Apple"),
        ),
        "facts": (
            ("Sans compte", "Numérisez immédiatement, sans inscription ni profil."),
            ("Aucun serveur propre", "Scans, texte reconnu et signatures restent sur l’appareil."),
            ("Aucun SDK publicitaire", "Achats gérés par Apple, droits vérifiés via RevenueCat."),
        ),
    },
    "es": {
        "meta": "iPhone · Versión 1.1.0",
        "footer": "MintScan 1.1.0 · Para iPhone, requiere iOS 18.0 o posterior",
        "marks": ("01 · Capturar", "02 · Ordenar", "03 · Exportar", "Pro"),
        "trust": ("Procesado en el dispositivo", "Exportar PDF e imágenes gratis", "Sin anuncios, sin cuenta"),
        "tiers": (
            ("Gratis", "Escaneo, varias páginas, filtros, PDF / JPG / imagen larga"),
            ("MintScan Pro", "Anual (prueba 7 días) o compra única · gestionado por Apple"),
        ),
        "facts": (
            ("Sin cuenta", "Escanea al instante, sin registro ni perfiles."),
            ("Sin servidor propio", "Escaneos, texto reconocido y firmas quedan en el dispositivo."),
            ("Sin SDK de anuncios", "Compras con Apple y derechos validados con RevenueCat."),
        ),
    },
    "pt-BR": {
        "meta": "iPhone · Versão 1.1.0",
        "footer": "MintScan 1.1.0 · Para iPhone, requer iOS 18.0 ou posterior",
        "marks": ("01 · Capturar", "02 · Organizar", "03 · Exportar", "Pro"),
        "trust": ("Processado no aparelho", "PDF e imagens grátis", "Sem anúncios, sem conta"),
        "tiers": (
            ("Grátis", "Digitalização, várias páginas, filtros, PDF / JPG / imagem longa"),
            ("MintScan Pro", "Anual (teste 7 dias) ou compra única · cobrado pela Apple"),
        ),
        "facts": (
            ("Sem conta", "Digitalize na hora, sem cadastro nem perfil pessoal."),
            ("Sem servidor próprio", "Digitalizações, texto e assinaturas ficam no aparelho."),
            ("Sem SDK de anúncios", "Compras via Apple e direitos validados pela RevenueCat."),
        ),
    },
}

APPLE_SVG = '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M11.18 8.43c-.02-1.92 1.57-2.85 1.64-2.9-.9-1.31-2.29-1.49-2.78-1.51-1.18-.12-2.31.7-2.91.7-.6 0-1.52-.68-2.5-.66-1.29.02-2.48.75-3.14 1.9-1.35 2.34-.34 5.8.96 7.69.64.93 1.4 1.97 2.4 1.93.96-.04 1.33-.62 2.49-.62 1.16 0 1.49.62 2.5.6 1.04-.02 1.69-.94 2.32-1.87.74-1.08 1.04-2.12 1.06-2.18-.02-.01-2.02-.78-2.04-3.08zM9.26 2.8c.53-.65.89-1.54.79-2.44-.77.03-1.7.51-2.25 1.16-.49.57-.92 1.48-.8 2.36.86.07 1.73-.43 2.26-1.08z"/></svg>'
CHECK_SVG = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 8.5l3 3 7-7"/></svg>'


def head(code: str, kind: str, title: str, desc: str, canonical: str) -> str:
    html_lang = locale_row(code)[1]
    return f"""<!doctype html>
<html lang="{html_lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#F3F5F7" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#101216" media="(prefers-color-scheme: dark)">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{SITE}/assets/app-icon.png">
  <link rel="canonical" href="{canonical}">
{hreflang_links(kind)}
  <link rel="icon" href="assets/site-icon.webp">
  <link rel="apple-touch-icon" href="assets/app-icon.png">
  <link rel="stylesheet" href="site.css">
  <script src="language.js" defer></script>
</head>
"""


def header(code: str, kind: str, c: dict) -> str:
    row = locale_row(code)
    home, support = row[3], row[5]
    privacy, terms = row[4], row[6]
    def link(href, label, key):
        cur = ' aria-current="page"' if kind == key else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    feature = f'<a href="{home}#use">{c["nav_features"]}</a>' if kind == "home" else link(home, c["nav_home"], "home")
    nav_mid = (
        f'<a href="#pro">Pro</a><a href="#privacy">{c["priv_h"]}</a><a href="{support}">{c["nav_help"]}</a>'
        if kind == "home"
        else link(support, c["nav_help"], "support") + link(privacy, c["nav_privacy"], "privacy") + link(terms, c["nav_terms"], "terms")
    )
    brand_sub = "<span>MintScan</span>" if code == "zh-Hant" else ""
    return f"""<body>
<a class="skip" href="#main">{c["skip"]}</a>
<header class="masthead">
  <div class="wrap masthead-inner">
    <a class="brand" href="{home}" aria-label="{c["brand"]}"><picture><source srcset="assets/site-icon-dark.webp" media="(prefers-color-scheme: dark)"><img src="assets/site-icon.webp" width="30" height="30" alt=""></picture><b>{c["brand"]}</b>{brand_sub}</a>
    <nav aria-label="{c["nav_home"]}">
      {feature}
      {nav_mid}
      {lang_select(code, kind)}
    </nav>
  </div>
</header>
"""


def footer(code: str, c: dict) -> str:
    row = locale_row(code)
    ui = UI_V110[code]
    colon = "：" if code in ("zh-Hant", "ja") else ": "
    return f"""<footer class="colophon">
  <div class="wrap colophon-inner">
    <span class="seal" aria-hidden="true"></span>
    <div>
      <p>{ui["footer"]}</p>
      <p>{c["mail"]}{colon}<a href="mailto:inkreads@163.com">inkreads@163.com</a> · © 2026 {c["brand"]}</p>
    </div>
    <nav aria-label="{c["nav_home"]}">
      <a href="{row[3]}">{c["nav_home"]}</a>
      <a href="{row[5]}">{c["nav_help"]}</a>
      <a href="{row[4]}">{c["nav_privacy"]}</a>
      <a href="{row[6]}">{c["nav_terms"]}</a>
      <a href="https://apps.apple.com/app/id6846682159">App Store ↗</a>
    </nav>
  </div>
</footer>
</body>
</html>
"""


def items(values: list[str]) -> str:
    return "\n".join(f"            <li>{value}</li>" for value in values)


def write_home(code: str) -> None:
    c = COPY[code]
    ui_meta = UI_V110[code]
    row = locale_row(code)
    shot = {"zh-Hant": "zh-Hant", "ja": "ja", "ko": "ko", "de": "de", "fr": "fr", "es": "es", "pt-BR": "pt-BR"}.get(code, "en")
    ui = shot
    m1, m2, m3, m_pro = ui_meta["marks"]
    trust_html = "\n          ".join(f"<span>{CHECK_SVG}{t}</span>" for t in ui_meta["trust"])
    (free_t, free_d), (pro_t, pro_d) = ui_meta["tiers"]
    facts_html = "\n        ".join(
        f'<div class="fact-card"><strong>{ft}</strong><span>{fd}</span></div>'
        for ft, fd in ui_meta["facts"]
    )
    html = head(code, "home", c["title"], c["desc"], f"{SITE}/{row[3]}") + header(code, "home", c) + f"""
<main id="main">
  <div class="hero-band">
    <section class="wrap opening" aria-labelledby="title">
      <div>
        <p class="meta">{ui_meta["meta"]}</p>
        <h1 id="title">{c["h1"]}</h1>
        <p class="body">{c["lead1"]}</p>
        <p class="body">{c["lead2"]}</p>
        <div class="get">
          <a class="button" href="https://apps.apple.com/app/id6846682159">{APPLE_SVG}{c["download"]}</a>
          <a class="button-secondary" href="{row[5]}">{c["nav_help"]}</a>
          <small>{c["require"]}</small>
        </div>
        <div class="trust-bar">
          {trust_html}
        </div>
      </div>
      <figure class="plate">
        <div class="phone"><img src="assets/home-{shot}.webp" width="331" height="720" fetchpriority="high" alt="{c["alt1"]}"></div>
        <figcaption><b>1</b>{c["fig1"]}</figcaption>
      </figure>
    </section>
  </div>
  <section id="use" class="wrap chapter" aria-labelledby="use-title">
    <header><h2 id="use-title">{c["use_h"]}</h2><p>{c["use_p"]}</p></header>
    <div>
      <article class="use">
        <div>
          <span class="mark" aria-hidden="true">{m1}</span>
          <h3>{c["h_scan"]}</h3><ul>
{items(c["scan"])}
          </ul>
        </div>
        <figure class="plate">
          <div class="phone"><img src="assets/camera-{ui}.webp" width="331" height="720" loading="lazy" decoding="async" alt="{c["fig2"]}"></div>
          <figcaption><b>2</b>{c["fig2"]}</figcaption>
        </figure>
      </article>
      <article class="use no-plate">
        <div>
          <span class="mark" aria-hidden="true">{m2}</span>
          <h3>{c["h_org"]}</h3><ul>
{items(c["org"])}
          </ul>
        </div>
      </article>
      <article class="use">
        <div>
          <span class="mark" aria-hidden="true">{m3}</span>
          <h3>{c["h_exp"]}</h3><ul>
{items(c["exp"])}
          </ul>
        </div>
        <figure class="plate">
          <div class="phone"><img src="assets/export-{ui}.webp" width="331" height="720" loading="lazy" decoding="async" alt="{c["fig3"]}"></div>
          <figcaption><b>3</b>{c["fig3"]}</figcaption>
        </figure>
      </article>
    </div>
  </section>
  <section id="pro" class="wrap chapter" aria-labelledby="pro-title">
    <header><h2 id="pro-title">{c["pro_h"]}</h2><p>{c["pro_p"]}</p></header>
    <div>
      <article class="use pro-card">
        <div>
          <span class="mark" aria-hidden="true">{m_pro}</span>
          <h3>{c["pro_item"]}</h3><ul>
{items(c["pro"])}
          </ul>
          <div class="pro-tiers">
            <div class="tier"><strong>{free_t}</strong><span>{free_d}</span></div>
            <div class="tier is-pro"><strong>{pro_t}</strong><span>{pro_d}</span></div>
          </div>
        </div>
        <figure class="plate">
          <div class="phone"><img src="assets/pro-{ui}.webp" width="331" height="720" loading="lazy" decoding="async" alt="{c["fig4"]}"></div>
          <figcaption><b>4</b>{c["fig4"]}</figcaption>
        </figure>
      </article>
    </div>
  </section>
  <section id="privacy" class="wrap chapter" aria-labelledby="privacy-title">
    <header><h2 id="privacy-title">{c["priv_h"]}</h2><p>{c["priv_p"]}</p></header>
    <div>
      <div class="privacy-grid">
        {facts_html}
      </div>
      <p class="privacy-note">{c["priv"]} <a href="{row[4]}">{c["nav_privacy"]}</a> · <a href="{row[6]}">{c["nav_terms"]}</a></p>
    </div>
  </section>
</main>
""" + footer(code, c)
    (ROOT / row[3]).write_text(html, encoding="utf-8")


def write_support(code: str) -> None:
    c = COPY[code]
    ui_meta = UI_V110[code]
    row = locale_row(code)
    html = head(code, "support", f'{c["help_h"]} · {c["brand"]}', c["help_lead"], f"{SITE}/{row[5]}") + header(code, "support", c) + f"""
<main id="main">
  <div class="page-head-band">
    <div class="wrap page-head">
      <p class="meta">{ui_meta["meta"]}</p>
      <h1>{c["help_h"]}</h1>
      <p class="body">{c["help_lead"]} <a href="mailto:inkreads@163.com">inkreads@163.com</a>.</p>
    </div>
  </div>
  <section class="wrap chapter"><header><h2>{c["contact"]}</h2></header><div class="qa">
    <p><a href="mailto:inkreads@163.com">inkreads@163.com</a></p><p>{c["contact_p"]}</p>
  </div></section>
  <section class="wrap chapter"><header><h2>{c["scan_h"]}</h2></header><div class="qa">
    <h3>{c["q1"]}</h3><p>{c["a1"]}</p>
    <h3>{c["q2"]}</h3><p>{c["a2"]}</p>
    <h3>{c["q3"]}</h3><p>{c["a3"]}</p>
    <h3>{c["q4"]}</h3><p>{c["a4"]}</p>
  </div></section>
  <section class="wrap chapter"><header><h2>{c["bak_h"]}</h2></header><div class="qa">
    <h3>{c["q5"]}</h3><p>{c["a5"]}</p>
    <h3>{c["q6"]}</h3><p>{c["a6"]}</p>
  </div></section>
  <section class="wrap chapter"><header><h2>{c["proq_h"]}</h2></header><div class="qa">
    <h3>{c["q7"]}</h3><p>{c["a7"]}</p>
    <h3>{c["q8"]}</h3><p>{c["a8"]}</p>
    <h3>{c["q9"]}</h3><p>{c["a9"]}</p>
    <h3>{c["q10"]}</h3><p>{c["a10"].replace("reportaproblem.apple.com", '<a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>')}</p>
  </div></section>
</main>
""" + footer(code, c)
    (ROOT / row[5]).write_text(html, encoding="utf-8")


LEGAL = {
    "zh-Hant": {
        "privacy_title": "薄荷掃描隱私權政策",
        "privacy_h": "薄荷掃描隱私權政策",
        "terms_title": "薄荷掃描使用條款",
        "terms_h": "薄荷掃描使用條款",
        "updated": "更新日期：2026年12月14日",
        "privacy_sum": "薄荷掃描是一款本機優先、無廣告的文件掃描 App。沒有帳號體系，也沒有自有業務伺服器。掃描檔、辨識文字與簽名預設保存在裝置本機。只有在購買或回復薄荷 Pro，或主動用系統分享面板傳送檔案時才會連線。",
        "terms_sum": "你的掃描檔始終歸你所有。基礎掃描、整理與匯出 PDF / 圖片免費。薄荷 Pro 的購買、試用、續訂與退款遵循 Apple App Store 規則。",
    },
    "ja": {
        "privacy_title": "MintScanプライバシーポリシー",
        "privacy_h": "MintScanプライバシーポリシー",
        "terms_title": "MintScan利用規約",
        "terms_h": "MintScan利用規約",
        "updated": "最終更新：2026年12月14日",
        "privacy_sum": "MintScanは端末優先で広告のない書類スキャナーです。アカウントも開発者のサーバーもありません。スキャン、認識した文字、署名は初期状態で端末内に保存されます。通信するのは、MintScan Proの購入または復元、あるいは共有シートでファイルを送るときだけです。",
        "terms_sum": "スキャンは利用者のものです。基本のスキャン、整理、PDF / 画像の書き出しは無料です。MintScan Proの購入、体験、更新、返金はAppleのApp Store規則に従います。",
    },
    "ko": {
        "privacy_title": "MintScan 개인정보 처리방침",
        "privacy_h": "MintScan 개인정보 처리방침",
        "terms_title": "MintScan 이용 약관",
        "terms_h": "MintScan 이용 약관",
        "updated": "최종 업데이트: 2026년 12월 14일",
        "privacy_sum": "MintScan은 기기 우선이며 광고가 없는 문서 스캐너입니다. 계정과 개발자 서버가 없습니다. 스캔, 인식한 글, 서명은 기본적으로 기기에 저장됩니다. 통신은 MintScan Pro 구입 또는 복원, 또는 공유 시트로 파일을 보낼 때만 일어납니다.",
        "terms_sum": "스캔은 사용자에게 있습니다. 기본 스캔, 정리, PDF / 이미지 내보내기는 무료입니다. MintScan Pro의 구입, 체험, 갱신, 환불은 Apple App Store 규칙을 따릅니다.",
    },
    "de": {
        "privacy_title": "MintScan Datenschutzerklärung",
        "privacy_h": "MintScan Datenschutzerklärung",
        "terms_title": "MintScan Nutzungsbedingungen",
        "terms_h": "MintScan Nutzungsbedingungen",
        "updated": "Zuletzt aktualisiert: 14. Dezember 2026",
        "privacy_sum": "MintScan ist ein lokaler, werbefreier Dokumentenscanner. Es gibt kein Kontosystem und keinen eigenen Server. Scans, erkannter Text und Unterschriften bleiben standardmäßig auf dem Gerät. Eine Verbindung entsteht nur beim Kauf oder Wiederherstellen von MintScan Pro oder wenn Sie Dateien über das Teilen-Menü senden.",
        "terms_sum": "Ihre Scans bleiben Ihre. Grundlegendes Scannen, Ordnen und der Export als PDF oder Bild sind kostenlos. Kauf, Test, Verlängerung und Erstattung von MintScan Pro folgen den Regeln des Apple App Store.",
    },
    "fr": {
        "privacy_title": "Politique de confidentialité MintScan",
        "privacy_h": "Politique de confidentialité MintScan",
        "terms_title": "Conditions d’utilisation MintScan",
        "terms_h": "Conditions d’utilisation MintScan",
        "updated": "Dernière mise à jour : 14 décembre 2026",
        "privacy_sum": "MintScan est un scanner de documents local et sans publicité. Il n’y a ni compte ni serveur développeur. Les scans, le texte reconnu et les signatures restent sur l’appareil par défaut. L’app se connecte seulement lors de l’achat ou de la restauration de MintScan Pro, ou lorsque vous envoyez un fichier avec la feuille de partage.",
        "terms_sum": "Vos scans restent les vôtres. Le scan de base, le rangement et l’export PDF ou image sont gratuits. L’achat, l’essai, le renouvellement et le remboursement de MintScan Pro suivent les règles de l’App Store d’Apple.",
    },
    "es": {
        "privacy_title": "Política de privacidad de MintScan",
        "privacy_h": "Política de privacidad de MintScan",
        "terms_title": "Términos de uso de MintScan",
        "terms_h": "Términos de uso de MintScan",
        "updated": "Última actualización: 14 de diciembre de 2026",
        "privacy_sum": "MintScan es un escáner de documentos local y sin anuncios. No hay cuentas ni servidor propio. Los escaneos, el texto reconocido y las firmas se guardan en el dispositivo de forma predeterminada. La app se conecta solo al comprar o restaurar MintScan Pro, o cuando envías un archivo con la hoja de compartir.",
        "terms_sum": "Tus escaneos siguen siendo tuyos. El escaneo básico, la organización y la exportación a PDF o imagen son gratis. La compra, la prueba, la renovación y el reembolso de MintScan Pro siguen las reglas del App Store de Apple.",
    },
    "pt-BR": {
        "privacy_title": "Política de Privacidade do MintScan",
        "privacy_h": "Política de Privacidade do MintScan",
        "terms_title": "Termos de Uso do MintScan",
        "terms_h": "Termos de Uso do MintScan",
        "updated": "Última atualização: 14 de dezembro de 2026",
        "privacy_sum": "O MintScan é um scanner de documentos local e sem anúncios. Não há contas nem servidor próprio. Digitalizações, texto reconhecido e assinaturas ficam no aparelho por padrão. O app se conecta só na compra ou restauração do MintScan Pro, ou quando você envia um arquivo pela folha de compartilhamento.",
        "terms_sum": "Suas digitalizações continuam suas. A digitalização básica, a organização e a exportação em PDF ou imagem são grátis. Compra, teste, renovação e reembolso do MintScan Pro seguem as regras da App Store da Apple.",
    },
}

PRIVACY_BODY = {
    "en-source": True,
}

def legal_sections(code: str, kind: str) -> str:
    """Full legal text, translated from the shipping English policy and terms."""
    texts = {
        "zh-Hant": {
            "privacy": """
  <p>歡迎使用薄荷掃描（以下簡稱「本 App」）。本政策說明本 App 實際處理的資料、處理方式與你的控制權，所有條目均與目前版本的實際行為一致。</p>
  <h2>一、本 App 處理的資料</h2>
  <h3>1.1 你建立的內容（預設保存在裝置本機）</h3>
  <ul>
    <li><strong>掃描文件</strong>：相機拍攝或相簿匯入後產生的頁面圖片、矯正與濾鏡結果、頁面順序與文件標題。</li>
    <li><strong>資料夾與整理資訊</strong>：你建立的資料夾，以及搜尋用的標題資訊。</li>
    <li><strong>辨識文字</strong>：本機 OCR 得到的文字結果，用於查看、複製、可搜尋 PDF 等功能。</li>
    <li><strong>簽名與標註</strong>：手寫簽名、頁面標註、隱私遮擋區域等編輯內容。</li>
    <li><strong>證件照結果</strong>：你選擇規格後在本機去背、換底產生的證件照預覽與匯出檔。</li>
    <li><strong>本機偏好</strong>：預設紙張與畫質、浮水印文案、App 鎖開關、最近用途詞等設定。</li>
    <li><strong>PDF 開啟密碼與本機備份</strong>：若你為匯出的 PDF 設定開啟密碼，密碼由你本人保管；本機完整備份為未加密 ZIP 檔，建議存放在受保護的位置。</li>
  </ul>
  <p>以上資料保存在本 App 的沙盒與應用支援目錄中。<strong>本 App 不會將這些內容上傳到開發者自有伺服器，也不會用於任何廣告或行銷用途。</strong></p>
  <h3>1.2 關於 iCloud 同步與分享連結</h3>
  <ul>
    <li>目前正式版本<strong>未啟用</strong>跨裝置 iCloud 同步，也<strong>未啟用</strong>基於 iCloud 的公開分享連結。掃描檔預設只留在本機。</li>
    <li>若後續版本開放這些能力，將僅寫入<strong>你本人 Apple 帳戶</strong>的私有 iCloud 容器（例如 <code>iCloud.com.shavekevin.mintscan</code>），開發者無法查看；並會在啟用前更新本政策與 App 隱私清單。</li>
  </ul>
  <h3>1.3 App 內購買與權益校驗（Apple StoreKit 與 RevenueCat）</h3>
  <ul>
    <li>付款與帳單由 <strong>Apple StoreKit / App Store</strong> 處理；本 App <strong>拿不到</strong>你的銀行卡號或完整付款資料。</li>
    <li>薄荷 Pro（終身買斷 / 含 7 天免費試用的年費訂閱）的購買、回復購買與權益狀態，透過 <strong>RevenueCat</strong> 進行校驗與同步。校驗僅涉及購買 / 訂閱相關識別與狀態，<strong>不會上傳</strong>你的掃描圖片、辨識文字或簽名。</li>
    <li>本 App <strong>不接入</strong>廣告 SDK，也不將掃描內容用於行銷分析。</li>
  </ul>
  <h3>1.4 本 App 不蒐集的資訊</h3>
  <ul>
    <li>本 App 不含任何第三方廣告 SDK，不接入跨 App 追蹤框架，不彈出 ATT 廣告追蹤請求。</li>
    <li>本 App 不蒐集位置、通訊錄、健康資料，也不將掃描正文或辨識文字上傳至任何分析平台。</li>
    <li>本 App 沒有自有業務伺服器。</li>
  </ul>
  <h3>1.5 由 Apple 系統機制收集的診斷資訊</h3>
  <ul><li>若你在系統設定中允許與開發者共享分析，Apple 可能向 App Store Connect 提供當機等彙總診斷資訊。這些資訊不含你的掃描圖片或辨識正文。</li></ul>
  <h3>1.6 權限使用說明</h3>
  <p>本 App 僅在你主動使用對應功能時請求以下權限：</p>
  <ul>
    <li><strong>相機</strong>：拍攝紙本文件、證件與掃碼；圖片只在本機處理。</li>
    <li><strong>照片</strong>：透過系統照片選擇器匯入照片；依你的操作儲存掃描結果或證件照到相簿。匯入時不讀取整個相簿。</li>
    <li><strong>Face ID / Touch ID</strong>：僅在你開啟 App 鎖後，用於確認是你本人在查看文件。</li>
  </ul>
  <p>本 App 不請求位置、麥克風、通訊錄、健康等其他權限。</p>
  <h2>二、資料的使用</h2>
  <p>你的掃描檔、辨識文字與本機設定僅用於提供 App 功能：拍攝與匯入、找邊矯正、濾鏡增強、多頁整理、OCR、匯出與分享、簽名標註、證件照產生、浮水印與 PDF 開啟密碼、本機完整備份，以及薄荷 Pro 權益校驗。</p>
  <h2>三、資料的儲存與保留</h2>
  <ul>
    <li><strong>本機儲存</strong>：App 沙盒與應用支援目錄中的文件庫、頁面圖片、簽名與偏好設定。</li>
    <li><strong>匯出與備份</strong>：你可隨時匯出 PDF / 圖片，或建立本機完整備份（未加密 ZIP，含原件與辨識原文），建議存放在受保護的位置。</li>
    <li><strong>保留期限</strong>：本機資料保留到你刪除文件或解除安裝 App 為止。解除安裝會刪除本機全部掃描資料。</li>
  </ul>
  <h2>四、資訊共享</h2>
  <p>本 App 不會出售你的掃描檔或任何個人資訊。除法令強制要求外，本 App 僅因 App 內購買與權益校驗，與 Apple App Store 及 RevenueCat 發生必要技術互動。當你使用系統分享面板傳送檔案時，接收方 App 或服務依其自身政策處理你主動分享的內容。</p>
  <h2>五、你的權利</h2>
  <ul>
    <li><strong>查看與編輯</strong>：隨時在 App 內查看、重新命名、刪除文件與頁面。</li>
    <li><strong>匯出</strong>：匯出 PDF、圖片或建立本機備份後自行保管。</li>
    <li><strong>刪除</strong>：刪除單份文件，或解除安裝 App 以清除本機資料。</li>
    <li><strong>無需註銷</strong>：本 App 無帳號體系。</li>
    <li><strong>訂閱管理</strong>：年費訂閱可在系統「設定 → Apple 帳戶 → 訂閱」中管理或取消。</li>
  </ul>
  <h2>六、兒童隱私</h2>
  <p>本 App 不面向 13 歲以下兒童進行行銷，也不有意蒐集兒童的個人資訊。家長可刪除相關文件或解除安裝 App。</p>
  <h2>七、政策更新</h2>
  <p>本 App 的行為發生變化（尤其是新增任何資料蒐集、連線服務或第三方共享）時，我們會在發布前同步更新本政策與隱私清單（<code>PrivacyInfo.xcprivacy</code>），並在政策中標明更新日期。</p>
  <h2>八、聯絡我們</h2>
  <p>如你對本政策或本 App 的資料處理有任何疑問，請透過以下方式聯絡：</p>
  <ul><li>電子郵件：<a href="mailto:inkreads@163.com">inkreads@163.com</a></li><li>使用條款見 <a href="terms-of-use-zh-Hant.html">使用條款</a></li></ul>
  <p>我們會在收到你的請求後 30 天內回覆。</p>
""",
            "terms": """
  <p>歡迎使用薄荷掃描。本條款是你與開發者之間關於使用本 App 的約定。下載、安裝或使用本 App，即表示你同意本條款。若不同意，請停止使用並解除安裝。</p>
  <h2>一、關於本 App</h2>
  <ul>
    <li>本 App 是一款本機優先、無廣告的文件掃描與整理工具，預設將掃描檔、辨識文字與設定保存在你的裝置上。</li>
    <li>本 App 沒有帳號體系，也沒有自有業務伺服器。</li>
    <li>僅在你購買或回復薄荷 Pro，或主動透過系統分享傳送檔案時連線。</li>
  </ul>
  <h2>二、授權與使用範圍</h2>
  <ul>
    <li>我們授予你一項個人、非獨占、不可轉讓的許可，僅供你在合法持有或控制的 Apple 裝置上使用本 App。</li>
    <li>你不得對本 App 進行反向工程、破解、竄改、再散布，或以違反適用法律的方式使用。</li>
    <li>你拍攝、匯入、編輯、匯出的內容由你本人負責；請確保你對相關材料擁有相應權利或授權。</li>
  </ul>
  <h2>三、薄荷 Pro 與 App 內購買</h2>
  <ul>
    <li><strong>方案</strong>：薄荷 Pro 透過 App Store 提供一次性終身買斷與年費自動續期訂閱（符合資格的帳戶可享 7 天免費試用）。價格與權益以 App Store 確認頁為準。</li>
    <li><strong>扣款與續訂</strong>：確認購買後，或免費試用結束前未取消時，款項從你的 Apple 帳戶扣除。除非在目前週期結束前至少 24 小時關閉自動續訂，否則年費訂閱會自動續期。</li>
    <li><strong>管理、取消與回復</strong>：可在「設定 → Apple 帳戶 → 訂閱」管理或取消。更換裝置或重裝後可在 App 內回復購買。</li>
    <li><strong>免費功能</strong>：拍攝、匯入、整理、簽名、標註、隱私遮擋，以及匯出一般 PDF / 圖片免費。訂閱到期後，本機已有掃描檔仍可查看與匯出基礎格式。</li>
    <li><strong>校驗與退款</strong>：付款、稅務與退款由 Apple 處理。權益狀態經 RevenueCat 與 Apple StoreKit 校驗，校驗不上傳掃描文件。</li>
  </ul>
  <h2>四、你的內容</h2>
  <ul>
    <li>你建立的掃描檔、辨識文字、簽名與標註歸你所有。</li>
    <li>本機資料預設只存在你的裝置。目前版本未啟用跨裝置 iCloud 同步。</li>
    <li>解除安裝或刪除文件可能導致內容無法復原，請自行定期匯出或備份。</li>
  </ul>
  <h2>五、免責聲明</h2>
  <ul>
    <li>本 App 按「現狀」提供。在適用法律允許的最大範圍內，我們不對因裝置故障、系統升級、誤操作、第三方服務中斷或不可抗力導致的資料遺失或使用中斷負責。</li>
    <li>OCR、證件照與格式轉換結果僅供參考，請以你實際用途的官方要求為準。</li>
  </ul>
  <h2>六、條款變更與終止</h2>
  <ul>
    <li>我們可能隨產品更新修訂本條款，並更新本頁日期。</li>
    <li>你可隨時停止使用並解除安裝。若繼續使用更新後的 App，視為接受修訂後的條款。</li>
  </ul>
  <h2>七、適用法律</h2>
  <ul>
    <li>本條款以中華人民共和國法律為準（不含衝突法規則），但你所在地強制性消費者保護規定另有要求的除外。</li>
    <li>若某條款被認定無效，其餘條款繼續有效。</li>
    <li>透過 App Store 散布時，Apple 的許可應用程式條款仍然適用，且不減少 Apple 提供的強制性保護。</li>
  </ul>
  <h2>八、聯絡我們</h2>
  <p>電子郵件：<a href="mailto:inkreads@163.com">inkreads@163.com</a>。隱私說明見 <a href="privacy-policy-zh-Hant.html">隱私權政策</a>。Apple 標準授權協議：<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard EULA</a>。</p>
""",
        }
    }
    if code == "zh-Hant":
        return texts["zh-Hant"][kind]
    # Other languages use a faithful rendering of the same English policy and terms.
    return translated_legal(code, kind)


def translated_legal(code: str, kind: str) -> str:
    row = locale_row(code)
    terms_href = row[6]
    privacy_href = row[4]
    blocks = {
        "ja": {
            "privacy": f"""
  <p>MintScan（以下「本アプリ」）へようこそ。このポリシーは、本アプリが実際に扱うデータ、扱い方、利用者の管理方法を説明します。記載内容は現在の版の動作と一致します。</p>
  <h2>1. 本アプリが扱うデータ</h2>
  <h3>1.1 利用者が作成する内容（初期状態では端末内）</h3>
  <ul>
    <li><strong>スキャン書類</strong>：カメラまたは写真から取り込んだページ画像、補正とフィルターの結果、ページ順、タイトル。</li>
    <li><strong>フォルダと整理情報</strong>：作成したフォルダと、検索に使うタイトル情報。</li>
    <li><strong>認識した文字</strong>：表示、コピー、検索可能なPDFなどに使う、端末内OCRの結果。</li>
    <li><strong>署名と注釈</strong>：手書き署名、ページ注釈、プライバシー用の塗りつぶし。</li>
    <li><strong>証明写真</strong>：選んだサイズで端末内に切り抜き、背景を替えたプレビューと書き出しファイル。</li>
    <li><strong>設定</strong>：用紙と画質、透かし文、アプリロック、最近使った用途の文言など。</li>
    <li><strong>PDFの開封パスワードと端末内バックアップ</strong>：書き出したPDFに開封パスワードを付けた場合、パスワードは利用者本人が保管します。端末内の完全バックアップは暗号化されていないZIPで、保護された場所に保管してください。</li>
  </ul>
  <p>これらのデータは本アプリのサンドボックスと Application Support に保存されます。<strong>開発者のサーバーへアップロードせず、広告やマーケティングにも使いません。</strong></p>
  <h3>1.2 iCloud同期と共有リンク</h3>
  <ul>
    <li>現在の公開版では、端末間のiCloud同期も、iCloud上の公開共有リンクも<strong>有効になっていません</strong>。スキャンは初期状態で端末内に残ります。</li>
    <li>将来これらの機能を有効にする場合、データは<strong>利用者本人のApple Account</strong>のプライベートiCloudコンテナ（例：<code>iCloud.com.shavekevin.mintscan</code>）にだけ書き込まれ、開発者は閲覧できません。有効化の前に本ポリシーとプライバシーマニフェストを更新します。</li>
  </ul>
  <h3>1.3 アプリ内課金（Apple StoreKitとRevenueCat）</h3>
  <ul>
    <li>支払いと請求は<strong>Apple StoreKit / App Store</strong>が処理します。本アプリはカード番号や完全な支払い情報を<strong>受け取りません</strong>。</li>
    <li>MintScan Pro（買い切り、または7日間の無料体験付き年額）の購入、復元、権利状態は<strong>RevenueCat</strong>で確認・同期します。確認対象は購入・購読の識別子と状態だけで、スキャン画像、認識文字、署名は<strong>アップロードしません</strong>。</li>
    <li>本アプリは広告SDKを組み込まず、スキャン内容をマーケティング分析に使いません。</li>
  </ul>
  <h3>1.4 収集しない情報</h3>
  <ul>
    <li>第三者の広告SDK、アプリ横断のトラッキング、ATTの許可要求はありません。</li>
    <li>位置情報、連絡先、ヘルスケアデータは収集せず、スキャン本文や認識文字を分析基盤へ送りません。</li>
    <li>開発者の業務サーバーはありません。</li>
  </ul>
  <h3>1.5 Appleが集める診断情報</h3>
  <ul><li>システム設定で開発者との解析共有を許可している場合、Appleはクラッシュなどの集計診断をApp Store Connectへ渡すことがあります。スキャン画像や認識本文は含まれません。</li></ul>
  <h3>1.6 権限</h3>
  <p>本アプリは、対応する機能を使うときにだけ次の権限を求めます。</p>
  <ul>
    <li><strong>カメラ</strong>：書類、身分証、コードの撮影。画像は端末内で処理します。</li>
    <li><strong>写真</strong>：システムのピッカーで読み込み、操作に応じてスキャンや証明写真を保存します。読み込み時にライブラリ全体へはアクセスしません。</li>
    <li><strong>Face ID / Touch ID</strong>：アプリロックをオンにしたあと、本人確認にだけ使います。</li>
  </ul>
  <p>位置情報、マイク、連絡先、ヘルスケアなどの権限は求めません。</p>
  <h2>2. データの使い道</h2>
  <p>スキャン、認識文字、端末内の設定は、撮影と読み込み、端の検出と補正、フィルター、ページ管理、OCR、書き出しと共有、署名と注釈、証明写真、透かしとPDFの開封パスワード、端末内の完全バックアップ、MintScan Proの権利確認にだけ使います。</p>
  <h2>3. 保存と保持</h2>
  <ul>
    <li><strong>端末内保存</strong>：ライブラリ、ページ画像、署名、設定。</li>
    <li><strong>書き出しとバックアップ</strong>：いつでもPDFや画像を書き出すか、端末内の完全バックアップ（暗号化されていないZIP。原本と認識した文字を含む）を作成できます。バックアップは保護された場所に保管してください。</li>
    <li><strong>保持期間</strong>：書類を削除するかアプリを削除するまで残ります。アプリを削除すると、端末内のスキャンデータはすべて消えます。</li>
  </ul>
  <h2>4. 共有</h2>
  <p>本アプリはスキャンや個人情報を販売しません。法令で求められる場合を除き、製品機能のための通信は、Apple App StoreとRevenueCatによる購入と権利確認だけです。共有シートでファイルを送ると、受け取ったアプリやサービスがそれぞれのポリシーで扱います。</p>
  <h2>5. 利用者の権利</h2>
  <ul>
    <li><strong>閲覧と編集</strong>：アプリ内で書類とページの名前変更、並べ替え、削除ができます。</li>
    <li><strong>書き出し</strong>：PDFや画像を書き出すか、自分でバックアップを保管できます。</li>
    <li><strong>削除</strong>：個別の書類を削除するか、アプリを削除して端末内データを消せます。</li>
    <li><strong>退会手続きは不要</strong>：アカウントはありません。</li>
    <li><strong>定期購入の管理</strong>：年額プランは「設定 → Apple Account → サブスクリプション」で管理または解約できます。</li>
  </ul>
  <h2>6. 子どものプライバシー</h2>
  <p>本アプリは13歳未満の子ども向けに宣伝せず、子どもの個人情報を意図して集めません。保護者は書類を削除するか、アプリを削除できます。</p>
  <h2>7. ポリシーの更新</h2>
  <p>動作が変わるとき、特に新しい収集、通信、第三者提供があるときは、公開前に本ポリシーとプライバシーマニフェスト（<code>PrivacyInfo.xcprivacy</code>）を更新し、上記の日付を改めます。</p>
  <h2>8. 連絡先</h2>
  <p>このポリシーやデータの扱いについての質問：</p>
  <ul><li>メール：<a href="mailto:inkreads@163.com">inkreads@163.com</a></li><li>利用条件：<a href="{terms_href}">利用規約</a></li></ul>
  <p>受け取ってから30日以内の返信を目指します。</p>
""",
            "terms": f"""
  <p>MintScanへようこそ。この規約は、本アプリの利用について利用者と開発者のあいだの合意です。ダウンロード、インストール、または利用により、この規約に同意したものとします。同意しない場合は利用をやめ、アプリを削除してください。</p>
  <h2>1. 本アプリについて</h2>
  <ul>
    <li>本アプリは端末優先で広告のない書類スキャンと整理の道具です。スキャン、認識文字、設定は初期状態で端末内に保存されます。</li>
    <li>アカウントも開発者のサーバーもありません。</li>
    <li>通信するのは、MintScan Proの購入または復元、あるいは共有シートでファイルを送るときだけです。</li>
  </ul>
  <h2>2. ライセンス</h2>
  <ul>
    <li>所有または管理するAppleデバイス上で、個人的、非独占的、譲渡不可の利用を許諾します。</li>
    <li>リバースエンジニアリング、解析、改変、再配布、違法な利用はできません。</li>
    <li>撮影、読み込み、編集、書き出した内容は利用者の責任です。その材料を使う権利があることを確認してください。</li>
  </ul>
  <h2>3. MintScan Proとアプリ内課金</h2>
  <ul>
    <li><strong>プラン</strong>：MintScan ProはApp Storeで、買い切り（非消費型）と自動更新の年額プランとして販売します。対象のアカウントは7日間の無料体験を受けられる場合があります。価格と内容はApp Storeの確認画面に表示されます。</li>
    <li><strong>請求と更新</strong>：購入の確認時、または無料体験の終了時に解約していなければ、Apple Accountに請求されます。期間終了の少なくとも24時間前に自動更新をオフにしない限り、年額プランは更新されます。</li>
    <li><strong>管理、解約、復元</strong>：設定 → Apple Account → サブスクリプションで管理または解約できます。再インストールや機種変更のあとは、アプリ内で購入を復元できます。</li>
    <li><strong>無料の機能</strong>：撮影、読み込み、整理、署名、注釈、塗りつぶし、通常のPDF / 画像書き出しは無料です。購読が終わっても、端末内のスキャンは引き続き閲覧でき、基本形式で書き出せます。</li>
    <li><strong>確認と返金</strong>：支払い、税、返金はAppleがApp Storeの規則で扱います。権利状態はRevenueCatとApple StoreKitで確認し、その確認でスキャン書類はアップロードされません。</li>
  </ul>
  <h2>4. 利用者の内容</h2>
  <ul>
    <li>作成したスキャン、認識文字、署名、注釈は利用者のものです。</li>
    <li>データは初期状態で端末内に残ります。現在の版では端末間のiCloud同期は有効ではありません。</li>
    <li>アプリの削除や書類の削除で内容を戻せなくなることがあります。定期的に書き出すかバックアップしてください。</li>
  </ul>
  <h2>5. 免責</h2>
  <ul>
    <li>本アプリは現状有姿で提供されます。法令が認める範囲で、端末の故障、OS更新、誤操作、第三者サービスの停止、不可抗力によるデータ損失や中断について責任を負いません。</li>
    <li>OCR、証明写真、形式変換の結果は便宜のためのものです。用途ごとの公式要件に従ってください。</li>
  </ul>
  <h2>6. 変更と終了</h2>
  <ul>
    <li>本規約を更新することがあり、その場合はこのページの日付を改めます。</li>
    <li>いつでも利用をやめてアプリを削除できます。更新後も使い続ける場合、改定後の規約に同意したものとします。</li>
  </ul>
  <h2>7. 準拠法</h2>
  <ul>
    <li>本規約は、利用者の地域の強行的な消費者保護が別段を求める場合を除き、中華人民共和国の法律（抵触法の規則を除く）に準拠します。</li>
    <li>一部の条項が無効でも、残りの条項は有効です。</li>
    <li>App Storeで配布される場合、Appleのライセンス対象アプリケーションに関する条件も適用され、Appleが提供する強行的な保護を減らしません。</li>
  </ul>
  <h2>8. 連絡先</h2>
  <p>メール：<a href="mailto:inkreads@163.com">inkreads@163.com</a>。プライバシーは<a href="{privacy_href}">プライバシーポリシー</a>を見てください。Appleの標準使用許諾：<a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard EULA</a>。</p>
""",
        }
    }
    if code in blocks:
        return blocks[code][kind]
    source = PRIVACY if kind == "privacy" else TERMS
    if code not in source:
        raise KeyError(f"missing {kind} translation for {code}")
    return source[code]


def write_legal(code: str, kind: str) -> None:
    c = COPY[code]
    legal = LEGAL[code]
    row = locale_row(code)
    file_name = row[4] if kind == "privacy" else row[6]
    title = legal["privacy_title"] if kind == "privacy" else legal["terms_title"]
    heading = legal["privacy_h"] if kind == "privacy" else legal["terms_h"]
    summary = legal["privacy_sum"] if kind == "privacy" else legal["terms_sum"]
    html = head(code, kind, title, summary, f"{SITE}/{file_name}") + header(code, kind, c) + f"""
<main id="main" class="wrap">
<article class="legal">
  <p class="meta">{c["brand"]} · 1.1.0</p>
  <h1>{heading}</h1>
  <p class="dated">{legal["updated"]}</p>
  <div class="summary"><p>{summary}</p></div>
  <div class="legal-sheet">
  {legal_sections(code, kind)}
  </div>
</article>
</main>
""" + footer(code, c)
    (ROOT / file_name).write_text(html, encoding="utf-8")


def main() -> None:
    for code in COPY:
        write_home(code)
        write_support(code)
        write_legal(code, "privacy")
        write_legal(code, "terms")
        print("wrote", code)


if __name__ == "__main__":
    main()
