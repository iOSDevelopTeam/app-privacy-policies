"""Full privacy and terms bodies for locales that previously fell back to English."""

PRIVACY = {}
TERMS = {}

PRIVACY["ko"] = """
  <p>MintScan(이하 “앱”)을 이용해 주셔서 감사합니다. 이 방침은 앱이 실제로 처리하는 데이터, 처리 방식, 이용자가 가진 통제 수단을 설명합니다. 모든 내용은 현재 버전의 실제 동작과 일치합니다.</p>
  <h2>1. 앱이 처리하는 데이터</h2>
  <h3>1.1 이용자가 만드는 콘텐츠(기본적으로 기기에 저장)</h3>
  <ul>
    <li><strong>스캔 문서</strong>: 카메라 촬영 또는 사진 가져오기로 만든 페이지 이미지, 보정과 필터 결과, 페이지 순서, 문서 제목.</li>
    <li><strong>폴더와 정리 정보</strong>: 만든 폴더와 검색에 쓰는 제목 정보.</li>
    <li><strong>인식한 글</strong>: 보기, 복사, 검색 가능한 PDF 등에 쓰는 기기 내 OCR 결과.</li>
    <li><strong>서명과 주석</strong>: 손글씨 서명, 페이지 주석, 개인정보 가리기 영역.</li>
    <li><strong>증명사진</strong>: 고른 규격으로 기기에서 배경을 지우고 바꾼 미리보기와 내보내기 파일.</li>
    <li><strong>환경설정</strong>: 기본 용지와 화질, 워터마크 문구, 앱 잠금, 최근 용도 문구 등의 설정.</li>
    <li><strong>PDF 열기 암호와 기기 백업</strong>: 내보낸 PDF에 열기 암호를 설정하면 암호는 이용자가 보관합니다. 기기 전체 백업은 암호화되지 않은 ZIP이며, 보호된 위치에 보관하는 것이 좋습니다.</li>
  </ul>
  <p>이 데이터는 앱 샌드박스와 Application Support 폴더에 저장됩니다. <strong>앱은 이 내용을 개발자 서버로 올리지 않으며, 광고나 마케팅에도 쓰지 않습니다.</strong></p>
  <h3>1.2 iCloud 동기화와 공유 링크</h3>
  <ul>
    <li>현재 공개 버전은 기기 간 iCloud 동기화와 iCloud 기반 공개 공유 링크를 <strong>켜지 않았습니다</strong>. 스캔은 기본적으로 기기에만 남습니다.</li>
    <li>이후 버전에서 이 기능을 켜면 데이터는 <strong>이용자 본인의 Apple 계정</strong> 비공개 iCloud 컨테이너(예: <code>iCloud.com.shavekevin.mintscan</code>)에만 기록되며 개발자는 볼 수 없습니다. 켜기 전에 이 방침과 개인정보 매니페스트를 업데이트합니다.</li>
  </ul>
  <h3>1.3 앱 내 구입(Apple StoreKit 및 RevenueCat)</h3>
  <ul>
    <li>결제와 청구는 <strong>Apple StoreKit / App Store</strong>가 처리합니다. 앱은 카드 번호나 전체 결제 정보를 <strong>받지 않습니다</strong>.</li>
    <li>MintScan Pro(평생 이용권 / 7일 무료 체험이 있는 연간 구독)의 구입, 복원, 권한 상태는 <strong>RevenueCat</strong>으로 확인하고 동기화합니다(App Store 서버 알림 포함). 확인 대상은 구입·구독 식별자와 상태뿐이며, 스캔 이미지, 인식한 글, 서명은 <strong>업로드하지 않습니다</strong>.</li>
    <li>앱은 광고 SDK를 넣지 않으며 스캔 내용을 마케팅 분석에 쓰지 않습니다.</li>
  </ul>
  <h3>1.4 수집하지 않는 정보</h3>
  <ul>
    <li>제3자 광고 SDK, 앱 간 추적 프레임워크, ATT 추적 요청이 없습니다.</li>
    <li>위치, 연락처, 건강 데이터를 수집하지 않으며 스캔 본문이나 인식한 글을 분석 플랫폼으로 올리지 않습니다.</li>
    <li>개발자 업무 서버가 없습니다.</li>
  </ul>
  <h3>1.5 Apple이 수집하는 진단 정보</h3>
  <ul><li>시스템 설정에서 개발자와 분석 공유를 허용하면 Apple이 충돌 등의 집계 진단을 App Store Connect에 제공할 수 있습니다. 스캔 이미지나 인식 본문은 포함되지 않습니다.</li></ul>
  <h3>1.6 권한</h3>
  <p>앱은 해당 기능을 쓸 때만 다음 권한을 요청합니다.</p>
  <ul>
    <li><strong>카메라</strong>: 문서, 신분증, 코드 촬영. 이미지는 기기에서 처리합니다.</li>
    <li><strong>사진</strong>: 시스템 선택기로 가져오고, 선택에 따라 스캔이나 증명사진을 저장합니다. 가져올 때 전체 보관함에 접근하지 않습니다.</li>
    <li><strong>Face ID / Touch ID</strong>: 앱 잠금을 켠 뒤에만, 문서를 보는 사람이 본인인지 확인합니다.</li>
  </ul>
  <p>위치, 마이크, 연락처, 건강 등의 권한은 요청하지 않습니다.</p>
  <h2>2. 데이터 사용</h2>
  <p>스캔, 인식한 글, 기기 설정은 촬영과 가져오기, 가장자리 찾기와 보정, 필터, 페이지 관리, OCR, 내보내기와 공유, 서명과 주석, 증명사진, 워터마크와 PDF 열기 암호, 기기 전체 백업, MintScan Pro 권한 확인에만 사용됩니다.</p>
  <h2>3. 저장과 보관</h2>
  <ul>
    <li><strong>기기 저장</strong>: 앱 샌드박스의 문서 보관함, 페이지 이미지, 서명, 환경설정.</li>
    <li><strong>내보내기와 백업</strong>: 언제든 PDF나 이미지를 내보내거나 기기 전체 백업(암호화되지 않은 ZIP, 원본과 인식한 글 포함)을 만들 수 있습니다. 백업 파일은 보호된 위치에 보관하세요.</li>
    <li><strong>보관 기간</strong>: 문서를 삭제하거나 앱을 삭제할 때까지 남습니다. 앱을 삭제하면 기기의 스캔 데이터가 모두 지워집니다.</li>
  </ul>
  <h2>4. 공유</h2>
  <p>앱은 스캔이나 개인정보를 판매하지 않습니다. 법령이 요구하는 경우를 제외하면, 제품 기능을 위한 통신은 Apple App Store와 RevenueCat의 구입 및 권한 확인뿐입니다. 시스템 공유 시트로 파일을 보내면 받는 앱이나 서비스가 자체 방침에 따라 처리합니다.</p>
  <h2>5. 이용자 권리</h2>
  <ul>
    <li><strong>보기와 편집</strong>: 앱에서 문서와 페이지의 이름을 바꾸고, 순서를 바꾸고, 삭제할 수 있습니다.</li>
    <li><strong>내보내기</strong>: PDF나 이미지를 내보내거나 직접 백업을 보관할 수 있습니다.</li>
    <li><strong>삭제</strong>: 개별 문서를 삭제하거나 앱을 삭제해 기기 데이터를 지울 수 있습니다.</li>
    <li><strong>탈퇴 절차 없음</strong>: 계정 체계가 없습니다.</li>
    <li><strong>구독 관리</strong>: 연간 구독은 설정 → Apple 계정 → 구독에서 관리하거나 해지할 수 있습니다.</li>
  </ul>
  <h2>6. 아동 개인정보</h2>
  <p>앱은 13세 미만 아동을 대상으로 홍보하지 않으며, 아동의 개인정보를 고의로 수집하지 않습니다. 보호자는 문서를 삭제하거나 앱을 삭제할 수 있습니다.</p>
  <h2>7. 방침 업데이트</h2>
  <p>동작이 바뀔 때, 특히 새로운 수집, 통신, 제3자 제공이 생기면 공개 전에 이 방침과 개인정보 매니페스트(<code>PrivacyInfo.xcprivacy</code>)를 업데이트하고 위 날짜를 고칩니다.</p>
  <h2>8. 문의</h2>
  <p>이 방침이나 데이터 처리에 대한 질문:</p>
  <ul><li>이메일: <a href="mailto:inkreads@163.com">inkreads@163.com</a></li><li>이용 조건: <a href="terms-of-use-ko.html">이용 약관</a></li></ul>
  <p>요청을 받은 뒤 30일 안에 답하는 것을 목표로 합니다.</p>
"""

