# 退休金錢系統

一個用於計算退休所需存款的 Python API 系統。

## 功能特色

- 即時退休金計算
- 批次計算功能，提升前端響應速度
- RESTful API 設計
- 支援跨域請求

## 環境設置

### 1. 啟動虛擬環境

```bash
# 啟動虛擬環境
source venv/bin/activate

# Windows 用戶使用
# venv\Scripts\activate
```

### 2. 安裝依賴

```bash
pip install -r requirements.txt
```

### 3. 運行服務

```bash
python api_design.py
```

服務將在 `http://localhost:5001` 啟動。

## API 端點

### 即時計算 - POST /api/calculate

計算個人退休所需存款。

**請求參數：**
```json
{
  "current_age": 30,
  "retirement_age": 65,
  "life_expectancy": 85,
  "monthly_expense": 30000,
  "current_savings": 0,
  "annual_return": 0.02,
  "inflation_rate": 0.015
}
```

### 批次計算 - POST /api/batch_calculate

為前端滑竿提供預計算數據。

**請求參數：**
```json
{
  "current_age": 30,
  "retirement_age": 65,
  "life_expectancy": 85,
  "current_savings": 0,
  "annual_return": 0.02,
  "inflation_rate": 0.015
}
```

## 停用虛擬環境

```bash
deactivate
```