# Python 基礎演算法與 LeetCode 練習筆記

本專案收錄了 Python 基礎語法教學、資料結構操作（List, Dict, String）、位元運算以及經典演算法題目的實作。程式碼中包含了詳細的註解與複雜度分析，適合用於複習 Python 核心觀念與面試準備。

## 目錄

- [LeetCode 解題列表](#-leetcode-解題列表)
- [動態規劃與遞迴 (New!)](#-動態規劃與遞迴)
- [演算法實作](#-演算法實作)
- [資料結構與基礎操作](#-資料結構與基礎操作)
- [Python 特性與記憶體管理](#-python-特性與記憶體管理)

---

## LeetCode 解題列表

本庫包含以下經典題目的實作與多種解法分析（包含時間複雜度優化）：

| 題目類型 | 題目描述 | 函式名稱 | 備註 |
| :--- | :--- | :--- | :--- |
| **Math/DP** | Fibonacci Sequence (費氏數列) | `leetcode_fibonacci_seq` | 比較 **Recursion**, **Memoization**, **Greedy (Iterative)** 三種解法 |
| **Recursion** | Function Parsing (函式解析) | `leetcode_function_parsing` | 前綴表達式解析 (Prefix Notation)，處理巢狀函式呼叫 |
| **Array/Hash** | Two Sum (兩數之和) | `leetcode_two_sum` | 包含 O(N²) 與 O(N) 解法 |
| **DP/Greedy** | Best Time to Buy and Sell Stock (買賣股票最佳時機 I) | `leetcode_stock_trade_i` | 包含雙指標與遍歷解法 |
| **DP/Greedy** | Best Time to Buy and Sell Stock III (買賣股票 III) | `leetcode_stock_trade_iii` | 限制兩次交易的動態規劃思路 |
| **String** | Longest Substring Without Repeating Characters | `leetcode_lonest_substring_without_repeating` | 使用 **Sliding Window** 與 Hash Map |
| **Math** | Roman to Integer (羅馬數字轉整數) | `leetcode_roman_integer` | 數學邏輯實作 |
| **Math** | Integer to Roman (整數轉羅馬數字) | `leetcode_integer_to_roman` | 貪婪演算法思路 |
| **Linked List** | Merge Two Sorted Lists (合併兩個排序列表) | `leetcode_merge_two_sorted_lists` | 包含 O(N) 優化解法 |
| **Math** | Reverse Integer (反轉整數) | `leetcode_reverse_decimal_num` | 處理整數反轉邏輯 |

---

## 🧩 動態規劃與遞迴

此章節探討 **Dynamic Programming (DP)** 的核心思想與實作步驟 (`dp.py`)。

### 核心概念：Top-Down vs Bottom-Up
- **Top-Down (Backtracking):**
  - **概念:** 降維打擊 (De-rank)。從大問題拆解成小問題，例如 `F(N) = F(N-1) + F(N-2)`。
  - **優化:** 使用 **Memoization (記憶化)** 消除重複計算，將時間複雜度從 O(2^N) 降至 O(N)。
  - **實作:** 遞迴 (Recursion)。
- **Bottom-Up (Greedy/Iterative):**
  - **概念:** 算術繼承。從基礎案例 `F(0), F(1)` 一路推導至 `F(N)`。
  - **優化:** 空間複雜度可降至 O(1)。
  - **實作:** 迴圈 (Loop)。

### 實作案例
1. **Fibonacci Sequence:**
   - `FG(k)`: Bottom-up 貪婪解法，最節省空間。
   - `F(k)`: 原始遞迴解法，教學用途，效率低。
   - `FMemo(k, memo)`: 結合 Look-up table 的高效遞迴。

2. **Function Parsing (前綴表達式解析):**
   - 題目：解析如 `h f 5 g 3 4 3` 的字串。
   - 函式定義：`f(x)=2x-3`, `g(x,y)=2x+y-7`, `h(x,y,z)=3x-2y+z`。
   - 解法：利用 **遞迴 (Backtracking)** 處理參數消耗，將 `String List` 視為 Stack 依序解析。

---

## 演算法實作

### 排序演算法 (Sorting)
- **Bubble Sort (氣泡排序):** 實作了基礎氣泡排序與遞減排序 (`basic_bubble_sort`, `basic_bubble_sort_descending`)。
- **Python Sort:** 深入探討 Python 內建 `.sort()` 的使用，包含：
  - `reverse` 參數使用。
  - **Custom Key Sorting:** 使用 `lambda` 針對字典、Tuple 或特定邏輯（如字母順序、字串長度）進行排序。

### 位元運算 (Bitwise Operation)
- **基礎操作:** AND (`&`), OR (`|`), Shift (`>>`, `<<`) 的原理與實作。
- **應用:**
  - 判斷奇偶數 (`n & 1`)。
  - 二進位轉換 (`printBin`, `printBinAlt`)。
  - Bit Masking 的概念。

### Sliding Window (滑動視窗)
- 實作了 "Head" 與 "Tail" 指標移動的概念，用於解決連續子字串或子陣列問題（如最長不重複子字串）。

---

## 📚 資料結構與基礎操作

### 列表 (List)
- **Slicing (切片):** 包含 `list[start:end:step]` 的各種變化與反轉操作。
- **操作:** Append, Pop, Insert, Remove 的時間複雜度分析。
- **列表處理:**
  - `leetcode_shuffle_two_lists`: 洗牌算法（交叉合併兩個列表）。
  - `basic_search`: 尋找重複元素。

### 字典 (Dictionary)
- **基礎操作:** 新增、查詢、刪除、遍歷 (`.items()`, `.keys()`)。
- **效能分析:** 比較 List O(N) 與 Dict O(1) 的搜尋時間複雜度。
- **應用:** 用於直方圖統計 (`leetcode_alphabet_histogram`) 與快速查找。

### 字串 (String)
- **轉換:** `split()` 與 `join()` 的使用。
- **ASCII:** `ord()` 與 `chr()` 的轉換與應用。

---

## Python 特性與記憶體管理

### 變數與記憶體複製
- **Mutable vs Immutable:**
  - **Immutable (不可變):** int, float, str, tuple。
  - **Mutable (可變):** list, dict。
- **Copy (複製):**
  - **Shallow Copy (淺拷貝):** `b = a` (參照相同記憶體位址)。
  - **Deep Copy (深拷貝):** `b = a[:]` 或 `list(a)` (建立新的記憶體空間)。
- **Call by Reference:** 探討函式傳遞可變物件時的副作用 (`basic_call_by_reference`)。

### 語法糖與技巧
- **List Comprehension:** `[x for x in a if x > 5]`。
- **Lambda:** 匿名函式在排序中的應用。
- **Simplified If-Else:** 三元運算子 `y = 1 if x > 0 else -1`。

---

## 時間複雜度筆記

程式碼中針對不同演算法進行了 Big-O 分析：
- **O(1):** Dictionary 查找, List Index 存取。
- **O(N):** 線性搜尋, 單層迴圈。
- **O(N²):** 雙層迴圈 (如 Bubble Sort, 兩數之和暴力解)。
- **O(2^N):** 未經優化的遞迴 (如原始 Fibonacci)。