TERMS["ko"] = """
  <p>MintScan을 이용해 주셔서 감사합니다. 이 약관은 앱 이용에 관한 이용자와 개발자 사이의 합의입니다. 앱을 다운로드, 설치 또는 사용하면 이 약관에 동의한 것으로 봅니다. 동의하지 않으면 사용을 중단하고 앱을 삭제하세요.</p>
  <h2>1. 앱에 대하여</h2>
  <ul>
    <li>앱은 기기 우선이며 광고가 없는 문서 스캔·정리 도구입니다. 스캔, 인식한 글, 설정은 기본적으로 기기에 저장됩니다.</li>
    <li>계정 체계와 개발자 업무 서버가 없습니다.</li>
    <li>통신은 MintScan Pro 구입 또는 복원, 또는 시스템 공유 시트로 파일을 보낼 때만 일어납니다.</li>
  </ul>
  <h2>2. 라이선스</h2>
  <ul>
    <li>소유하거나 관리하는 Apple 기기에서 개인적, 비독점적, 양도 불가능한 사용을 허락합니다.</li>
    <li>역공학, 크랙, 수정, 재배포, 불법 사용을 할 수 없습니다.</li>
    <li>촬영, 가져오기, 편집, 내보낸 내용은 이용자 책임입니다. 해당 자료를 사용할 권리가 있는지 확인하세요.</li>
  </ul>
  <h2>3. MintScan Pro와 앱 내 구입</h2>
  <ul>
    <li><strong>요금제</strong>: MintScan Pro는 App Store에서 평생 이용권(비소모성)과 자동 갱신 연간 구독으로 판매됩니다. 자격이 되는 계정은 7일 무료 체험을 받을 수 있습니다. 가격과 혜택은 App Store 확인 화면에 표시됩니다.</li>
    <li><strong>청구와 갱신</strong>: 구입을 확인하거나, 무료 체험이 끝날 때 해지하지 않으면 Apple 계정으로 청구됩니다. 기간이 끝나기 최소 24시간 전에 자동 갱신을 끄지 않으면 연간 구독이 갱신됩니다.</li>
    <li><strong>관리, 해지, 복원</strong>: 설정 → Apple 계정 → 구독에서 관리하거나 해지할 수 있습니다. 다시 설치하거나 기기를 바꾼 뒤에는 앱에서 구입을 복원할 수 있습니다.</li>
    <li><strong>무료 기능</strong>: 촬영, 가져오기, 정리, 서명, 주석, 개인정보 가리기, 일반 PDF / 이미지 내보내기는 무료입니다. 구독이 끝나도 기기의 스캔은 계속 볼 수 있고 기본 형식으로 내보낼 수 있습니다.</li>
    <li><strong>확인과 환불</strong>: 결제, 세금, 환불은 Apple이 App Store 규칙에 따라 처리합니다. 권한 상태는 RevenueCat과 Apple StoreKit으로 확인하며, 그 확인으로 스캔 문서를 업로드하지 않습니다.</li>
  </ul>
  <h2>4. 이용자 콘텐츠</h2>
  <ul>
    <li>만든 스캔, 인식한 글, 서명, 주석은 이용자의 것입니다.</li>
    <li>데이터는 기본적으로 기기에 남습니다. 현재 버전에서는 기기 간 iCloud 동기화가 켜져 있지 않습니다.</li>
    <li>앱이나 문서를 삭제하면 내용을 되돌릴 수 없을 수 있습니다. 정기적으로 내보내거나 백업하세요.</li>
  </ul>
  <h2>5. 면책</h2>
  <ul>
    <li>앱은 있는 그대로 제공됩니다. 법이 허용하는 범위에서 기기 고장, OS 업데이트, 오용, 제3자 서비스 중단, 불가항력으로 인한 데이터 손실이나 중단에 책임지지 않습니다.</li>
    <li>OCR, 증명사진, 형식 변환 결과는 편의를 위한 것입니다. 용도별 공식 요건을 따르세요.</li>
  </ul>
  <h2>6. 변경과 종료</h2>
  <ul>
    <li>약관을 업데이트할 수 있으며, 그 경우 이 페이지의 날짜를 고칩니다.</li>
    <li>언제든 사용을 중단하고 앱을 삭제할 수 있습니다. 업데이트 뒤에도 계속 사용하면 개정된 약관에 동의한 것으로 봅니다.</li>
  </ul>
  <h2>7. 준거법</h2>
  <ul>
    <li>이용자 지역의 강행 소비자 보호가 달리 요구하지 않는 한, 이 약관은 중화인민공화국 법률(저촉법 규칙 제외)을 따릅니다.</li>
    <li>일부 조항이 무효여도 나머지 조항은 유효합니다.</li>
    <li>App Store로 배포될 때 Apple의 라이선스 대상 애플리케이션 조건도 적용되며, Apple이 제공하는 강행 보호를 줄이지 않습니다.</li>
  </ul>
  <h2>8. 문의</h2>
  <p>이메일: <a href="mailto:inkreads@163.com">inkreads@163.com</a>. 개인정보는 <a href="privacy-policy-ko.html">개인정보 처리방침</a>을 보세요. Apple 표준 사용권 계약: <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard EULA</a>.</p>
"""

