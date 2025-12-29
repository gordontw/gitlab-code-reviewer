# GitLab Code Reviewer Extension

這個 extension 協助您從 Self-Hosted GitLab 取得 Merge Request (MR) 並進行 Code Review。

## Commands

### /review-mr

Usage: `/review-mr <mr_id> [focus_area]`

此指令會抓取指定 MR ID 的變更內容，並進行 Code Review。您可以指定 `focus_area` 來針對特定面向進行深度審查。

**參數說明：**

*   `<mr_id>`: (必填) GitLab Merge Request ID。
*   `[focus_area]`: (選填) 指定審查重點。
    *   (預設): 執行全方位檢查 (包含所有面向)。
    *   `security`: **安全性審查**。專注於漏洞、Injection 風險、權限控管與資料外洩。
    *   `performance`: **效能審查**。專注於演算法效率、資料庫查詢 (N+1)、資源洩漏。
    *   `maintainability`: **架構與維護性**。專注於引用影響、命名、邏輯複雜度、依賴關係。
    *   `style`: **風格審查**。專注於縮排、格式、註解規範 (Linter level)。

## 設定 (Setup)

此 extension 會自動從目前的 git 目錄偵測 GitLab Host 與專案路徑。您只需要設定：

*   `GITLAB_TOKEN`: 您的 GitLab Personal Access Token (API scope)

您可以將此 Token 加入您的 `.zshrc` 或 `.bashrc`:
`export GITLAB_TOKEN="your-token-here"`

## Review 重點詳細說明

1.  **影響範圍分析 (Impact Analysis)**: (預設/Security/Maintainability 模式啟動)
    *   分析前後文引用。
    *   確認是否有 Breaking Changes。
2.  **安全性 (Security)**:
    *   OWASP Top 10 (SQLi, XSS, etc.)
    *   敏感資料檢查。
3.  **效能 (Performance)**:
    *   迴圈內的複雜運算。
    *   資料庫查詢優化。
4.  **程式碼風格 (Style)**:
    *   符合語言慣例。
    *   可讀性。

## Agent 行為指南

當收到指令時，Agent 會根據指定的模式調整分析深度。預設情況下會執行所有檢查。
