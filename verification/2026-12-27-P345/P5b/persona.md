# P5b 人設：接過一個客戶的 Instagram AI 外包案，現在想把它變成產品，決定先招 5–10 隊電商當「創始版用戶」，卡在「粗糙的東西到底要怎麼交到他們手上」

**原文**：https://news.ycombinator.com/item?id=47350793
**標題**：Ask HN: How do you find early users willing to bet on a rough product?
**日期**：2026-03-12（HN 作者 `vinzify`，1 分，**零留言**）

原文全文另經 HN 官方搜尋 API 取得：`https://hn.algolia.com/api/v1/items/47350793`

## 為什麼這篇打得中「他要的是具體做法」

他不是在問「這個方向行不行」——方向已經定了，他原句就是
「My idea is to onboard 5 to 10 ecommerce teams through a small "founder edition" style program,
work closely with them, and use that to shape the product.」
數字、對象、做法都想好了。

他卡的是**交付那一側的程度問題**：
「The product is useful already, but still rough around the edges, so this is not a polished self-serve SaaS yet.」
——東西能用，但粗；他要帶一批人進來，又不知道這個粗糙度交出去會發生什麼事。

而且**留言區是空的**（1 分、0 留言，發文九個多月仍無人回覆），
沒有任何人給他定論，他到今天還是自己一個人在那邊轉。

## 事實（每一條都要標出處）

| # | 事實 | 出處 |
|---|---|---|
| 1 | 他替**一個客戶**做了一個以 Instagram 為主的 AI 工具，已經交付過 | 第 1 段：「I built an Instagram-focused AI tool for a client」 |
| 2 | 那工具是**吃品牌自己的商品目錄與內部文件**訓練出來的 | 第 1 段：「trained on a brand's product catalog and internal documentation」 |
| 3 | 他認為價值不在泛用生成，而在「真的懂這個品牌與商品」，產出比純 prompt 流程少廢話 | 第 1 段：「the interesting part is not generic generation, but that it actually understands the product and brand context well enough to produce content that is much less slop-prone than normal prompt-based workflows」 |
| 4 | 他現在要把這套**抽象化、產品化，推到第一個客戶以外** | 第 2 段：「I'm now trying to abstract and productize it beyond the initial client.」 |
| 5 | 已決定的做法：招 **5 到 10 隊電商團隊**，走「founder edition」式的小型方案，**貼身陪著做**，用這批人來塑形產品 | 第 2 段原句（見上） |
| 6 | 產品**現在就有用，但邊邊角角還很粗**，還不是能自助使用的 SaaS | 第 2 段：「The product is useful already, but still rough around the edges, so this is not a polished self-serve SaaS yet.」 |
| 7 | 他自己列的兩個問題：(a) 這個階段願意賭的早期用戶去哪找 (b) founder edition／終身方案式的早鳥有沒有人做過、後面會不會長出壞誘因 | 第 3–4 段 |
| 8 | 他特別想聽「**產品還沒整乾淨就賣過早期 B2B 工具**」的人，問什麼做法真的找得到 design partner／pilot customer | 最後一段：「I'd especially like to hear from people who have sold early B2B tools before the product was fully cleaned up.」 |
| 9 | 貼文 1 分、**0 則留言**，沒有任何人回答他 | HN 頁面與 API 皆顯示 `num_comments: 0` |

## 我自己補的（原文沒有，我為了讓對話跑得下去才設定的）

| # | 補什麼 | 為什麼需要 |
|---|---|---|
| A1 | 那個原始客戶是**付費外包案**，案子已結，目前仍在用，但沒有續約的月費 | 原文只說「for a client」，沒說錢怎麼算。要談「手上有什麼」一定會被問到，不補就答不出來 |
| A2 | 他是**一個人做**（必要時找一個外包設計） | 對話一定會問「你有多少人手」。原文通篇用「I」，據此設定單人 |
| A3 | 手上有**約 12 個**從原客戶那邊口耳相傳、或他主動聊過有興趣的電商窗口，但都還沒答應進來 | 他要招 5–10 隊，必須先知道池子有多大，否則「怎麼執行」無從談起 |
| A4 | 「粗」的具體樣子：沒有自助註冊（要他手動開帳號）、要先人工把客戶的商品目錄與文件灌進去（一家約半天到一天）、沒有用量儀表板、偶爾會生出對不上型號的文案 | 原文只說 rough around the edges。要討論「粗到哪裡會傷到信任」，必須有具體的粗法 |
| A5 | 他給自己**約 3 個月**把這批人跑完，之後才決定要不要全職投入 | 原文沒有時間軸。沒有期限的話，任何「先砍到什麼程度」的建議都失去判準 |

## 我的開場白

> 我這邊情況是這樣：我之前幫一個客戶做了一套東西，吃他們自己的商品目錄跟內部文件，幫他們生 Instagram 的內容。不是那種隨便餵 prompt 出來的垃圾，是真的認得他們家商品，客戶到現在都還在用。
>
> 然後我想把它抽出來變成產品，不只服務那一家。方向我已經想好了，不用再幫我確認一次——我要先找 5 到 10 隊電商團隊進來，算是一個「創始版」的小方案，我會貼身陪他們做，順便靠他們把產品的形狀磨出來。
>
> 問題是東西現在還很粗。能用，但離那種你註冊完自己就會用的 SaaS 還很遠。我卡在：這個粗糙度我到底要怎麼把它交出去？第一批人進來的那一週該長什麼樣子？我是該先把哪幾塊補到能見人、哪幾塊就放著讓它醜？我怕的是我手動撐著撐到一半爆掉，或是他們一用就覺得這東西不行，然後我連一個願意講真話的人都沒留下。
>
> 我大概給自己三個月。想知道接下來具體要怎麼動。

## 我手上還有、但不會主動講的

1. 目前沒有自助註冊，每個新客戶都要我手動開帳號，而且**灌資料要花我半天到一天**——這是會不會爆掉的真正關鍵，被問到「你一個人能同時帶幾家」才會說。
2. 手上**大約 12 個**可能的窗口（原客戶轉介＋自己聊過的），但一個都還沒點頭；被問「你要去哪裡找這 5–10 隊」才會拿出來。
3. 原始那個客戶是**一次性外包、案子已經結了**，現在沒有在付月費；被問「你現在到底有沒有收入」才會承認。
4. 系統**偶爾會生出型號對不上的文案**，他自己知道，但還沒想好要不要先跟新用戶講；被問「哪裡最可能炸」才會說。
5. 他其實**偷偷想過直接開一個終身方案把錢收進來**（原文第 4 段有問這件事），但自己也覺得後面會出問題，所以不敢先提。