PRIVACY["de"] = """
  <p>Willkommen bei MintScan (die „App“). Diese Erklärung beschreibt, welche Daten die App tatsächlich verarbeitet, wie das geschieht und welche Kontrolle Sie haben. Jede Aussage entspricht dem Verhalten der aktuellen Version.</p>
  <h2>1. Daten, die die App verarbeitet</h2>
  <h3>1.1 Inhalte, die Sie erstellen (standardmäßig auf dem Gerät)</h3>
  <ul>
    <li><strong>Gescannte Dokumente</strong>: Seitenbilder aus Kamera oder Fotomediathek, Zuschnitt- und Filterergebnisse, Seitenreihenfolge und Titel.</li>
    <li><strong>Ordner und Ordnung</strong>: von Ihnen angelegte Ordner und Titelangaben für die Suche.</li>
    <li><strong>Erkannter Text</strong>: OCR-Ergebnisse auf dem Gerät zum Anzeigen, Kopieren und für durchsuchbare PDFs.</li>
    <li><strong>Unterschriften und Markierungen</strong>: handschriftliche Unterschriften, Anmerkungen und Schwärzungsbereiche.</li>
    <li><strong>Passfotos</strong>: Freistellen und Hintergrundwechsel auf dem Gerät für das gewählte Format.</li>
    <li><strong>Einstellungen</strong>: Standardpapier und Qualität, Wasserzeichentext, App-Sperre, zuletzt genutzte Zweckformulierungen.</li>
    <li><strong>PDF-Öffnungspasswörter und lokale Backups</strong>: Wenn Sie für ein exportiertes PDF ein Öffnungspasswort setzen, bewahren Sie es selbst auf. Lokale Vollbackups werden als unverschlüsselte ZIP-Archive exportiert und sollten an einem geschützten Ort liegen.</li>
  </ul>
  <p>Diese Daten liegen in der App-Sandbox und in Application Support. <strong>Die App lädt sie nicht auf Server des Entwicklers hoch und nutzt sie nicht für Werbung oder Marketing.</strong></p>
  <h3>1.2 iCloud-Sync und Freigabelinks</h3>
  <ul>
    <li>Die aktuelle Version <strong>aktiviert weder</strong> geräteübergreifenden iCloud-Sync noch öffentliche Freigabelinks. Scans bleiben standardmäßig auf dem Gerät.</li>
    <li>Wenn eine spätere Version diese Funktionen einschaltet, werden Daten nur in den privaten iCloud-Container <strong>Ihres Apple Accounts</strong> geschrieben (zum Beispiel <code>iCloud.com.shavekevin.mintscan</code>), den der Entwickler nicht lesen kann. Vor der Aktivierung werden diese Erklärung und das Datenschutzmanifest aktualisiert.</li>
  </ul>
  <h3>1.3 In-App-Käufe (Apple StoreKit und RevenueCat)</h3>
  <ul>
    <li>Zahlung und Abrechnung übernimmt <strong>Apple StoreKit / der App Store</strong>. Die App erhält <strong>keine</strong> vollständigen Zahlungsdaten.</li>
    <li>Käufe, Wiederherstellungen und der Berechtigungsstatus von MintScan Pro (Einmalkauf / Jahresabo mit 7-Tage-Test) werden mit <strong>RevenueCat</strong> geprüft und synchronisiert, einschließlich App-Store-Serverbenachrichtigungen. Geprüft werden nur Kauf- und Abo-Kennungen und der Status. Scanbilder, erkannter Text und Unterschriften werden <strong>nicht</strong> hochgeladen.</li>
    <li>Die App bindet keine Werbe-SDKs ein und nutzt Scaninhalte nicht für Marketinganalysen.</li>
  </ul>
  <h3>1.4 Informationen, die die App nicht erhebt</h3>
  <ul>
    <li>Keine Werbe-SDKs Dritter, kein appübergreifendes Tracking und keine ATT-Abfrage.</li>
    <li>Keine Erhebung von Standort, Kontakten oder Gesundheitsdaten und kein Hochladen von Scanbildern oder OCR-Text auf Analyseplattformen.</li>
    <li>Kein eigener Backend-Server des Entwicklers.</li>
  </ul>
  <h3>1.5 Diagnosedaten von Apple</h3>
  <ul><li>Wenn Sie in den Systemeinstellungen die Weitergabe von Analysen an Entwickler erlauben, kann Apple aggregierte Absturz- und Leistungsdaten in App Store Connect bereitstellen. Scanbilder oder OCR-Text sind darin nicht enthalten.</li></ul>
  <h3>1.6 Berechtigungen</h3>
  <p>Die App fragt Berechtigungen nur, wenn Sie die zugehörige Funktion nutzen:</p>
  <ul>
    <li><strong>Kamera</strong>: Dokumente, Ausweise und Codes aufnehmen; die Verarbeitung bleibt auf dem Gerät.</li>
    <li><strong>Fotos</strong>: Import über die Systemauswahl; Scans oder Passfotos speichern, wenn Sie das wählen. Der Import gewährt keinen Zugriff auf die gesamte Mediathek.</li>
    <li><strong>Face ID / Touch ID</strong>: nur nach dem Einschalten der App-Sperre, um zu bestätigen, dass Sie die Dokumente ansehen.</li>
  </ul>
  <p>Standort, Mikrofon, Kontakte oder Gesundheit werden nicht angefragt.</p>
  <h2>2. Verwendung der Daten</h2>
  <p>Scans, erkannter Text und lokale Einstellungen dienen nur den App-Funktionen: Aufnahme und Import, Kantenerkennung und Korrektur, Filter, Seitenverwaltung, OCR, Export und Teilen, Unterschriften und Markierungen, Passfotos, Wasserzeichen und PDF-Öffnungspasswörter, lokale Vollbackups sowie die Prüfung der MintScan-Pro-Berechtigung.</p>
  <h2>3. Speicherung und Aufbewahrung</h2>
  <ul>
    <li><strong>Speicher auf dem Gerät</strong>: Bibliothek, Seitenbilder, Unterschriften und Einstellungen in der App-Sandbox.</li>
    <li><strong>Export und Backup</strong>: Sie können jederzeit PDF oder Bilder exportieren oder ein lokales Vollbackup erstellen (unverschlüsseltes ZIP mit Originalen und erkanntem Text). Bewahren Sie die Backup-Dateien an einem geschützten Ort auf.</li>
    <li><strong>Aufbewahrung</strong>: Lokale Daten bleiben, bis Sie Dokumente löschen oder die App deinstallieren. Die Deinstallation entfernt alle lokalen Scandaten.</li>
  </ul>
  <h2>4. Weitergabe</h2>
  <p>Die App verkauft Ihre Scans oder personenbezogenen Daten nicht. Außer bei gesetzlicher Pflicht sind die einzigen Netzverbindungen für Produktfunktionen Kauf- und Berechtigungsprüfungen mit dem Apple App Store und RevenueCat. Wenn Sie eine Datei über das Teilen-Menü senden, verarbeitet die Ziel-App oder der Dienst den Inhalt nach ihrer eigenen Richtlinie.</p>
  <h2>5. Ihre Rechte</h2>
  <ul>
    <li><strong>Ansehen und bearbeiten</strong>: Dokumente und Seiten in der App umbenennen, neu ordnen und löschen.</li>
    <li><strong>Exportieren</strong>: PDF oder Bilder exportieren oder eigene lokale Backups behalten.</li>
    <li><strong>Löschen</strong>: einzelne Dokumente löschen oder die App deinstallieren, um lokale Daten zu entfernen.</li>
    <li><strong>Kein Konto zum Schließen</strong>: Es gibt kein Kontosystem.</li>
    <li><strong>Abo verwalten</strong>: Jahresabos verwalten oder kündigen Sie unter Einstellungen → Apple Account → Abonnements.</li>
  </ul>
  <h2>6. Datenschutz von Kindern</h2>
  <p>Die App richtet sich nicht an Kinder unter 13 Jahren und erhebt deren personenbezogene Daten nicht wissentlich. Eltern können Dokumente löschen oder die App deinstallieren.</p>
  <h2>7. Änderungen dieser Erklärung</h2>
  <p>Wenn sich das Verhalten ändert, insbesondere bei neuer Erhebung, Netzverbindung oder Weitergabe an Dritte, aktualisieren wir diese Erklärung und das Datenschutzmanifest (<code>PrivacyInfo.xcprivacy</code>) vor der Veröffentlichung und passen das Datum oben an.</p>
  <h2>8. Kontakt</h2>
  <p>Fragen zu dieser Erklärung oder zur Datenverarbeitung:</p>
  <ul><li>E-Mail: <a href="mailto:inkreads@163.com">inkreads@163.com</a></li><li>Nutzungsbedingungen: <a href="terms-of-use-de.html">Nutzungsbedingungen</a></li></ul>
  <p>Wir antworten in der Regel innerhalb von 30 Tagen.</p>
"""

