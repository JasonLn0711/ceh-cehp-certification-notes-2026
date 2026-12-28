# CEH v13｜原題導向六週 30 堂教學計畫

> **2026/12/28 筆試安排**　[查各堂首讀及三次複習日期](../studytracker-anki-2026-12-28.md#by-lesson)。本輪由 L16 起讀，考前週上限暫調為 390 分鐘。下方六週日期和 240 分鐘屬原教學安排。

**2026-12-09 採用。** 這是 CEH 知識考試的現行上課順序。依 L01 → L30，每週五天、每天一堂。每堂以一題來源原題決定要教的概念和先備。從授權、公開資訊和單一證據等先備少的題目開始，逐步進到端點、網路、多層控制的比較，再整合 Web、裝置、雲端與 PKI。

<a id="daily-media"></a>
## 每日教材（2026-12-17）

每堂保留簡報，另製作同課的[教學影片](../../docs/video-production/README.md#daily-ceh-video)。兩種教材共用課次與題序，方便從上次停留的題目續讀。[12/26 英文影片與教材對照](../../docs/video-production/README.md#ceh-video-1226)依當次提供的 ZIP 收錄題目與練習，續讀時請核對題號。觀看時間計入原有自學時數。

## 如何上課

1. 依課次打開本機的「每日主軸原題」，先閉卷寫下選項、信心和一條題幹線索。
2. 若某個先備卡住理解，先回看本堂所列的前置課次。教學集中在這題需要的 1–3 個微單元，延伸單元按誤解或考綱缺口續讀。
3. 回到同一題重答，說明決定線索與排除理由，然後查閱獨立的「主軸原題答案與判準」。
4. 做一題換情境檢核。本人能用題幹線索說清楚判準後，記下實際作答和下一個位置。若時間到，保留待訂正處，下次從該處續讀。每週第五堂的跨章回顧在本堂內完成。

一般自學每堂可用 **30 分鐘**，依序分配首答 4 分、講解 12 分、回原題訂正 8 分、換情境及記錄 6 分。正式課程當日自學以 **25 分鐘**為上限，可依序用 3、10、7、5 分。**CEH＋CEHP 每週共用 240 分鐘上限**，以本人實際用時累計。

這份計畫決定教學課序。[Block 診斷、補強與間隔複習](../block-learning-2026-12-08.md)支持個人回訪及作答紀錄。每堂的閱讀檢核按實際理解記錄。[正式自編題庫與 Mock A／B](../../assessments/practice-bank/README.md)另行施測，使用前核對原題曝光與近似題。CEHP 實作、正式應考驗收和教學完成各依原有證據。

## 先備如何累積

| 週次 | 本週由哪些基礎往前推進 |
|---|---|
| 第 1 週 | 從授權和公開資訊的查證起步，練習辨別連接埠、協定和服務橫幅能支持哪種結論。 |
| 第 2 週 | 用前週的網路與來源證據理解 DNS 資料完整性、目錄權限，再區分設計缺陷、修補結果和密碼儲存。 |
| 第 3 週 | 運用弱點、權限與驗證先備，從個別主機和惡意程式線索進到端點與網路紀錄的交叉判讀。 |
| 第 4 週 | 把來源查證用於社交工程，沿用流量觀測區分可用性異常和緩解，再結合身分概念學習工作階段與邊界控制。 |
| 第 5 週 | 從 IDS／IPS 的觀測差異進到 Web 伺服器、瀏覽器和資料庫，判斷信任與修正落在哪一層。 |
| 第 6 週 | 將認證、權限、網路分段和查核證據應用到無線、行動、IoT／OT、雲端，再用 PKI 串回工作階段、Wi-Fi 與行動應用。 |

## 課程與 Planning 的分工

學習容量和可追溯的作答證據由課程使用。CEH repo 保存課序、題位和本機來源。Kairos 提供公開概念教材，可從各微單元連入。Planning 保存日週容量、課程狀態及下一關。 [Planning 認證專案](../../../planning-everything-track/data/projects/2026-07-ceh-cehp-certification-training.md#ceh-original-question-course-2026-12-09) · [12/09 接續紀錄](../../../planning-everything-track/weeks/2026-W50/days/2026-12-09.md#ceh-original-question-course-2026-12-09)

## 題源、全文與對照

- [916 題完整對照 CSV](question-crosswalk.csv)逐筆保存來源 ID、主模組、主微單元、主讀課次、原題號與頁碼、題幹群代表及跨章對照。共有 **803 個題幹群、149 個微單元、1,294 條單元分配**。多重分配是概念關聯，來源分布只代表這四份第三方資料。 [原始來源登錄](../../notes/2026-11-09-ceh-v13-mock-exams/README.md) · [EC-Council 官方考綱](https://cert.eccouncil.org/wp-content/uploads/2024/04/CEH-Exam-Blueprint-v5.pdf)
- 每堂選一個可直接作答的來源原題，共 **30 道、30 個不同題幹群**。課表與 CSV 以同一來源 ID 查找。CSV 的「全文狀態」沿用前版分章選編，其中 7 道本輪主軸題原先僅有索引，現可在本機的每日主軸原題中作答。
- 主題庫 EC-Q517 內文還有一筆 BYOD 片段，沿用 EC-Q040 題幹群，對照 M17-R01／R02、[L27](#l27)。EC-Q517 主題位維持 M12／[L20](#l20)。P2 來源從 Q109 跳至 Q111，沿用來源原有題號。 [來源保管紀錄](../../source/2026-11-09-ceh-v13-mock-exams/README.md)
- 工作區的 `.local/source/2026-12-09-original-question-course/` 保存定稿 ZIP 位元組、`08-每日主軸原題.md` 和 `09-主軸原題答案與判準.md`。在兩份 Markdown 都可按 L01–L30 查找，首答後再開答案頁。Downloads 原檔為 `CEH-v13-六週30堂原題導向課程.zip`。第三方題幹、選項與來源標答由這份本機副本保管，Git 版保存完整課序和可追溯對照。
- 本機定稿 ZIP 的 SHA-256 為 `f9e296a742bdad0a7c14f5f1520b0e6e3920411089022f61853d89e271169218`。保管、課序與逐筆對照已核對。個人作答、題源官方身分與正式應考結果各依實際證據記錄。

## 六週課表

| 週次／課次 | CEH | 本堂判斷主題 | 先讀來源原題 |
|---|---|---|---|
| 第 1 組／[L01](#l01) | [M01](https://learn.cs-kairos.com/courses/ceh/v13/m01/) | 授權、範圍與責任 | `EC-Q225` |
| 第 1 組／[L02](#l02) | [M02](https://learn.cs-kairos.com/courses/ceh/v13/m02/) | 公開資料的變動監看 | `EC-Q285` |
| 第 1 組／[L03](#l03) | [M02](https://learn.cs-kairos.com/courses/ceh/v13/m02/) | 從公開暴露辨認足跡 | `EC-Q541` |
| 第 1 組／[L04](#l04) | [M03](https://learn.cs-kairos.com/courses/ceh/v13/m03/) | 服務與連接埠 | `P3-Q054` |
| 第 1 組／[L05](#l05) | [M03](https://learn.cs-kairos.com/courses/ceh/v13/m03/) | 服務橫幅與版本線索 | `P3-Q027` |
| 第 2 組／[L06](#l06) | [M04](https://learn.cs-kairos.com/courses/ceh/v13/m04/) | DNS 資料來源與完整性 | `P3-Q079` |
| 第 2 組／[L07](#l07) | [M04](https://learn.cs-kairos.com/courses/ceh/v13/m04/) | 目錄查詢的權限邊界 | `EC-Q148` |
| 第 2 組／[L08](#l08) | [M05](https://learn.cs-kairos.com/courses/ceh/v13/m05/) | 弱點分類與設計決策 | `EC-Q118` |
| 第 2 組／[L09](#l09) | [M05](https://learn.cs-kairos.com/courses/ceh/v13/m05/) | 修補後的結果驗證 | `EC-Q296` |
| 第 2 組／[L10](#l10) | [M06](https://learn.cs-kairos.com/courses/ceh/v13/m06/) | 密碼雜湊與鹽值 | `P3-Q049` |
| 第 3 組／[L11](#l11) | [M06](https://learn.cs-kairos.com/courses/ceh/v13/m06/) | 主機與外傳跡證 | `EC-Q068` |
| 第 3 組／[L12](#l12) | [M07](https://learn.cs-kairos.com/courses/ceh/v13/m07/) | 依觀測行為辨認惡意程式 | `EC-Q064` |
| 第 3 組／[L13](#l13) | [M07](https://learn.cs-kairos.com/courses/ceh/v13/m07/) | 用多項跡證評估端點事件 | `EC-Q410` |
| 第 3 組／[L14](#l14) | [M08](https://learn.cs-kairos.com/courses/ceh/v13/m08/) | 封包觀測與被動行為 | `EC-Q368` |
| 第 3 組／[L15](#l15) | [M08](https://learn.cs-kairos.com/courses/ceh/v13/m08/) | 區分全域、網段與埠防護 | `EC-Q422` |
| 第 4 組／[L16](#l16) | [M09](https://learn.cs-kairos.com/courses/ceh/v13/m09/) | 降低社交工程風險 | `EC-Q315` |
| 第 4 組／[L17](#l17) | [M10](https://learn.cs-kairos.com/courses/ceh/v13/m10/) | 用變化點辨認可用性異常 | `P2-Q009` |
| 第 4 組／[L18](#l18) | [M10](https://learn.cs-kairos.com/courses/ceh/v13/m10/) | 按瓶頸選擇緩解措施 | `EC-Q238` |
| 第 4 組／[L19](#l19) | [M11](https://learn.cs-kairos.com/courses/ceh/v13/m11/) | 工作階段識別值的生命週期 | `EC-Q085` |
| 第 4 組／[L20](#l20) | [M12](https://learn.cs-kairos.com/courses/ceh/v13/m12/) | IDS 與 IPS 的處置差異 | `P3-Q072` |
| 第 5 組／[L21](#l21) | [M12](https://learn.cs-kairos.com/courses/ceh/v13/m12/) | 從偵測落差回到邊界證據 | `EC-Q217` |
| 第 5 組／[L22](#l22) | [M13](https://learn.cs-kairos.com/courses/ceh/v13/m13/) | Web 伺服器加固與驗證 | `EC-Q141` |
| 第 5 組／[L23](#l23) | [M14](https://learn.cs-kairos.com/courses/ceh/v13/m14/) | 從信任邊界辨認 XSS | `P3-Q059` |
| 第 5 組／[L24](#l24) | [M14](https://learn.cs-kairos.com/courses/ceh/v13/m14/) | 錯誤回應揭露與安全設計 | `EC-Q165` |
| 第 5 組／[L25](#l25) | [M15](https://learn.cs-kairos.com/courses/ceh/v13/m15/) | 讓查詢結構和使用者資料分離 | `P3-Q097` |
| 第 6 組／[L26](#l26) | [M16](https://learn.cs-kairos.com/courses/ceh/v13/m16/) | 無線接入的集中式認證 | `EC-Q497` |
| 第 6 組／[L27](#l27) | [M17](https://learn.cs-kairos.com/courses/ceh/v13/m17/) | 區分裝置管理與 App 控制 | `P3-Q082` |
| 第 6 組／[L28](#l28) | [M18](https://learn.cs-kairos.com/courses/ceh/v13/m18/) | 驗證開機信任與現場影響 | `EC-Q402` |
| 第 6 組／[L29](#l29) | [M19](https://learn.cs-kairos.com/courses/ceh/v13/m19/) | 雲端身分撤權與查核 | `EC-Q452` |
| 第 6 組／[L30](#l30) | [M20](https://learn.cs-kairos.com/courses/ceh/v13/m20/) | 把 PKI 連回端點驗證 | `P3-Q121` |

## 每堂上課順序與題目對照

<a id="l01"></a>
### L01｜授權、範圍與責任

- **先看來源原題**　`EC-Q225`。閉卷先選答案，標出一條題幹線索。
- **先備**　從 CIA 與授權範圍開始。
- **為了這題先學**　[M01-03](../block-learning/01-Blocks/M01.md#m01-03) 倫理駭客、授權與交戰規則、[M01-01](../block-learning/01-Blocks/M01.md#m01-01) CIA 三要素
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　若廠商只同意檢查測試站，你能把共享的付款系統也納入嗎？寫出需要先確認的授權。

- **延伸微單元**　[M01-02](../block-learning/01-Blocks/M01.md#m01-02)、[M01-04](../block-learning/01-Blocks/M01.md#m01-04)、[M01-05](../block-learning/01-Blocks/M01.md#m01-05)、[M01-06](../block-learning/01-Blocks/M01.md#m01-06)、[M01-07](../block-learning/01-Blocks/M01.md#m01-07)、[M01-R01](../block-learning/01-Blocks/M01.md#m01-r01)、[M01-R02](../block-learning/01-Blocks/M01.md#m01-r02)
- **主讀題位（51）**　EC-Q001、EC-Q054、EC-Q114、EC-Q157、EC-Q166、EC-Q182、EC-Q186、EC-Q189、EC-Q207、EC-Q225、EC-Q312、EC-Q331、EC-Q355、EC-Q359、EC-Q418、EC-Q426、EC-Q442、EC-Q447、EC-Q476、EC-Q478、EC-Q505、EC-Q516、EC-Q518、EC-Q535、P1-Q003、P1-Q033、P1-Q052、P1-Q058、P1-Q063、P2-Q007、P2-Q032、P2-Q036、P2-Q052、P2-Q093、P2-Q097、P2-Q114、P3-Q051、P3-Q068、P3-Q086、P3-Q087、P3-Q088、P3-Q101、P3-Q102、P3-Q105、P3-Q106、P3-Q107、P3-Q110、P3-Q112、P3-Q113、P3-Q114、P3-Q124。

<a id="l02"></a>
### L02｜公開資料的變動監看

- **先看來源原題**　`EC-Q285`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L01](#l01)
- **為了這題先學**　[M02-03](../block-learning/01-Blocks/M02.md#m02-03) 搜尋引擎與網站足跡蒐集、[M02-01](../block-learning/01-Blocks/M02.md#m02-01) 被動與主動偵察、[M02-02](../block-learning/01-Blocks/M02.md#m02-02) 公開來源情報與來源查證
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　收到一則新公告提醒時，說出如何查證，以及單靠提醒仍無法判定的事。

- **延伸微單元**　[M02-04](../block-learning/01-Blocks/M02.md#m02-04)
- **主讀題位（34）**　EC-Q002、EC-Q059、EC-Q098、EC-Q112、EC-Q140、EC-Q198、EC-Q215、EC-Q248、EC-Q278、EC-Q285、EC-Q332、EC-Q374、EC-Q381、EC-Q434、EC-Q486、EC-Q499、EC-Q513、EC-Q514、EC-Q519、EC-Q536、P1-Q010、P1-Q050、P1-Q109、P2-Q006、P2-Q040、P2-Q083、P3-Q001、P3-Q005、P3-Q016、P3-Q036、P3-Q042、P3-Q055、P3-Q111、P3-Q123。

<a id="l03"></a>
### L03｜從公開暴露辨認足跡

- **先看來源原題**　`EC-Q541`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L02](#l02)
- **為了這題先學**　[M02-08](../block-learning/01-Blocks/M02.md#m02-08) 足跡蒐集防護與證據紀錄、[M02-05](../block-learning/01-Blocks/M02.md#m02-05) 電子郵件足跡蒐集、[M02-06](../block-learning/01-Blocks/M02.md#m02-06) IP、ASN、路由追蹤與網路足跡
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　舊徵才頁揭露系統名稱時，如何確認資訊是否仍準確，並決定要不要下架？

- **延伸微單元**　[M02-07](../block-learning/01-Blocks/M02.md#m02-07)
- **主讀題位（19）**　EC-Q029、EC-Q090、EC-Q109、EC-Q135、EC-Q177、EC-Q214、EC-Q365、EC-Q399、EC-Q405、EC-Q541、P1-Q057、P1-Q062、P1-Q071、P2-Q039、P2-Q069、P2-Q123、P2-Q124、P3-Q052、P3-Q118。

<a id="l04"></a>
### L04｜服務與連接埠

- **先看來源原題**　`P3-Q054`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L02](#l02)
- **為了這題先學**　[M03-01](../block-learning/01-Blocks/M03.md#m03-01) IP、TCP、UDP、連接埠與服務、[M03-04](../block-learning/01-Blocks/M03.md#m03-04) Open、Closed、Filtered 狀態
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　資產表把某服務列在 TCP 22。說出可能的協定，再說還需核對什麼。

- **延伸微單元**　[M03-02](../block-learning/01-Blocks/M03.md#m03-02)、[M03-03](../block-learning/01-Blocks/M03.md#m03-03)
- **主讀題位（20）**　EC-Q038、EC-Q047、EC-Q149、EC-Q255、EC-Q317、EC-Q388、EC-Q415、EC-Q446、EC-Q522、EC-Q540、P1-Q079、P2-Q107、P3-Q015、P3-Q021、P3-Q023、P3-Q028、P3-Q031、P3-Q035、P3-Q054、P3-Q117。

<a id="l05"></a>
### L05｜服務橫幅與版本線索

- **先看來源原題**　`P3-Q027`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L04](#l04)
- **為了這題先學**　[M03-05](../block-learning/01-Blocks/M03.md#m03-05) 服務版本與橫幅蒐集、[M03-06](../block-learning/01-Blocks/M03.md#m03-06) 作業系統指紋辨識
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　標頭與套件清冊版本不一致。分別說明兩份證據能回答的問題。
- **本週回顧**　回想 L01 的授權界線與 L02 的證據查證，再解釋 L04、L05 的觀測限制。

- **延伸微單元**　[M03-07](../block-learning/01-Blocks/M03.md#m03-07)、[M03-08](../block-learning/01-Blocks/M03.md#m03-08)、[M03-R01](../block-learning/01-Blocks/M03.md#m03-r01)
- **主讀題位（38）**　EC-Q007、EC-Q008、EC-Q021、EC-Q023、EC-Q076、EC-Q080、EC-Q091、EC-Q128、EC-Q133、EC-Q174、EC-Q187、EC-Q232、EC-Q244、EC-Q250、EC-Q251、EC-Q302、EC-Q439、EC-Q440、EC-Q504、EC-Q534、P1-Q041、P1-Q093、P1-Q099、P1-Q123、P1-Q125、P2-Q013、P2-Q042、P2-Q086、P2-Q100、P2-Q118、P3-Q017、P3-Q022、P3-Q027、P3-Q030、P3-Q032、P3-Q048、P3-Q108、P3-Q109。

<a id="l06"></a>
### L06｜DNS 資料來源與完整性

- **先看來源原題**　`P3-Q079`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L04](#l04)、[L05](#l05)
- **為了這題先學**　[M04-02](../block-learning/01-Blocks/M04.md#m04-02) DNS 列舉：查到名稱與位址，不等於服務可用、[M04-01](../block-learning/01-Blocks/M04.md#m04-01) 掃描找到入口，列舉問出資訊、[M04-04](../block-learning/01-Blocks/M04.md#m04-04) SMB 列舉：白話文完整教學
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　若企業目標是防止他人旁聽查詢內容，請說明 DNSSEC 能提供什麼，以及還需要哪一類保障。

- **延伸微單元**　[M04-03](../block-learning/01-Blocks/M04.md#m04-03)、[M04-05](../block-learning/01-Blocks/M04.md#m04-05)
- **主讀題位（20）**　EC-Q036、EC-Q081、EC-Q169、EC-Q233、EC-Q266、EC-Q310、EC-Q330、EC-Q413、EC-Q432、EC-Q453、EC-Q461、EC-Q471、EC-Q523、EC-Q527、P1-Q081、P1-Q087、P1-Q100、P2-Q072、P3-Q033、P3-Q079。

<a id="l07"></a>
### L07｜目錄查詢的權限邊界

- **先看來源原題**　`EC-Q148`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L06](#l06)
- **為了這題先學**　[M04-08](../block-learning/01-Blocks/M04.md#m04-08) LDAP／Active Directory 列舉：查到帳號，代表查完整了嗎？、[M04-07](../block-learning/01-Blocks/M04.md#m04-07) SNMP 列舉：為什麼查得到設備資料，卻不代表看得到全部？、[M04-06](../block-learning/01-Blocks/M04.md#m04-06) Unix/Linux 使用者與 NFS：為什麼名字一樣，卻讀不到檔案？
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　同一目錄由兩個角色查得不同結果。提出兩項可以核對的原因。

- **延伸微單元**　[M04-09](../block-learning/01-Blocks/M04.md#m04-09)、[M04-10](../block-learning/01-Blocks/M04.md#m04-10)
- **主讀題位（28）**　EC-Q078、EC-Q122、EC-Q148、EC-Q161、EC-Q193、EC-Q206、EC-Q210、EC-Q236、EC-Q270、EC-Q334、EC-Q441、EC-Q456、EC-Q468、EC-Q507、EC-Q528、P1-Q082、P1-Q088、P1-Q091、P1-Q121、P2-Q016、P2-Q056、P2-Q058、P2-Q059、P2-Q067、P2-Q099、P3-Q009、P3-Q034、P3-Q089。

<a id="l08"></a>
### L08｜弱點分類與設計決策

- **先看來源原題**　`EC-Q118`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L05](#l05)、[L06](#l06)
- **為了這題先學**　[M05-03](../block-learning/01-Blocks/M05.md#m05-03) 弱點分類與評估類型：白話文完整教學、[M05-04](../block-learning/01-Blocks/M05.md#m05-04) CVE、CWE、CPE 與弱點資料庫、[M05-06](../block-learning/01-Blocks/M05.md#m05-06) 驗證式與非驗證式掃描：掃描完成，真的代表安全嗎？
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　從另一組假想缺口中，區分設計邏輯、部署設定和修補缺漏，指出各自的判斷線索。

- **延伸微單元**　[M05-01](../block-learning/01-Blocks/M05.md#m05-01)、[M05-02](../block-learning/01-Blocks/M05.md#m05-02)、[M05-05](../block-learning/01-Blocks/M05.md#m05-05)、[M05-08](../block-learning/01-Blocks/M05.md#m05-08)、[M05-09](../block-learning/01-Blocks/M05.md#m05-09)
- **主讀題位（25）**　EC-Q026、EC-Q044、EC-Q055、EC-Q106、EC-Q118、EC-Q216、EC-Q246、EC-Q275、EC-Q438、EC-Q451、EC-Q539、P1-Q019、P1-Q021、P1-Q029、P1-Q039、P1-Q069、P1-Q103、P2-Q004、P2-Q015、P2-Q115、P3-Q018、P3-Q029、P3-Q041、P3-Q100、P3-Q122。

<a id="l09"></a>
### L09｜修補後的結果驗證

- **先看來源原題**　`EC-Q296`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L08](#l08)
- **為了這題先學**　[M05-13](../block-learning/01-Blocks/M05.md#m05-13) Vulnerability Management Life Cycle 弱點管理生命週期、[M05-11](../block-learning/01-Blocks/M05.md#m05-11) Finding Validation 弱點結果驗證、[M05-12](../block-learning/01-Blocks/M05.md#m05-12) Risk-based Prioritization 風險導向優先排序
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　某台主機顯示套件已更新。再提出一項能確認風險已降低的證據。

- **延伸微單元**　[M05-14](../block-learning/01-Blocks/M05.md#m05-14)
- **主讀題位（17）**　EC-Q034、EC-Q075、EC-Q108、EC-Q136、EC-Q150、EC-Q221、EC-Q231、EC-Q258、EC-Q296、EC-Q353、EC-Q427、EC-Q431、P1-Q022、P1-Q064、P2-Q095、P3-Q025、P3-Q125。

<a id="l10"></a>
### L10｜密碼雜湊與鹽值

- **先看來源原題**　`P3-Q049`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L01](#l01)、[L07](#l07)
- **為了這題先學**　[M06-04](../block-learning/01-Blocks/M06.md#m06-04) Password Hashing & Offline Cracking 密碼儲存與離線破解、[M06-02](../block-learning/01-Blocks/M06.md#m06-02) Authentication, Authorization & Privileges 身分驗證與權限模型
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　兩個帳號採同一密碼，儲存的驗證值不同。解釋鹽值和成本參數各解決什麼問題。
- **本週回顧**　從 L06、L07 的資料可見性接回權限，再複述 L08、L09 如何確認與排序弱點。

- **延伸微單元**　[M06-01](../block-learning/01-Blocks/M06.md#m06-01)、[M06-03](../block-learning/01-Blocks/M06.md#m06-03)
- **主讀題位（20）**　EC-Q003、EC-Q028、EC-Q201、EC-Q220、EC-Q239、EC-Q325、EC-Q333、EC-Q348、EC-Q387、EC-Q406、EC-Q443、EC-Q526、P1-Q016、P1-Q111、P2-Q002、P3-Q038、P3-Q039、P3-Q049、P3-Q080、P3-Q091。

<a id="l11"></a>
### L11｜主機與外傳跡證

- **先看來源原題**　`EC-Q068`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L09](#l09)、[L10](#l10)
- **為了這題先學**　[M06-14](../block-learning/01-Blocks/M06.md#m06-14) Hiding Files & Steganography 檔案隱藏與資訊隱寫、[M06-15](../block-learning/01-Blocks/M06.md#m06-15) Covering Tracks & Clearing Logs 痕跡處理與日誌、[M06-17](../block-learning/01-Blocks/M06.md#m06-17) System Hacking Countermeasures 防禦與驗證
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　若工具只回報可疑影像，還需要哪一類紀錄才能判斷是否發生資料外流？

- **延伸微單元**　[M06-05](../block-learning/01-Blocks/M06.md#m06-05)、[M06-06](../block-learning/01-Blocks/M06.md#m06-06)、[M06-07](../block-learning/01-Blocks/M06.md#m06-07)、[M06-08](../block-learning/01-Blocks/M06.md#m06-08)、[M06-09](../block-learning/01-Blocks/M06.md#m06-09)、[M06-10](../block-learning/01-Blocks/M06.md#m06-10)、[M06-11](../block-learning/01-Blocks/M06.md#m06-11)、[M06-12](../block-learning/01-Blocks/M06.md#m06-12)、[M06-13](../block-learning/01-Blocks/M06.md#m06-13)、[M06-16](../block-learning/01-Blocks/M06.md#m06-16)
- **主讀題位（24）**　EC-Q025、EC-Q031、EC-Q057、EC-Q068、EC-Q260、EC-Q295、EC-Q361、EC-Q445、EC-Q454、EC-Q457、EC-Q469、P1-Q002、P1-Q006、P1-Q017、P1-Q068、P2-Q029、P2-Q045、P2-Q046、P2-Q125、P3-Q064、P3-Q065、P3-Q076、P3-Q092、P3-Q119。

<a id="l12"></a>
### L12｜依觀測行為辨認惡意程式

- **先看來源原題**　`EC-Q064`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L11](#l11)
- **為了這題先學**　[M07-08](../block-learning/01-Blocks/M07.md#m07-08) Ransomware 勒索軟體、[M07-02](../block-learning/01-Blocks/M07.md#m07-02) Computer Virus 電腦病毒與生命週期、[M07-03](../block-learning/01-Blocks/M07.md#m07-03) Computer Worms 蠕蟲與自主傳播
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　另一事故只看到主機間自動傳播。指出能判定的行為以及尚缺的勒索證據。

- **延伸微單元**　[M07-01](../block-learning/01-Blocks/M07.md#m07-01)、[M07-04](../block-learning/01-Blocks/M07.md#m07-04)、[M07-05](../block-learning/01-Blocks/M07.md#m07-05)、[M07-06](../block-learning/01-Blocks/M07.md#m07-06)、[M07-10](../block-learning/01-Blocks/M07.md#m07-10)
- **主讀題位（35）**　EC-Q013、EC-Q030、EC-Q064、EC-Q065、EC-Q143、EC-Q168、EC-Q173、EC-Q203、EC-Q235、EC-Q263、EC-Q271、EC-Q279、EC-Q280、EC-Q313、EC-Q326、EC-Q360、EC-Q383、EC-Q420、EC-Q429、EC-Q488、EC-Q503、P1-Q018、P1-Q074、P1-Q075、P1-Q095、P1-Q104、P1-Q107、P2-Q020、P2-Q041、P2-Q070、P2-Q075、P2-Q082、P3-Q050、P3-Q070、P3-Q094。

<a id="l13"></a>
### L13｜用多項跡證評估端點事件

- **先看來源原題**　`EC-Q410`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L11](#l11)、[L12](#l12)
- **為了這題先學**　[M07-16](../block-learning/01-Blocks/M07.md#m07-16) Malware Countermeasures & Incident Response、[M07-07](../block-learning/01-Blocks/M07.md#m07-07) Process、File、Memory & Registry 主機執行與跡證、[M07-15](../block-learning/01-Blocks/M07.md#m07-15) Antivirus、EDR & Anti-Malware Software
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　若端點告警與網路異常同時發生，選兩類要先保全的跡證，說明各回答什麼。

- **延伸微單元**　[M07-09](../block-learning/01-Blocks/M07.md#m07-09)、[M07-11](../block-learning/01-Blocks/M07.md#m07-11)、[M07-12](../block-learning/01-Blocks/M07.md#m07-12)、[M07-13](../block-learning/01-Blocks/M07.md#m07-13)、[M07-14](../block-learning/01-Blocks/M07.md#m07-14)、[M07-R01](../block-learning/01-Blocks/M07.md#m07-r01)
- **主讀題位（32）**　EC-Q014、EC-Q033、EC-Q045、EC-Q046、EC-Q066、EC-Q069、EC-Q074、EC-Q107、EC-Q137、EC-Q138、EC-Q142、EC-Q181、EC-Q183、EC-Q229、EC-Q252、EC-Q277、EC-Q323、EC-Q336、EC-Q363、EC-Q378、EC-Q410、EC-Q412、P1-Q012、P1-Q027、P1-Q037、P2-Q001、P2-Q047、P2-Q084、P2-Q106、P3-Q057、P3-Q090、P3-Q093。

<a id="l14"></a>
### L14｜封包觀測與被動行為

- **先看來源原題**　`EC-Q368`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L04](#l04)
- **為了這題先學**　[M08-R01](../block-learning/01-Blocks/M08.md#m08-r01) 封包擷取、協定與加密可見性、[M08-R02](../block-learning/01-Blocks/M08.md#m08-r02) ARP 欺騙與中間人攻擊
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　一份已提供的封包摘要只有端點和時間。各寫一項能支持與尚待驗證的結論。

- **延伸微單元**　本堂以核心內容為主。
- **主讀題位（19）**　EC-Q004、EC-Q039、EC-Q119、EC-Q151、EC-Q368、EC-Q428、EC-Q448、EC-Q460、EC-Q462、EC-Q492、P1-Q009、P1-Q020、P1-Q036、P1-Q049、P2-Q077、P2-Q087、P3-Q026、P3-Q077、P3-Q078。

<a id="l15"></a>
### L15｜區分全域、網段與埠防護

- **先看來源原題**　`EC-Q422`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L06](#l06)、[L14](#l14)
- **為了這題先學**　[M08-R03](../block-learning/01-Blocks/M08.md#m08-r03) 交換器 MAC、DHCP 與 VLAN 攻擊、[M08-R05](../block-learning/01-Blocks/M08.md#m08-r05) 嗅探偵測、反制與工具判讀
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　讀一份假想的配置摘要，指出哪項是全域啟用、哪項限定 VLAN、哪項界定信任來源。
- **本週回顧**　比較 L11 的主機日誌、L13 的端點告警和 L14 的網路觀測，各能支持哪一類結論。

- **延伸微單元**　[M08-R04](../block-learning/01-Blocks/M08.md#m08-r04)
- **主讀題位（31）**　EC-Q018、EC-Q061、EC-Q067、EC-Q180、EC-Q194、EC-Q241、EC-Q283、EC-Q299、EC-Q300、EC-Q316、EC-Q339、EC-Q357、EC-Q376、EC-Q409、EC-Q422、EC-Q437、EC-Q484、EC-Q490、EC-Q537、P1-Q015、P1-Q061、P1-Q096、P1-Q112、P1-Q115、P2-Q025、P2-Q037、P2-Q066、P2-Q091、P2-Q117、P3-Q003、P3-Q044。

<a id="l16"></a>
### L16｜降低社交工程風險

- **先看來源原題**　`EC-Q315`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L01](#l01)、[L03](#l03)
- **為了這題先學**　[M09-06](../block-learning/01-Blocks/M09.md#m09-06) 獨立查證與反釣魚控制、[M09-02](../block-learning/01-Blocks/M09.md#m09-02) 釣魚、魚叉式釣魚與鯨釣、[M09-03](../block-learning/01-Blocks/M09.md#m09-03) 語音釣魚、簡訊釣魚與身分冒充
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　收到要求變更付款資料的急件時，說出你要用的核對管道和通報條件。

- **延伸微單元**　[M09-01](../block-learning/01-Blocks/M09.md#m09-01)、[M09-04](../block-learning/01-Blocks/M09.md#m09-04)、[M09-05](../block-learning/01-Blocks/M09.md#m09-05)、[M09-R01](../block-learning/01-Blocks/M09.md#m09-r01)
- **主讀題位（50）**　EC-Q035、EC-Q073、EC-Q104、EC-Q120、EC-Q124、EC-Q132、EC-Q208、EC-Q265、EC-Q273、EC-Q286、EC-Q293、EC-Q304、EC-Q311、EC-Q315、EC-Q341、EC-Q343、EC-Q351、EC-Q372、EC-Q373、EC-Q382、EC-Q389、EC-Q401、EC-Q416、EC-Q444、EC-Q455、EC-Q477、EC-Q496、EC-Q501、EC-Q508、EC-Q525、EC-Q530、EC-Q532、P1-Q023、P1-Q045、P1-Q060、P1-Q070、P1-Q076、P1-Q086、P1-Q089、P1-Q110、P2-Q005、P2-Q011、P2-Q022、P2-Q026、P2-Q031、P2-Q094、P2-Q108、P3-Q014、P3-Q046、P3-Q053。

<a id="l17"></a>
### L17｜用變化點辨認可用性異常

- **先看來源原題**　`P2-Q009`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L14](#l14)、[L15](#l15)
- **為了這題先學**　[M10-R03](../block-learning/01-Blocks/M10.md#m10-r03) DDoS 異常偵測方法、[M10-R01](../block-learning/01-Blocks/M10.md#m10-r01) DoS／DDoS 的資源模型與攻擊類型
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　流量突然跳升且工作佇列變長。說出如何區別預期活動、應用資源瓶頸與可疑事件。

- **延伸微單元**　[M10-R02](../block-learning/01-Blocks/M10.md#m10-r02)
- **主讀題位（30）**　EC-Q056、EC-Q083、EC-Q094、EC-Q110、EC-Q111、EC-Q116、EC-Q147、EC-Q154、EC-Q191、EC-Q269、EC-Q306、EC-Q356、EC-Q384、EC-Q391、EC-Q430、EC-Q433、EC-Q435、EC-Q474、EC-Q487、P1-Q032、P1-Q040、P1-Q042、P1-Q067、P2-Q009、P2-Q073、P2-Q080、P2-Q085、P2-Q102、P3-Q045、P3-Q120。

<a id="l18"></a>
### L18｜按瓶頸選擇緩解措施

- **先看來源原題**　`EC-Q238`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L17](#l17)
- **為了這題先學**　[M10-R04](../block-learning/01-Blocks/M10.md#m10-r04) DDoS 緩解與服務韌性
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　若頻寬未滿而工作佇列已滿，挑一個能證明緩解有效的指標。

- **延伸微單元**　本堂以核心內容為主。
- **主讀題位（13）**　EC-Q005、EC-Q050、EC-Q205、EC-Q227、EC-Q238、EC-Q247、EC-Q256、EC-Q307、EC-Q319、EC-Q419、P1-Q038、P1-Q092、P2-Q116。

<a id="l19"></a>
### L19｜工作階段識別值的生命週期

- **先看來源原題**　`EC-Q085`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L10](#l10)、[L14](#l14)
- **為了這題先學**　[M11-R03](../block-learning/01-Blocks/M11.md#m11-r03) Session Fixation 與生命週期防護、[M11-R02](../block-learning/01-Blocks/M11.md#m11-r02) Session Token 竊取、預測與重放
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　在登入、提升權限、登出三個事件中，說明識別值各應如何管理。

- **延伸微單元**　[M11-R01](../block-learning/01-Blocks/M11.md#m11-r01)
- **主讀題位（40）**　EC-Q052、EC-Q060、EC-Q085、EC-Q101、EC-Q105、EC-Q121、EC-Q153、EC-Q184、EC-Q202、EC-Q209、EC-Q213、EC-Q230、EC-Q243、EC-Q261、EC-Q276、EC-Q288、EC-Q318、EC-Q327、EC-Q335、EC-Q344、EC-Q358、EC-Q366、EC-Q367、EC-Q403、EC-Q423、EC-Q466、EC-Q500、EC-Q509、P1-Q004、P1-Q005、P1-Q083、P1-Q113、P1-Q118、P2-Q071、P2-Q076、P2-Q101、P2-Q105、P3-Q007、P3-Q010、P3-Q047。

<a id="l20"></a>
### L20｜IDS 與 IPS 的處置差異

- **先看來源原題**　`P3-Q072`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L15](#l15)、[L17](#l17)
- **為了這題先學**　[M12-R01](../block-learning/01-Blocks/M12.md#m12-r01) IDS／IPS 原理與偵測效能、[M12-R02](../block-learning/01-Blocks/M12.md#m12-r02) 防火牆類型、狀態與規則
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　同一筆事件在旁路 IDS 與路徑中的 IPS 都出現告警。哪項證據才能確認阻擋？
- **本週回顧**　從 L16–L19 選一個情境，先說需要哪項證據，再說應使用哪項控制。

- **延伸微單元**　[M12-R04](../block-learning/01-Blocks/M12.md#m12-r04)
- **主讀題位（23）**　EC-Q022、EC-Q041、EC-Q072、EC-Q127、EC-Q159、EC-Q204、EC-Q212、EC-Q324、EC-Q350、EC-Q517、P1-Q008、P1-Q013、P1-Q080、P1-Q097、P1-Q098、P2-Q008、P2-Q010、P2-Q023、P2-Q028、P2-Q048、P3-Q040、P3-Q072、P3-Q073。

<a id="l21"></a>
### L21｜從偵測落差回到邊界證據

- **先看來源原題**　`EC-Q217`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L20](#l20)
- **為了這題先學**　[M12-R03](../block-learning/01-Blocks/M12.md#m12-r03) IDS／防火牆規避與正規化
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　針對感測器和伺服器紀錄不一致的假想事件，提出兩項需比對的受管證據。

- **延伸微單元**　本堂以核心內容為主。
- **主讀題位（25）**　EC-Q037、EC-Q049、EC-Q134、EC-Q164、EC-Q167、EC-Q217、EC-Q226、EC-Q254、EC-Q259、EC-Q320、EC-Q342、EC-Q352、EC-Q449、EC-Q464、EC-Q481、EC-Q482、EC-Q502、P1-Q014、P1-Q056、P2-Q053、P2-Q068、P3-Q004、P3-Q011、P3-Q095、P3-Q096。

<a id="l22"></a>
### L22｜Web 伺服器加固與驗證

- **先看來源原題**　`EC-Q141`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L05](#l05)、[L20](#l20)
- **為了這題先學**　[M13-R03](../block-learning/01-Blocks/M13.md#m13-r03) Web Server 設定、檔案暴露與加固、[M13-R01](../block-learning/01-Blocks/M13.md#m13-r01) Web Server 架構、偵察與評估工具、[M13-R04](../block-learning/01-Blocks/M13.md#m13-r04) Web Server 入侵影響與監測
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　完成更新後，說出要留哪些版本、設定或存取證據查核加固效果。

- **延伸微單元**　[M13-R02](../block-learning/01-Blocks/M13.md#m13-r02)
- **主讀題位（26）**　EC-Q006、EC-Q015、EC-Q019、EC-Q043、EC-Q048、EC-Q141、EC-Q144、EC-Q175、EC-Q219、EC-Q298、EC-Q347、EC-Q369、EC-Q397、EC-Q417、EC-Q480、EC-Q524、P1-Q030、P1-Q077、P1-Q078、P1-Q094、P1-Q119、P2-Q003、P2-Q012、P2-Q030、P2-Q104、P3-Q058。

<a id="l23"></a>
### L23｜從信任邊界辨認 XSS

- **先看來源原題**　`P3-Q059`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L19](#l19)、[L22](#l22)
- **為了這題先學**　[M14-R02](../block-learning/01-Blocks/M14.md#m14-r02) XSS 與用戶端腳本安全、[M14-R01](../block-learning/01-Blocks/M14.md#m14-r01) 認證、授權與 API 物件存取控制、[M14-R03](../block-learning/01-Blocks/M14.md#m14-r03) CSRF、Clickjacking 與跨來源控制
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　若同一份事件摘要同時提到使用者瀏覽器和資料庫，哪一項線索最能區分 XSS 與伺服器端問題？

- **延伸微單元**　本堂以核心內容為主。
- **主讀題位（13）**　EC-Q102、EC-Q242、EC-Q305、EC-Q364、EC-Q390、EC-Q470、P2-Q092、P2-Q103、P3-Q024、P3-Q059、P3-Q083、P3-Q084、P3-Q085。

<a id="l24"></a>
### L24｜錯誤回應揭露與安全設計

- **先看來源原題**　`EC-Q165`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L22](#l22)、[L23](#l23)
- **為了這題先學**　[M14-R06](../block-learning/01-Blocks/M14.md#m14-r06) 安全設計、元件、日誌與供應鏈、[M14-R05](../block-learning/01-Blocks/M14.md#m14-r05) 檔案包含、上傳與伺服器端注入
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　對照一則外部錯誤訊息和一筆內部日誌，指出哪些欄位應只留在受控日誌。

- **延伸微單元**　[M14-R04](../block-learning/01-Blocks/M14.md#m14-r04)、[M14-R07](../block-learning/01-Blocks/M14.md#m14-r07)
- **主讀題位（29）**　EC-Q009、EC-Q027、EC-Q086、EC-Q125、EC-Q165、EC-Q170、EC-Q176、EC-Q272、EC-Q291、EC-Q362、EC-Q371、EC-Q377、EC-Q385、EC-Q425、EC-Q463、EC-Q479、EC-Q494、P1-Q053、P1-Q105、P1-Q108、P2-Q024、P2-Q049、P2-Q055、P2-Q079、P2-Q109、P2-Q113、P3-Q019、P3-Q062、P3-Q075。

<a id="l25"></a>
### L25｜讓查詢結構和使用者資料分離

- **先看來源原題**　`P3-Q097`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L23](#l23)、[L24](#l24)
- **為了這題先學**　[M15-R04](../block-learning/01-Blocks/M15.md#m15-r04) SQL 注入防護與修正驗證、[M15-R01](../block-learning/01-Blocks/M15.md#m15-r01) SQL 注入原理與查詢結構
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　說明要如何驗證特殊字元仍按資料處理，以及原本的搜尋行為仍能正常使用。
- **本週回顧**　用 L23 的物件授權、L24 的信任邊界與本堂的查詢參數，比較三種問題的修正位置。

- **延伸微單元**　[M15-R02](../block-learning/01-Blocks/M15.md#m15-r02)、[M15-R03](../block-learning/01-Blocks/M15.md#m15-r03)
- **主讀題位（43）**　EC-Q010、EC-Q093、EC-Q100、EC-Q158、EC-Q160、EC-Q162、EC-Q163、EC-Q172、EC-Q178、EC-Q190、EC-Q211、EC-Q237、EC-Q245、EC-Q264、EC-Q303、EC-Q321、EC-Q338、EC-Q370、EC-Q380、EC-Q392、EC-Q395、EC-Q396、EC-Q398、EC-Q411、EC-Q458、EC-Q472、EC-Q515、EC-Q529、P1-Q031、P1-Q044、P1-Q046、P1-Q065、P1-Q072、P1-Q084、P2-Q050、P2-Q051、P2-Q057、P2-Q060、P2-Q081、P2-Q122、P3-Q013、P3-Q063、P3-Q097。

<a id="l26"></a>
### L26｜無線接入的集中式認證

- **先看來源原題**　`EC-Q497`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L14](#l14)、[L20](#l20)
- **為了這題先學**　[M16-R01](../block-learning/01-Blocks/M16.md#m16-r01) Wi-Fi 架構、認證與加密、[M16-R05](../block-learning/01-Blocks/M16.md#m16-r05) 無線防護、監測與隔離
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　公司 Wi-Fi 出現同名基地台時，指出用戶端與管理端各應核對的證據。

- **延伸微單元**　[M16-R02](../block-learning/01-Blocks/M16.md#m16-r02)、[M16-R03](../block-learning/01-Blocks/M16.md#m16-r03)、[M16-R04](../block-learning/01-Blocks/M16.md#m16-r04)
- **主讀題位（43）**　EC-Q011、EC-Q051、EC-Q062、EC-Q079、EC-Q089、EC-Q092、EC-Q123、EC-Q152、EC-Q155、EC-Q156、EC-Q171、EC-Q200、EC-Q223、EC-Q234、EC-Q267、EC-Q282、EC-Q297、EC-Q309、EC-Q328、EC-Q407、EC-Q473、EC-Q483、EC-Q489、EC-Q497、EC-Q511、P1-Q047、P1-Q055、P1-Q059、P1-Q090、P1-Q101、P1-Q122、P2-Q019、P2-Q062、P2-Q064、P2-Q078、P2-Q088、P2-Q098、P3-Q043、P3-Q060、P3-Q061、P3-Q081、P3-Q103、P3-Q104。

<a id="l27"></a>
### L27｜區分裝置管理與 App 控制

- **先看來源原題**　`P3-Q082`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L10](#l10)、[L19](#l19)
- **為了這題先學**　[M17-R01](../block-learning/01-Blocks/M17.md#m17-r01) Android／iOS 平台、權限與裝置管理、[M17-R02](../block-learning/01-Blocks/M17.md#m17-r02) 行動 APP 資料、通訊與工作階段
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　公司手機遺失時，為裝置、帳號與資料各選一項應檢查的控制。

- **延伸微單元**　[M17-R03](../block-learning/01-Blocks/M17.md#m17-r03)、[M17-R04](../block-learning/01-Blocks/M17.md#m17-r04)、[M17-R05](../block-learning/01-Blocks/M17.md#m17-r05)
- **主讀題位（38）**　EC-Q016、EC-Q017、EC-Q040、EC-Q058、EC-Q103、EC-Q113、EC-Q129、EC-Q145、EC-Q195、EC-Q197、EC-Q257、EC-Q281、EC-Q337、EC-Q375、EC-Q394、EC-Q400、EC-Q404、EC-Q424、EC-Q465、EC-Q485、EC-Q498、EC-Q521、EC-Q533、P1-Q001、P1-Q007、P1-Q043、P1-Q048、P1-Q066、P1-Q102、P2-Q017、P2-Q018、P2-Q063、P2-Q089、P2-Q112、P2-Q120、P2-Q121、P3-Q006、P3-Q082。

<a id="l28"></a>
### L28｜驗證開機信任與現場影響

- **先看來源原題**　`EC-Q402`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L15](#l15)、[L26](#l26)
- **為了這題先學**　[M18-R02](../block-learning/01-Blocks/M18.md#m18-r02) IoT 憑證、韌體與資料保護、[M18-R04](../block-learning/01-Blocks/M18.md#m18-r04) OT／ICS／SCADA 架構與工業協定、[M18-R06](../block-learning/01-Blocks/M18.md#m18-r06) IoT／OT 防護、分段與維運
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　說出驗證點應在哪個階段，並指出 OT 設備啟用此控制前應確認的一個現場條件。

- **延伸微單元**　[M18-R01](../block-learning/01-Blocks/M18.md#m18-r01)、[M18-R03](../block-learning/01-Blocks/M18.md#m18-r03)、[M18-R05](../block-learning/01-Blocks/M18.md#m18-r05)
- **主讀題位（38）**　EC-Q077、EC-Q087、EC-Q096、EC-Q097、EC-Q115、EC-Q146、EC-Q188、EC-Q224、EC-Q253、EC-Q274、EC-Q287、EC-Q290、EC-Q301、EC-Q308、EC-Q345、EC-Q346、EC-Q354、EC-Q402、EC-Q421、EC-Q467、EC-Q491、EC-Q506、EC-Q510、EC-Q512、EC-Q520、P1-Q011、P1-Q025、P1-Q034、P1-Q117、P2-Q027、P2-Q044、P2-Q054、P2-Q074、P2-Q090、P3-Q012、P3-Q020、P3-Q067、P3-Q099。

<a id="l29"></a>
### L29｜雲端身分撤權與查核

- **先看來源原題**　`EC-Q452`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L10](#l10)、[L22](#l22)
- **為了這題先學**　[M19-R02](../block-learning/01-Blocks/M19.md#m19-r02) 雲端 IAM、角色與 API 權限、[M19-R01](../block-learning/01-Blocks/M19.md#m19-r01) 雲端模型、架構與共同責任、[M19-R03](../block-learning/01-Blocks/M19.md#m19-r03) 雲端儲存、公開暴露與 IMDS
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　寫下兩項能證明離職人員已無法存取雲端資源的查核結果。

- **延伸微單元**　[M19-R04](../block-learning/01-Blocks/M19.md#m19-r04)、[M19-R05](../block-learning/01-Blocks/M19.md#m19-r05)、[M19-R06](../block-learning/01-Blocks/M19.md#m19-r06)
- **主讀題位（42）**　EC-Q012、EC-Q020、EC-Q042、EC-Q071、EC-Q095、EC-Q099、EC-Q117、EC-Q126、EC-Q130、EC-Q139、EC-Q192、EC-Q228、EC-Q240、EC-Q268、EC-Q294、EC-Q322、EC-Q340、EC-Q408、EC-Q414、EC-Q436、EC-Q450、EC-Q452、EC-Q459、EC-Q531、EC-Q542、P1-Q024、P1-Q051、P1-Q054、P1-Q073、P1-Q106、P1-Q120、P2-Q014、P2-Q033、P2-Q035、P2-Q096、P2-Q119、P3-Q008、P3-Q037、P3-Q066、P3-Q069、P3-Q098、P3-Q116。

<a id="l30"></a>
### L30｜把 PKI 連回端點驗證

- **先看來源原題**　`P3-Q121`。閉卷先選答案，標出一條題幹線索。
- **先備**　[L19](#l19)、[L26](#l26)、[L27](#l27)、[L29](#l29)
- **為了這題先學**　[M20-R04](../block-learning/01-Blocks/M20.md#m20-r04) PKI、憑證、TLS 與傳輸信任、[M20-R02](../block-learning/01-Blocks/M20.md#m20-r02) 非對稱加密、金鑰交換與數位簽章、[M20-R03](../block-learning/01-Blocks/M20.md#m20-r03) 雜湊、MAC、鹽值與完整性
- **回到原題**　重答並說明選項依據，再讀本機答案頁同一課次的來源標答與教學判準。
- **換情境檢核**　一張憑證有受信任的簽發者，但名稱不符。說明判斷，以及它在 Web 與行動應用裡的意義。
- **本週回顧**　跨章取一個情境，串起 L19 的工作階段、L27 的 TLS 與 L29 的存取權限。

- **延伸微單元**　[M20-R01](../block-learning/01-Blocks/M20.md#m20-r01)、[M20-R05](../block-learning/01-Blocks/M20.md#m20-r05)、[M20-R06](../block-learning/01-Blocks/M20.md#m20-r06)、[M20-R07](../block-learning/01-Blocks/M20.md#m20-r07)
- **主讀題位（50）**　EC-Q024、EC-Q032、EC-Q053、EC-Q063、EC-Q070、EC-Q082、EC-Q084、EC-Q088、EC-Q131、EC-Q179、EC-Q185、EC-Q196、EC-Q199、EC-Q218、EC-Q222、EC-Q249、EC-Q262、EC-Q284、EC-Q289、EC-Q292、EC-Q314、EC-Q329、EC-Q349、EC-Q379、EC-Q386、EC-Q393、EC-Q475、EC-Q493、EC-Q495、EC-Q538、P1-Q026、P1-Q028、P1-Q035、P1-Q085、P1-Q114、P1-Q116、P1-Q124、P2-Q021、P2-Q034、P2-Q038、P2-Q043、P2-Q061、P2-Q065、P2-Q111、P3-Q002、P3-Q056、P3-Q071、P3-Q074、P3-Q115、P3-Q121。

<a id="blueprint-transition"></a>

## CEH 知識考試版本｜2026-12-18 核對

EC-Council 12/17 的考試版本通知列出三個日期。2027/02/01 新版 Blueprint v6 開放應試，現行 v5 可考到 2027/11/01，2027/11/02 起只提供 v6。預約前請查[認證網站](https://www.cert.eccouncil.org/)，核對所選版本、考日和考券效期。

課程的 v13 與考試藍圖的版本各自編號。這項通知適用於 CEH 知識考試，現有課序照常，CEHP 實作另依其考試規定。
