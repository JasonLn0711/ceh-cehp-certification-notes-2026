# CEH 知識考試｜Block 學習與本機工具

> **現行教學課序**　請開啟[原題導向六週 30 堂](original-question-course-2026-12-09/README.md)。本頁提供獨立的 36 題診斷、個人補強、間隔複習與應考驗收。

**2026/12/28–2027/1/26 備考期間**　依[首讀與三次複習](studytracker-anki-2026-12-28.md#ceh-0127)執行。從 L16 開始，每堂首讀後在 D+1、D+4、D+9 回想。以下診斷、模考、08:00 菜單和獨立複測留待另行啟用。

## 從頭開始本輪學習

先從[36 題閉卷診斷](block-learning/00-學習入口.md)逐題作答，依結果進入 M01–M20 的弱點補強與間隔複測。考前核對 153 個考綱細項、錯題訂正、兩份完整模考及各領域樣本，門檻見[應考驗收](block-learning/02-適應式排程.md)。本輪掌握度從未診斷開始；重啟前的匯入資料保存在私人目錄的 `history-before-restart-2026-12-08/imports.tsv`。[Kairos 教材維護入口](../../kairos-learning/docs/ceh-bilingual-publishing-plan.zh-tw.md)。


[開啟學習包](block-learning/00-學習入口.md) · [選題規則](block-learning/02-適應式排程.md) · [私人紀錄範本](block-learning/03-學習紀錄範本.md)

下載版位於 `~/Downloads/CEH-v13-Block-Learning.zip`。解壓後直接開啟 `00-學習入口.md`，可以離線完成 36 題診斷並查閱每題解析。個人進度可使用包內空白範本，或在這個 CEH 工作區使用本機工具。請選一種作為私人正本；從紙筆轉入工具時只輸入實際回答。

## 在工作區接續學習

以下指令從 CEH 儲存庫根目錄執行，使用 Python 3.10 以上及標準函式庫。檔案修改日期不參與排序；程式以台灣日期和本人回報的 CEH＋CEHP 用時選題。

```sh
python3 tools/block_learning/study.py status
python3 tools/block_learning/study.py menu
python3 tools/block_learning/study.py resume
```

`menu` 保存當天的一份菜單，再次開啟會取回相同題位。`resume` 只顯示其中未答題；`status` 顯示各概念狀態、複習日、來源題幹群熟悉度、考綱細項、各領域有效樣本及待完成的錯題複測。自己的當日用時須回報才會扣除。可用 `time --on YYYY-MM-DD 分鐘` 補登本週其他天的用時；同一天重報時填當天合計。

| 要做的事 | 接在 `python3 tools/block_learning/study.py` 後的參數 |
|---|---|
| 選短版或深入版 | `menu --mode 30` 或 `menu --mode 120`，當天首次開單時選 |
| 上課日限 25 分鐘 | `menu --course-day` |
| 記下已用時間 | `time 25 --course-day`，例為今日 CEH＋CEHP 實際共 25 分鐘 |
| 閱讀中斷、完成閱讀 | `bookmark M17-R02 "讀到 TLS 對端驗證"`、`finish-reading` |
| 註記實際見過的來源題 | `source-seen EC-Q281`，同題幹群只計一次 |
| 先避開已見或有爭議的章節題 | `exclude 題號 "原因"`；原診斷題由同章未見題補位 |
| 提交本人首答 | `answer 題號 選項 信心 證據類型 --reason "我的判準與排除理由"` |
| 新編換例 | `variation 私人題目.json`；成功後可用變式 ID 提交作答 |
| 對特定錯題複測 | 提交新題時加 `--parent 原錯題ID`，同單元回訪自動連回最早的待修正錯題 |

選項為 A–D，信心為 low／medium／high。證據類型為 `guess` 猜測、`help` 有提示、`unexplained` 無法解釋、`partial` 理由尚缺條件、`reasoned` 未見閉卷且能解釋、`seen` 已見或 `hold` 待核。獨立閉卷作答才使用 unexplained／partial／reasoned。診斷題附對應考綱細項；其他題在判準對應明確時用 `--objective M17.04` 等章內細項登錄。正式題目以不同題幹提供新證據；首答保留原值。

補充變式的 JSON 欄位為 `id`（V- 開頭）、`unit`、`stem`、`options`（以 A–D 為鍵）、`answer`、`explanation`、`distractors`（三個錯誤選項各附理由）、`source`（可查證依據）。請教學者先檢查答案與情境差異，再存入私人區。程式比對原創題庫、保留卷及已知來源的正規化題幹。語意近似、題目授權與獨立性由出題者查核。

## 模考

兩份既有保留卷各有 125 題，學習包只附入口。測前先與本人確認曝光、近似題及答案爭議，核對後再開卷。出卷與批改分開。私人答題單可用以下指令產生；重做時另取檔名，以保留每次原始回覆。

```sh
python3 tools/block_learning/mock_review.py --blank mock-a
python3 tools/block_learning/mock_review.py 私人A卷作答.json 私人B卷作答.json
```

空白表只列題號；可把輸出存至既有私人紀錄。填入每題選項或空答、含時區的開始／交卷時間，並據實填寫六項施測條件。替換題請在 `replacements` 以原題位作鍵，附 `stem`、`options`、`answer`、`domain`（1–9）、`source`、`rationale`、`independently_reviewed` 與 `unseen`。替換題的版本、出處、授權及比對紀錄由出卷者保存。第一次看試卷或答案後要更新曝光狀態。工具會依原鍵或替換鍵批改，檢查時間及兩卷是否分週，列出各領域分子、分母與錯題；當週實際分鐘另用 `time` 登錄。

## 原始資料與重建

- 私人來源快照存於 `.local/source/2026-12-08-block-learning/`。其中保留原始提案及 Study Pack 原位元組。原 ZIP SHA-256 為 `1939a5522964ad045246d29309b2b4b04ea08bda1e5b44a5576201db6b75c014`。公開 Block 頁保留教材及題號對照。個人回覆、題庫來源附件的交付識別資訊及私人資料庫各自保管。
- 初次匯入只採已有實際回答、能對到微單元的紀錄，來源指標留在 `.local/block-learning/imports.tsv`。正式作答、排除題、今日菜單與用時存於同一私人目錄的 SQLite 資料庫。跨機接續時應透過私人管道移交該目錄，可攜 ZIP 內只附空白範本。
- [原始題庫登錄](../notes/2026-11-09-ceh-v13-mock-exams/README.md)保存來源間差異。[既有原創題庫](../assessments/practice-bank/README.md)提供閉卷練習及兩份模考。課程先備與近似主題由編者逐項對照；[對照表](../tools/block_learning/topics.tsv)保留 149 微單元、161 路線單元與章節題之間的關係。[Kairos 讀回紀錄](../tools/block_learning/kairos-2026-12-08.tsv)記下正文雜湊或索引狀態。正文已核表示公開網址回傳相符的課次標題與可讀文章內容；只核到索引者另附包內補充。
- 重建會從已保存的 12/08 原 ZIP 重算，輸出 20 份 Block、入口及兩份規則／範本。每份檔案在臨時目錄解壓後逐一比對，再更新 Downloads 的 ZIP。

```sh
python3 tools/block_learning/build.py
python3 tools/block_learning/check_blocks.py
python3 assessments/practice-bank/check.py
```

## 08:00 推播交接

沿用 Asia/Taipei 08:00 原任務。[適應式排程](block-learning/02-適應式排程.md)末段有完整推播指令。切換時先驗證原任務的身分、目的地、私人紀錄讀取與回寫權限，再將同日菜單連續讀取兩次核對一致。傳送後才寫入原任務的私人送達回執。2026-12-08 經目前帳號查詢，可見的七個排程中無符合的 CEH 任務，就地切換與首次送達仍待原任務可存取。