TERMS["de"] = """
  <p>Willkommen bei MintScan. Diese Bedingungen sind eine Vereinbarung zwischen Ihnen und dem Entwickler. Mit dem Laden, Installieren oder Nutzen der App stimmen Sie diesen Bedingungen zu. Wenn Sie nicht zustimmen, nutzen Sie die App nicht weiter und deinstallieren Sie sie.</p>
  <h2>1. Über die App</h2>
  <ul>
    <li>Die App ist ein lokaler, werbefreier Scanner zum Aufnehmen und Ordnen von Dokumenten. Scans, erkannter Text und Einstellungen bleiben standardmäßig auf Ihrem Gerät.</li>
    <li>Es gibt kein Kontosystem und keinen eigenen Server des Entwicklers.</li>
    <li>Eine Netzverbindung entsteht beim Kauf oder Wiederherstellen von MintScan Pro oder wenn Sie Dateien über das Teilen-Menü senden.</li>
  </ul>
  <h2>2. Lizenz</h2>
  <ul>
    <li>Wir gewähren Ihnen eine persönliche, nicht ausschließliche, nicht übertragbare Lizenz zur Nutzung der App auf Apple-Geräten, die Sie besitzen oder kontrollieren.</li>
    <li>Sie dürfen die App nicht zurückentwickeln, knacken, verändern, weitergeben oder rechtswidrig nutzen.</li>
    <li>Sie sind für Inhalte verantwortlich, die Sie aufnehmen, importieren, bearbeiten oder exportieren, und dafür, die nötigen Rechte an diesem Material zu haben.</li>
  </ul>
  <h2>3. MintScan Pro und In-App-Käufe</h2>
  <ul>
    <li><strong>Angebote</strong>: MintScan Pro wird im App Store als einmaliger Kauf und als automatisch verlängertes Jahresabo verkauft. Berechtigte Accounts können eine 7-tägige Testphase erhalten. Preise und Leistungen stehen auf dem Bestätigungsblatt des App Store.</li>
    <li><strong>Abrechnung und Verlängerung</strong>: Der Betrag wird Ihrem Apple Account bei Bestätigung belastet, oder wenn eine Testphase endet und Sie nicht gekündigt haben. Jahresabos verlängern sich, sofern die automatische Verlängerung nicht mindestens 24 Stunden vor Periodenende ausgeschaltet wird.</li>
    <li><strong>Verwalten, kündigen, wiederherstellen</strong>: Verwalten oder kündigen Sie unter Einstellungen → Apple Account → Abonnements. Nach Neuinstallation oder Gerätewechsel können Sie Käufe in der App wiederherstellen.</li>
    <li><strong>Kostenlose Funktionen</strong>: Aufnahme, Import, Ordnen, Unterschriften, Markierungen, Schwärzen und der normale PDF- oder Bildexport bleiben kostenlos. Vorhandene lokale Scans bleiben nach Ende eines Abos verfügbar.</li>
    <li><strong>Prüfung und Erstattung</strong>: Zahlung, Steuern und Erstattungen übernimmt Apple nach den Regeln des App Store. MintScan-Pro-Berechtigungen werden mit RevenueCat und Apple StoreKit geprüft; dabei werden keine Scandokumente hochgeladen.</li>
  </ul>
  <h2>4. Ihre Inhalte</h2>
  <ul>
    <li>Scans, erkannter Text, Unterschriften und Markierungen, die Sie erstellen, gehören Ihnen.</li>
    <li>Daten bleiben standardmäßig auf Ihrem Gerät. Geräteübergreifender iCloud-Sync ist in der aktuellen Version nicht aktiv.</li>
    <li>Deinstallation oder Löschen von Dokumenten kann Inhalte unwiederbringlich machen. Exportieren oder sichern Sie regelmäßig.</li>
  </ul>
  <h2>5. Haftungsausschluss</h2>
  <ul>
    <li>Die App wird „wie besehen“ bereitgestellt. Soweit gesetzlich zulässig, haften wir nicht für Datenverlust oder Unterbrechung durch Gerätefehler, Systemupdates, Fehlbedienung, Ausfälle Dritter oder höhere Gewalt.</li>
    <li>OCR-, Passfoto- und Umwandlungsergebnisse dienen der Orientierung. Maßgeblich sind die offiziellen Anforderungen Ihres Verwendungszwecks.</li>
  </ul>
  <h2>6. Änderungen und Beendigung</h2>
  <ul>
    <li>Wir können diese Bedingungen aktualisieren und das Datum auf dieser Seite anpassen.</li>
    <li>Sie können die Nutzung jederzeit beenden und die App deinstallieren. Die weitere Nutzung nach einem Update gilt als Annahme der geänderten Bedingungen.</li>
  </ul>
  <h2>7. Anwendbares Recht</h2>
  <ul>
    <li>Diese Bedingungen unterliegen dem Recht der Volksrepublik China ohne Kollisionsnormen, soweit zwingende Verbraucherschutzvorschriften an Ihrem Ort nichts anderes verlangen.</li>
    <li>Ist eine Klausel unwirksam, bleiben die übrigen Klauseln in Kraft.</li>
    <li>Bei Vertrieb über den App Store gelten zusätzlich Apples Bedingungen für lizenzierte Apps; sie mindern nicht den zwingenden Schutz, den Apple gewährt.</li>
  </ul>
  <h2>8. Kontakt</h2>
  <p>E-Mail: <a href="mailto:inkreads@163.com">inkreads@163.com</a>. Datenschutz: <a href="privacy-policy-de.html">Datenschutzerklärung</a>. Apples Standardlizenz: <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard EULA</a>.</p>
"""

PRIVACY["fr"] = """
  <p>Bienvenue dans MintScan (l’« App »). Cette politique explique quelles données l’App traite réellement, comment elles sont traitées et quels contrôles vous avez. Chaque point correspond au comportement de la version actuelle.</p>
  <h2>1. Données traitées par l’App</h2>
  <h3>1.1 Contenus que vous créez (stockés sur l’appareil par défaut)</h3>
  <ul>
    <li><strong>Documents numérisés</strong> : images de pages issues de l’appareil photo ou de la photothèque, résultats de recadrage et de filtre, ordre des pages et titres.</li>
    <li><strong>Dossiers et classement</strong> : dossiers que vous créez et titres utilisés pour la recherche.</li>
    <li><strong>Texte reconnu</strong> : résultats d’OCR sur l’appareil, utilisés pour l’affichage, la copie et le PDF consultable.</li>
    <li><strong>Signatures et annotations</strong> : signatures manuscrites, annotations et zones de masquage.</li>
    <li><strong>Photos d’identité</strong> : détourage et changement de fond réalisés sur l’appareil pour le format choisi.</li>
    <li><strong>Préférences</strong> : papier et qualité par défaut, texte du filigrane, verrouillage, formulations d’usage récentes.</li>
    <li><strong>Mots de passe d’ouverture PDF et sauvegardes locales</strong> : si vous définissez un mot de passe d’ouverture sur un PDF exporté, vous le conservez ; les sauvegardes locales complètes sont exportées en archives ZIP non chiffrées et doivent être rangées dans un endroit protégé.</li>
  </ul>
  <p>Ces données restent dans le bac à sable de l’App et dans Application Support. <strong>L’App ne les envoie pas vers des serveurs du développeur et ne les utilise pas pour la publicité ou le marketing.</strong></p>
  <h3>1.2 Synchronisation iCloud et liens de partage</h3>
  <ul>
    <li>La version actuelle <strong>n’active pas</strong> la synchronisation iCloud entre appareils ni les liens de partage publics. Les scans restent sur l’appareil par défaut.</li>
    <li>Si une version ultérieure active ces fonctions, les données seront écrites uniquement dans le conteneur iCloud privé de <strong>votre compte Apple</strong> (par exemple <code>iCloud.com.shavekevin.mintscan</code>), que le développeur ne peut pas lire. Cette politique et le manifeste de confidentialité seront mis à jour avant cette activation.</li>
  </ul>
  <h3>1.3 Achats intégrés (Apple StoreKit et RevenueCat)</h3>
  <ul>
    <li>Le paiement et la facturation sont traités par <strong>Apple StoreKit / l’App Store</strong>. L’App <strong>ne reçoit jamais</strong> vos données de paiement complètes.</li>
    <li>Les achats, restaurations et droits de MintScan Pro (achat unique / abonnement annuel avec essai de 7 jours) sont validés et synchronisés avec <strong>RevenueCat</strong>, y compris les notifications serveur de l’App Store. Cette validation porte uniquement sur les identifiants et l’état d’achat ou d’abonnement. Elle <strong>n’envoie pas</strong> vos images de scan, le texte reconnu ni les signatures.</li>
    <li>L’App n’intègre pas de SDK publicitaire et n’utilise pas le contenu des scans pour des analyses marketing.</li>
  </ul>
  <h3>1.4 Informations que l’App ne collecte pas</h3>
  <ul>
    <li>Aucun SDK publicitaire tiers, aucun cadre de suivi entre apps, aucune demande ATT.</li>
    <li>Aucune collecte de localisation, de contacts ou de données de santé, et aucun envoi d’images de scan ou de texte OCR vers des plateformes d’analyse.</li>
    <li>Aucun serveur métier du développeur.</li>
  </ul>
  <h3>1.5 Diagnostics collectés par Apple</h3>
  <ul><li>Si vous autorisez le partage d’analyses avec les développeurs dans les réglages système, Apple peut fournir des données agrégées de plantage et de performance dans App Store Connect. Ces données n’incluent pas vos images de scan ni le texte OCR.</li></ul>
  <h3>1.6 Autorisations</h3>
  <p>L’App demande une autorisation seulement lorsque vous utilisez la fonction correspondante :</p>
  <ul>
    <li><strong>Appareil photo</strong> : photographier documents, pièces d’identité et codes ; le traitement reste sur l’appareil.</li>
    <li><strong>Photos</strong> : import via le sélecteur système ; enregistrement des scans ou photos d’identité si vous le choisissez. L’import n’ouvre pas toute la photothèque.</li>
    <li><strong>Face ID / Touch ID</strong> : seulement après activation du verrouillage, pour confirmer que c’est bien vous qui consultez les documents.</li>
  </ul>
  <p>L’App ne demande pas la localisation, le micro, les contacts ni les données de santé.</p>
  <h2>2. Utilisation des données</h2>
  <p>Vos scans, le texte reconnu et les réglages locaux servent uniquement aux fonctions de l’App : capture et import, détection des bords et correction, filtres, gestion des pages, OCR, export et partage, signatures et annotations, photos d’identité, filigranes et mots de passe d’ouverture PDF, sauvegardes locales complètes, et vérification des droits MintScan Pro.</p>
  <h2>3. Stockage et conservation</h2>
  <ul>
    <li><strong>Stockage sur l’appareil</strong> : bibliothèque, images de pages, signatures et préférences dans le bac à sable.</li>
    <li><strong>Export et sauvegarde</strong> : vous pouvez à tout moment exporter un PDF ou des images, ou créer une sauvegarde locale complète (ZIP non chiffré contenant les originaux et le texte reconnu). Rangez les fichiers de sauvegarde dans un endroit protégé.</li>
    <li><strong>Conservation</strong> : les données locales restent jusqu’à la suppression des documents ou la désinstallation. La désinstallation efface toutes les données de scan locales.</li>
  </ul>
  <h2>4. Partage</h2>
  <p>L’App ne vend pas vos scans ni vos informations personnelles. Sauf obligation légale, ses seules connexions réseau pour les fonctions du produit sont la validation d’achat et de droits avec l’App Store d’Apple et RevenueCat. Lorsque vous envoyez un fichier avec la feuille de partage, l’app ou le service destinataire traite ce contenu selon sa propre politique.</p>
  <h2>5. Vos droits</h2>
  <ul>
    <li><strong>Consulter et modifier</strong> : renommer, réordonner et supprimer documents et pages dans l’App.</li>
    <li><strong>Exporter</strong> : exporter PDF ou images, ou conserver vos propres sauvegardes locales.</li>
    <li><strong>Supprimer</strong> : supprimer des documents ou désinstaller l’App pour effacer les données locales.</li>
    <li><strong>Aucun compte à fermer</strong> : il n’y a pas de système de compte.</li>
    <li><strong>Gestion de l’abonnement</strong> : gérez ou annulez l’abonnement annuel dans Réglages → Compte Apple → Abonnements.</li>
  </ul>
  <h2>6. Confidentialité des enfants</h2>
  <p>L’App ne s’adresse pas aux enfants de moins de 13 ans et ne collecte pas sciemment leurs informations personnelles. Les parents peuvent supprimer des documents ou désinstaller l’App.</p>
  <h2>7. Mises à jour de cette politique</h2>
  <p>Lorsque le comportement change, notamment en cas de nouvelle collecte, de connexion réseau ou de partage avec un tiers, nous mettons à jour cette politique et le manifeste de confidentialité (<code>PrivacyInfo.xcprivacy</code>) avant publication, et nous actualisons la date ci-dessus.</p>
  <h2>8. Contact</h2>
  <p>Questions sur cette politique ou le traitement des données :</p>
  <ul><li>E-mail : <a href="mailto:inkreads@163.com">inkreads@163.com</a></li><li>Conditions : <a href="terms-of-use-fr.html">Conditions d’utilisation</a></li></ul>
  <p>Nous visons une réponse sous 30 jours.</p>
"""

TERMS["fr"] = """
  <p>Bienvenue dans MintScan. Ces conditions forment un accord entre vous et le développeur. En téléchargeant, installant ou utilisant l’App, vous acceptez ces conditions. Si vous n’êtes pas d’accord, cessez d’utiliser l’App et désinstallez-la.</p>
  <h2>1. À propos de l’App</h2>
  <ul>
    <li>L’App est un scanner de documents local et sans publicité. Les scans, le texte reconnu et les réglages restent sur votre appareil par défaut.</li>
    <li>Il n’y a ni système de compte ni serveur du développeur.</li>
    <li>L’App se connecte lorsque vous achetez ou restaurez MintScan Pro, ou lorsque vous envoyez des fichiers avec la feuille de partage.</li>
  </ul>
  <h2>2. Licence</h2>
  <ul>
    <li>Nous vous accordons une licence personnelle, non exclusive et non transférable pour utiliser l’App sur les appareils Apple que vous possédez ou contrôlez.</li>
    <li>Vous ne pouvez pas faire d’ingénierie inverse, contourner, modifier, redistribuer ou utiliser l’App de façon illicite.</li>
    <li>Vous êtes responsable des contenus que vous capturez, importez, modifiez ou exportez, et du fait de disposer des droits nécessaires sur ces documents.</li>
  </ul>
  <h2>3. MintScan Pro et achats intégrés</h2>
  <ul>
    <li><strong>Offres</strong> : MintScan Pro est vendu sur l’App Store sous forme d’achat unique et d’abonnement annuel à renouvellement automatique. Les comptes éligibles peuvent bénéficier d’un essai de 7 jours. Les prix et avantages figurent sur la feuille de confirmation de l’App Store.</li>
    <li><strong>Facturation et renouvellement</strong> : le montant est débité de votre compte Apple à la confirmation, ou à la fin de l’essai si vous n’avez pas annulé. L’abonnement annuel se renouvelle sauf si le renouvellement automatique est désactivé au moins 24 heures avant la fin de la période.</li>
    <li><strong>Gérer, annuler, restaurer</strong> : gérez ou annulez dans Réglages → Compte Apple → Abonnements. Après réinstallation ou changement d’appareil, restaurez les achats dans l’App.</li>
    <li><strong>Fonctions gratuites</strong> : capture, import, rangement, signatures, annotations, masquage et export PDF ou image ordinaire restent gratuits. Les scans locaux restent disponibles après la fin d’un abonnement.</li>
    <li><strong>Validation et remboursement</strong> : paiement, taxes et remboursements sont traités par Apple selon les règles de l’App Store. Les droits MintScan Pro sont validés avec RevenueCat et Apple StoreKit ; cette validation n’envoie pas les documents scannés.</li>
  </ul>
  <h2>4. Vos contenus</h2>
  <ul>
    <li>Les scans, le texte reconnu, les signatures et les annotations que vous créez vous appartiennent.</li>
    <li>Les données restent sur votre appareil par défaut. La synchronisation iCloud entre appareils n’est pas activée dans la version actuelle.</li>
    <li>La désinstallation ou la suppression de documents peut rendre le contenu irrécupérable. Exportez ou sauvegardez régulièrement.</li>
  </ul>
  <h2>5. Avertissement</h2>
  <ul>
    <li>L’App est fournie « en l’état ». Dans la mesure permise par la loi, nous ne sommes pas responsables d’une perte de données ou d’une interruption due à une panne, une mise à jour système, une mauvaise utilisation, une interruption tierce ou un cas de force majeure.</li>
    <li>Les résultats d’OCR, de photo d’identité et de conversion sont fournis à titre indicatif. Suivez les exigences officielles de votre usage.</li>
  </ul>
  <h2>6. Modifications et fin</h2>
  <ul>
    <li>Nous pouvons mettre à jour ces conditions et actualiser la date de cette page.</li>
    <li>Vous pouvez cesser d’utiliser l’App et la désinstaller à tout moment. Continuer à l’utiliser après une mise à jour vaut acceptation des conditions révisées.</li>
  </ul>
  <h2>7. Droit applicable</h2>
  <ul>
    <li>Ces conditions sont régies par le droit de la République populaire de Chine, hors règles de conflit de lois, sauf si les protections impératives des consommateurs de votre région en disposent autrement.</li>
    <li>Si une clause est jugée invalide, les autres restent en vigueur.</li>
    <li>Lors de la distribution sur l’App Store, les conditions d’Apple pour les applications sous licence s’appliquent aussi et ne réduisent pas les protections impératives fournies par Apple.</li>
  </ul>
  <h2>8. Contact</h2>
  <p>E-mail : <a href="mailto:inkreads@163.com">inkreads@163.com</a>. Confidentialité : <a href="privacy-policy-fr.html">Politique de confidentialité</a>. Licence standard d’Apple : <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard EULA</a>.</p>
"""

PRIVACY["es"] = """
  <p>Te damos la bienvenida a MintScan (la «App»). Esta política explica qué datos trata realmente la App, cómo los trata y qué control tienes. Cada punto coincide con el comportamiento de la versión actual.</p>
  <h2>1. Datos que trata la App</h2>
  <h3>1.1 Contenido que creas (guardado en el dispositivo de forma predeterminada)</h3>
  <ul>
    <li><strong>Documentos escaneados</strong>: imágenes de página de la cámara o de la fototeca, resultados de recorte y filtro, orden de páginas y títulos.</li>
    <li><strong>Carpetas y organización</strong>: carpetas que creas e información de título usada en la búsqueda.</li>
    <li><strong>Texto reconocido</strong>: resultados de OCR en el dispositivo para ver, copiar y crear PDF con búsqueda.</li>
    <li><strong>Firmas y anotaciones</strong>: firmas manuscritas, anotaciones y zonas de ocultación.</li>
    <li><strong>Fotos de carné</strong>: recorte y cambio de fondo hechos en el dispositivo para el tamaño elegido.</li>
    <li><strong>Preferencias</strong>: papel y calidad predeterminados, texto de la marca de agua, bloqueo de la app y frases de uso recientes.</li>
    <li><strong>Contraseñas de apertura del PDF y copias locales</strong>: si pones una contraseña de apertura en un PDF exportado, tú la guardas; las copias locales completas se exportan como ZIP sin cifrar y conviene guardarlas en un lugar protegido.</li>
  </ul>
  <p>Estos datos viven en el entorno aislado de la App y en Application Support. <strong>La App no los sube a servidores del desarrollador ni los usa para publicidad o marketing.</strong></p>
  <h3>1.2 Sincronización de iCloud y enlaces compartidos</h3>
  <ul>
    <li>La versión actual <strong>no activa</strong> la sincronización de iCloud entre dispositivos ni enlaces públicos. Los escaneos se quedan en el dispositivo de forma predeterminada.</li>
    <li>Si una versión posterior activa esas funciones, los datos se escribirán solo en el contenedor privado de iCloud de <strong>tu cuenta de Apple</strong> (por ejemplo <code>iCloud.com.shavekevin.mintscan</code>), que el desarrollador no puede leer. Esta política y el manifiesto de privacidad se actualizarán antes de activarlo.</li>
  </ul>
  <h3>1.3 Compras dentro de la app (Apple StoreKit y RevenueCat)</h3>
  <ul>
    <li>El pago y la facturación los gestiona <strong>Apple StoreKit / el App Store</strong>. La App <strong>nunca recibe</strong> los datos completos de tu medio de pago.</li>
    <li>Las compras, restauraciones y el estado de derechos de MintScan Pro (compra única / suscripción anual con prueba de 7 días) se validan y sincronizan con <strong>RevenueCat</strong>, incluidas las notificaciones del servidor del App Store. Esa validación cubre solo identificadores y estado de compra o suscripción. <strong>No sube</strong> tus imágenes de escaneo, el texto reconocido ni las firmas.</li>
    <li>La App no integra SDK de anuncios ni usa el contenido de los escaneos para análisis de marketing.</li>
  </ul>
  <h3>1.4 Información que la App no recoge</h3>
  <ul>
    <li>No hay SDK de anuncios de terceros, ni marcos de seguimiento entre apps, ni solicitud ATT.</li>
    <li>No se recoge ubicación, contactos ni datos de salud, y no se suben imágenes de escaneo ni texto OCR a plataformas de análisis.</li>
    <li>No hay un servidor propio del desarrollador.</li>
  </ul>
  <h3>1.5 Diagnósticos que recoge Apple</h3>
  <ul><li>Si permites compartir análisis con los desarrolladores en los ajustes del sistema, Apple puede facilitar datos agregados de fallos y rendimiento en App Store Connect. Esos datos no incluyen tus imágenes de escaneo ni el texto OCR.</li></ul>
  <h3>1.6 Permisos</h3>
  <p>La App pide permisos solo cuando usas la función correspondiente:</p>
  <ul>
    <li><strong>Cámara</strong>: fotografiar documentos, documentos de identidad y códigos; el procesamiento se queda en el dispositivo.</li>
    <li><strong>Fotos</strong>: importar con el selector del sistema; guardar escaneos o fotos de carné si lo eliges. La importación no da acceso a toda la fototeca.</li>
    <li><strong>Face ID / Touch ID</strong>: solo después de activar el bloqueo, para confirmar que eres tú quien consulta los documentos.</li>
  </ul>
  <p>La App no pide ubicación, micrófono, contactos ni salud.</p>
  <h2>2. Uso de los datos</h2>
  <p>Tus escaneos, el texto reconocido y los ajustes locales se usan solo para las funciones de la App: captura e importación, detección de bordes y corrección, filtros, gestión de páginas, OCR, exportación y uso compartido, firmas y anotaciones, fotos de carné, marcas de agua y contraseñas de apertura del PDF, copias locales completas y comprobación de derechos de MintScan Pro.</p>
  <h2>3. Almacenamiento y conservación</h2>
  <ul>
    <li><strong>Almacenamiento en el dispositivo</strong>: biblioteca, imágenes de página, firmas y preferencias en el entorno aislado de la App.</li>
    <li><strong>Exportación y copia</strong>: puedes exportar PDF o imágenes, o crear una copia local completa (ZIP sin cifrar con los originales y el texto reconocido) en cualquier momento. Guarda los archivos de copia en un lugar protegido.</li>
    <li><strong>Conservación</strong>: los datos locales permanecen hasta que borras documentos o desinstalas la App. Desinstalar elimina todos los datos de escaneo locales.</li>
  </ul>
  <h2>4. Uso compartido</h2>
  <p>La App no vende tus escaneos ni tu información personal. Salvo obligación legal, sus únicas conexiones de red para funciones del producto son la validación de compras y derechos con el App Store de Apple y RevenueCat. Cuando envías un archivo con la hoja de compartir, la app o el servicio de destino trata ese contenido según su propia política.</p>
  <h2>5. Tus derechos</h2>
  <ul>
    <li><strong>Ver y editar</strong>: cambiar el nombre, reordenar y borrar documentos y páginas en la App.</li>
    <li><strong>Exportar</strong>: exportar PDF o imágenes, o conservar tus propias copias locales.</li>
    <li><strong>Borrar</strong>: borrar documentos concretos o desinstalar la App para eliminar los datos locales.</li>
    <li><strong>No hay cuenta que cerrar</strong>: no existe un sistema de cuentas.</li>
    <li><strong>Gestión de la suscripción</strong>: gestiona o cancela la suscripción anual en Ajustes → Cuenta de Apple → Suscripciones.</li>
  </ul>
  <h2>6. Privacidad de menores</h2>
  <p>La App no está dirigida a menores de 13 años y no recoge a sabiendas su información personal. Los padres pueden borrar documentos o desinstalar la App.</p>
  <h2>7. Actualizaciones de esta política</h2>
  <p>Cuando cambie el comportamiento, en especial si hay nueva recogida, conexión de red o cesión a terceros, actualizaremos esta política y el manifiesto de privacidad (<code>PrivacyInfo.xcprivacy</code>) antes de publicar y renovaremos la fecha de arriba.</p>
  <h2>8. Contacto</h2>
  <p>Preguntas sobre esta política o el tratamiento de datos:</p>
  <ul><li>Correo: <a href="mailto:inkreads@163.com">inkreads@163.com</a></li><li>Condiciones: <a href="terms-of-use-es.html">Términos de uso</a></li></ul>
  <p>Procuramos responder en un plazo de 30 días.</p>
"""

TERMS["es"] = """
  <p>Te damos la bienvenida a MintScan. Estos términos son un acuerdo entre tú y el desarrollador. Al descargar, instalar o usar la App, aceptas estos términos. Si no estás de acuerdo, deja de usarla y desinstálala.</p>
  <h2>1. Sobre la App</h2>
  <ul>
    <li>La App es un escáner de documentos local y sin anuncios. Los escaneos, el texto reconocido y los ajustes se quedan en tu dispositivo de forma predeterminada.</li>
    <li>No hay sistema de cuentas ni servidor del desarrollador.</li>
    <li>La App se conecta cuando compras o restauras MintScan Pro, o cuando envías archivos con la hoja de compartir.</li>
  </ul>
  <h2>2. Licencia</h2>
  <ul>
    <li>Te concedemos una licencia personal, no exclusiva e intransferible para usar la App en dispositivos Apple que poseas o controles.</li>
    <li>No puedes hacer ingeniería inversa, vulnerar, modificar, redistribuir ni usar la App de forma ilícita.</li>
    <li>Eres responsable del contenido que capturas, importas, editas o exportas, y de tener los derechos necesarios sobre ese material.</li>
  </ul>
  <h2>3. MintScan Pro y compras dentro de la app</h2>
  <ul>
    <li><strong>Planes</strong>: MintScan Pro se vende en el App Store como compra única y como suscripción anual de renovación automática. Las cuentas elegibles pueden recibir una prueba de 7 días. Los precios y beneficios aparecen en la hoja de confirmación del App Store.</li>
    <li><strong>Cobro y renovación</strong>: el importe se carga a tu cuenta de Apple al confirmar, o al terminar la prueba si no cancelaste. La suscripción anual se renueva salvo que desactives la renovación automática al menos 24 horas antes del final del periodo.</li>
    <li><strong>Gestionar, cancelar, restaurar</strong>: gestiona o cancela en Ajustes → Cuenta de Apple → Suscripciones. Tras reinstalar o cambiar de dispositivo, restaura las compras en la App.</li>
    <li><strong>Funciones gratis</strong>: capturar, importar, organizar, firmar, anotar, ocultar datos y exportar PDF o imagen normales sigue siendo gratis. Los escaneos locales siguen disponibles cuando termina una suscripción.</li>
    <li><strong>Validación y reembolso</strong>: el pago, los impuestos y los reembolsos los gestiona Apple según las reglas del App Store. Los derechos de MintScan Pro se validan con RevenueCat y Apple StoreKit; esa validación no sube los documentos escaneados.</li>
  </ul>
  <h2>4. Tu contenido</h2>
  <ul>
    <li>Los escaneos, el texto reconocido, las firmas y las anotaciones que creas te pertenecen.</li>
    <li>Los datos se quedan en tu dispositivo de forma predeterminada. La sincronización de iCloud entre dispositivos no está activada en la versión actual.</li>
    <li>Desinstalar o borrar documentos puede hacer que el contenido no se pueda recuperar. Exporta o haz copias con regularidad.</li>
  </ul>
  <h2>5. Descargo</h2>
  <ul>
    <li>La App se ofrece «tal cual». En la medida permitida por la ley, no respondemos por pérdida de datos o interrupciones causadas por fallos del dispositivo, actualizaciones del sistema, mal uso, caídas de terceros o fuerza mayor.</li>
    <li>Los resultados de OCR, foto de carné y conversión son orientativos. Sigue los requisitos oficiales de tu uso.</li>
  </ul>
  <h2>6. Cambios y terminación</h2>
  <ul>
    <li>Podemos actualizar estos términos y renovar la fecha de esta página.</li>
    <li>Puedes dejar de usar la App y desinstalarla en cualquier momento. Seguir usándola después de una actualización implica aceptar los términos revisados.</li>
  </ul>
  <h2>7. Ley aplicable</h2>
  <ul>
    <li>Estos términos se rigen por las leyes de la República Popular China, sin normas de conflicto de leyes, salvo que las protecciones imperativas de consumo de tu región exijan otra cosa.</li>
    <li>Si una cláusula se declara inválida, el resto sigue vigente.</li>
    <li>Cuando se distribuye en el App Store, también se aplican las condiciones de Apple para aplicaciones con licencia, sin reducir las protecciones imperativas que Apple ofrece.</li>
  </ul>
  <h2>8. Contacto</h2>
  <p>Correo: <a href="mailto:inkreads@163.com">inkreads@163.com</a>. Privacidad: <a href="privacy-policy-es.html">Política de privacidad</a>. Licencia estándar de Apple: <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard EULA</a>.</p>
"""

PRIVACY["pt-BR"] = """
  <p>Boas-vindas ao MintScan (o “App”). Esta política explica quais dados o App realmente trata, como isso acontece e quais controles você tem. Cada item corresponde ao comportamento da versão atual.</p>
  <h2>1. Dados que o App trata</h2>
  <h3>1.1 Conteúdo que você cria (guardado no aparelho por padrão)</h3>
  <ul>
    <li><strong>Documentos digitalizados</strong>: imagens de página da câmera ou da fototeca, resultados de recorte e filtro, ordem das páginas e títulos.</li>
    <li><strong>Pastas e organização</strong>: pastas que você cria e títulos usados na busca.</li>
    <li><strong>Texto reconhecido</strong>: resultados de OCR no aparelho para ver, copiar e gerar PDF pesquisável.</li>
    <li><strong>Assinaturas e anotações</strong>: assinaturas manuscritas, anotações e áreas de ocultação.</li>
    <li><strong>Fotos 3x4</strong>: recorte e troca de fundo feitos no aparelho para o tamanho escolhido.</li>
    <li><strong>Preferências</strong>: papel e qualidade padrão, texto da marca d’água, bloqueio do app e frases de uso recentes.</li>
    <li><strong>Senhas de abertura do PDF e backups locais</strong>: se você definir uma senha de abertura em um PDF exportado, a senha fica com você; os backups locais completos são exportados como ZIP sem criptografia e devem ficar em um local protegido.</li>
  </ul>
  <p>Esses dados ficam no sandbox do App e em Application Support. <strong>O App não os envia a servidores do desenvolvedor e não os usa para anúncios ou marketing.</strong></p>
  <h3>1.2 Sincronização do iCloud e links compartilhados</h3>
  <ul>
    <li>A versão atual <strong>não ativa</strong> a sincronização do iCloud entre aparelhos nem links públicos. As digitalizações ficam no aparelho por padrão.</li>
    <li>Se uma versão futura ativar esses recursos, os dados serão gravados só no contêiner privado do iCloud da <strong>sua Conta Apple</strong> (por exemplo <code>iCloud.com.shavekevin.mintscan</code>), que o desenvolvedor não consegue ler. Esta política e o manifesto de privacidade serão atualizados antes dessa ativação.</li>
  </ul>
  <h3>1.3 Compras no app (Apple StoreKit e RevenueCat)</h3>
  <ul>
    <li>Pagamento e cobrança são feitos pelo <strong>Apple StoreKit / App Store</strong>. O App <strong>nunca recebe</strong> os dados completos do seu meio de pagamento.</li>
    <li>Compras, restaurações e o estado dos direitos do MintScan Pro (compra única / assinatura anual com teste de 7 dias) são validados e sincronizados com a <strong>RevenueCat</strong>, inclusive notificações do servidor da App Store. Essa validação cobre só identificadores e estado de compra ou assinatura. Ela <strong>não envia</strong> suas imagens de digitalização, o texto reconhecido nem as assinaturas.</li>
    <li>O App não integra SDK de anúncios e não usa o conteúdo das digitalizações para análise de marketing.</li>
  </ul>
  <h3>1.4 Informações que o App não coleta</h3>
  <ul>
    <li>Não há SDK de anúncios de terceiros, nem estrutura de rastreamento entre apps, nem pedido de ATT.</li>
    <li>Não há coleta de localização, contatos ou dados de saúde, nem envio de imagens de digitalização ou texto de OCR a plataformas de análise.</li>
    <li>Não há servidor próprio do desenvolvedor.</li>
  </ul>
  <h3>1.5 Diagnósticos coletados pela Apple</h3>
  <ul><li>Se você permitir o compartilhamento de análises com desenvolvedores nos ajustes do sistema, a Apple pode fornecer dados agregados de falhas e desempenho no App Store Connect. Esses dados não incluem suas imagens de digitalização nem o texto de OCR.</li></ul>
  <h3>1.6 Permissões</h3>
  <p>O App pede permissões só quando você usa o recurso correspondente:</p>
  <ul>
    <li><strong>Câmera</strong>: fotografar documentos, documentos de identidade e códigos; o processamento fica no aparelho.</li>
    <li><strong>Fotos</strong>: importar pelo seletor do sistema; salvar digitalizações ou fotos 3x4 se você escolher. A importação não dá acesso à fototeca inteira.</li>
    <li><strong>Face ID / Touch ID</strong>: só depois de ativar o bloqueio, para confirmar que é você quem consulta os documentos.</li>
  </ul>
  <p>O App não pede localização, microfone, contatos nem saúde.</p>
  <h2>2. Uso dos dados</h2>
  <p>Suas digitalizações, o texto reconhecido e os ajustes locais são usados só para os recursos do App: captura e importação, detecção de bordas e correção, filtros, gestão de páginas, OCR, exportação e compartilhamento, assinaturas e anotações, fotos 3x4, marcas d’água e senhas de abertura do PDF, backups locais completos e verificação dos direitos do MintScan Pro.</p>
  <h2>3. Armazenamento e retenção</h2>
  <ul>
    <li><strong>Armazenamento no aparelho</strong>: biblioteca, imagens de página, assinaturas e preferências no sandbox do App.</li>
    <li><strong>Exportação e backup</strong>: você pode exportar PDF ou imagens, ou criar um backup local completo (ZIP sem criptografia, com os originais e o texto reconhecido) a qualquer momento. Guarde os arquivos de backup em um local protegido.</li>
    <li><strong>Retenção</strong>: os dados locais permanecem até você apagar documentos ou desinstalar o App. Desinstalar remove todos os dados locais de digitalização.</li>
  </ul>
  <h2>4. Compartilhamento</h2>
  <p>O App não vende suas digitalizações nem suas informações pessoais. Salvo obrigação legal, as únicas conexões de rede para recursos do produto são a validação de compras e direitos com a App Store da Apple e a RevenueCat. Quando você envia um arquivo pela folha de compartilhamento, o app ou serviço de destino trata esse conteúdo segundo a própria política.</p>
  <h2>5. Seus direitos</h2>
  <ul>
    <li><strong>Ver e editar</strong>: renomear, reordenar e apagar documentos e páginas no App.</li>
    <li><strong>Exportar</strong>: exportar PDF ou imagens, ou guardar seus próprios backups locais.</li>
    <li><strong>Apagar</strong>: apagar documentos específicos ou desinstalar o App para remover os dados locais.</li>
    <li><strong>Não há conta para encerrar</strong>: não existe sistema de contas.</li>
    <li><strong>Gestão da assinatura</strong>: gerencie ou cancele a assinatura anual em Ajustes → Conta Apple → Assinaturas.</li>
  </ul>
  <h2>6. Privacidade de crianças</h2>
  <p>O App não é dirigido a crianças menores de 13 anos e não coleta de propósito as informações pessoais delas. Os responsáveis podem apagar documentos ou desinstalar o App.</p>
  <h2>7. Atualizações desta política</h2>
  <p>Quando o comportamento mudar, especialmente se houver nova coleta, conexão de rede ou compartilhamento com terceiros, atualizaremos esta política e o manifesto de privacidade (<code>PrivacyInfo.xcprivacy</code>) antes da publicação e renovaremos a data acima.</p>
  <h2>8. Contato</h2>
  <p>Dúvidas sobre esta política ou o tratamento de dados:</p>
  <ul><li>E-mail: <a href="mailto:inkreads@163.com">inkreads@163.com</a></li><li>Termos: <a href="terms-of-use-pt-BR.html">Termos de Uso</a></li></ul>
  <p>Procuramos responder em até 30 dias.</p>
"""

TERMS["pt-BR"] = """
  <p>Boas-vindas ao MintScan. Estes termos são um acordo entre você e o desenvolvedor. Ao baixar, instalar ou usar o App, você aceita estes termos. Se não concordar, pare de usar e desinstale o App.</p>
  <h2>1. Sobre o App</h2>
  <ul>
    <li>O App é um scanner de documentos local e sem anúncios. Digitalizações, texto reconhecido e ajustes ficam no seu aparelho por padrão.</li>
    <li>Não há sistema de contas nem servidor do desenvolvedor.</li>
    <li>O App se conecta quando você compra ou restaura o MintScan Pro, ou quando envia arquivos pela folha de compartilhamento.</li>
  </ul>
  <h2>2. Licença</h2>
  <ul>
    <li>Concedemos a você uma licença pessoal, não exclusiva e intransferível para usar o App em aparelhos Apple que você possua ou controle.</li>
    <li>Você não pode fazer engenharia reversa, burlar, modificar, redistribuir nem usar o App de forma ilícita.</li>
    <li>Você é responsável pelo conteúdo que captura, importa, edita ou exporta, e por ter os direitos necessários sobre esse material.</li>
  </ul>
  <h2>3. MintScan Pro e compras no app</h2>
  <ul>
    <li><strong>Planos</strong>: o MintScan Pro é vendido na App Store como compra única e como assinatura anual com renovação automática. Contas elegíveis podem receber um teste de 7 dias. Preços e benefícios aparecem na folha de confirmação da App Store.</li>
    <li><strong>Cobrança e renovação</strong>: o valor é cobrado da sua Conta Apple na confirmação, ou no fim do teste se você não cancelou. A assinatura anual se renova, a menos que a renovação automática seja desligada pelo menos 24 horas antes do fim do período.</li>
    <li><strong>Gerenciar, cancelar, restaurar</strong>: gerencie ou cancele em Ajustes → Conta Apple → Assinaturas. Depois de reinstalar ou trocar de aparelho, restaure as compras no App.</li>
    <li><strong>Recursos grátis</strong>: capturar, importar, organizar, assinar, anotar, ocultar dados e exportar PDF ou imagem comuns continua grátis. As digitalizações locais continuam disponíveis depois que uma assinatura termina.</li>
    <li><strong>Validação e reembolso</strong>: pagamento, impostos e reembolsos são tratados pela Apple segundo as regras da App Store. Os direitos do MintScan Pro são validados com a RevenueCat e o Apple StoreKit; essa validação não envia os documentos digitalizados.</li>
  </ul>
  <h2>4. Seu conteúdo</h2>
  <ul>
    <li>As digitalizações, o texto reconhecido, as assinaturas e as anotações que você cria pertencem a você.</li>
    <li>Os dados ficam no seu aparelho por padrão. A sincronização do iCloud entre aparelhos não está ativa na versão atual.</li>
    <li>Desinstalar ou apagar documentos pode tornar o conteúdo irrecuperável. Exporte ou faça backup com regularidade.</li>
  </ul>
  <h2>5. Isenção</h2>
  <ul>
    <li>O App é fornecido “no estado em que se encontra”. Na medida permitida por lei, não nos responsabilizamos por perda de dados ou interrupção causada por falha do aparelho, atualização do sistema, uso indevido, queda de terceiros ou força maior.</li>
    <li>Resultados de OCR, foto 3x4 e conversão são apenas uma referência. Siga os requisitos oficiais do seu uso.</li>
  </ul>
  <h2>6. Alterações e encerramento</h2>
  <ul>
    <li>Podemos atualizar estes termos e renovar a data desta página.</li>
    <li>Você pode parar de usar o App e desinstalá-lo a qualquer momento. Continuar usando depois de uma atualização significa aceitar os termos revisados.</li>
  </ul>
  <h2>7. Lei aplicável</h2>
  <ul>
    <li>Estes termos são regidos pelas leis da República Popular da China, sem regras de conflito de leis, salvo se as proteções obrigatórias ao consumidor da sua região exigirem o contrário.</li>
    <li>Se uma cláusula for considerada inválida, as demais continuam valendo.</li>
    <li>Quando distribuído na App Store, também valem os termos da Apple para aplicativos licenciados, sem reduzir as proteções obrigatórias que a Apple oferece.</li>
  </ul>
  <h2>8. Contato</h2>
  <p>E-mail: <a href="mailto:inkreads@163.com">inkreads@163.com</a>. Privacidade: <a href="privacy-policy-pt-BR.html">Política de Privacidade</a>. Licença padrão da Apple: <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard EULA</a>.</p>
"""
