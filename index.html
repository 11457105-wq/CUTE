<!DOCTYPE html>
<html lang="zh-Hant">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI 華語備課系統 | AI-Powered Chinese Teaching Toolkit</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@300;400;500;700&family=Orbitron:wght@500;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-primary: #0a0e17;
            --bg-secondary: #111827;
            --bg-card: #1a2332;
            --bg-card-hover: #243044;
            --accent: #00d4ff;
            --accent-secondary: #7c3aed;
            --accent-glow: rgba(0, 212, 255, 0.3);
            --text-primary: #e2e8f0;
            --text-secondary: #94a3b8;
            --text-muted: #64748b;
            --border: #1e293b;
            --success: #10b981;
            --warning: #f59e0b;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Noto Sans TC', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            min-height: 100vh;
            line-height: 1.6;
            background-image: 
                radial-gradient(ellipse at 20% 20%, rgba(0, 212, 255, 0.08) 0%, transparent 50%),
                radial-gradient(ellipse at 80% 80%, rgba(124, 58, 237, 0.08) 0%, transparent 50%),
                radial-gradient(ellipse at 50% 50%, rgba(16, 185, 129, 0.03) 0%, transparent 70%);
        }

        .header {
            padding: 2rem 1.5rem 1rem;
            text-align: center;
            position: relative;
            overflow: hidden;
        }

        .header::before {
            content: '';
            position: absolute;
            top: 0;
            left: 50%;
            transform: translateX(-50%);
            width: 600px;
            height: 300px;
            background: radial-gradient(ellipse, var(--accent-glow) 0%, transparent 70%);
            pointer-events: none;
        }

        .logo {
            font-family: 'Orbitron', sans-serif;
            font-size: 0.85rem;
            letter-spacing: 0.3em;
            color: var(--accent);
            margin-bottom: 0.75rem;
            text-transform: uppercase;
            position: relative;
        }

        .title {
            font-size: 2.2rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, #e2e8f0 0%, #00d4ff 50%, #7c3aed 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            position: relative;
        }

        .subtitle {
            color: var(--text-secondary);
            font-size: 1rem;
            font-weight: 300;
            max-width: 600px;
            margin: 0 auto;
        }

        .tabs {
            display: flex;
            justify-content: center;
            gap: 0.5rem;
            padding: 1.5rem 1rem 0.5rem;
            flex-wrap: wrap;
        }

        .tab {
            padding: 0.5rem 1.25rem;
            border-radius: 999px;
            background: var(--bg-secondary);
            border: 1px solid var(--border);
            color: var(--text-secondary);
            font-size: 0.9rem;
            cursor: pointer;
            transition: all 0.25s ease;
        }

        .tab:hover, .tab.active {
            background: linear-gradient(135deg, rgba(0, 212, 255, 0.15), rgba(124, 58, 237, 0.15));
            border-color: var(--accent);
            color: var(--accent);
        }

        .container {
            max-width: 1100px;
            margin: 0 auto;
            padding: 1.5rem 1.25rem 3rem;
        }

        .section-title {
            font-size: 1.1rem;
            font-weight: 500;
            color: var(--text-secondary);
            margin: 2rem 0 1rem;
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }

        .section-title::before {
            content: '';
            width: 4px;
            height: 1.1rem;
            background: linear-gradient(180deg, var(--accent), var(--accent-secondary));
            border-radius: 2px;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 1.25rem;
        }

        .card {
            background: var(--bg-card);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 1.5rem;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            min-height: 200px;
        }

        .card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, var(--accent), var(--accent-secondary));
            opacity: 0;
            transition: opacity 0.3s ease;
        }

        .card:hover {
            background: var(--bg-card-hover);
            border-color: rgba(0, 212, 255, 0.3);
            transform: translateY(-4px);
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.4), 0 0 30px var(--accent-glow);
        }

        .card:hover::before {
            opacity: 1;
        }

        .card-badge {
            position: absolute;
            top: 1rem;
            right: 1rem;
            font-size: 0.7rem;
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
            font-weight: 500;
            letter-spacing: 0.03em;
        }

        .badge-basic {
            background: rgba(0, 212, 255, 0.15);
            color: var(--accent);
            border: 1px solid rgba(0, 212, 255, 0.3);
        }

        .badge-advanced {
            background: rgba(124, 58, 237, 0.2);
            color: #a78bfa;
            border: 1px solid rgba(124, 58, 237, 0.4);
        }

        .card-icon {
            width: 42px;
            height: 42px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.4rem;
            margin-bottom: 1rem;
            background: linear-gradient(135deg, rgba(0, 212, 255, 0.15), rgba(124, 58, 237, 0.15));
            border: 1px solid rgba(0, 212, 255, 0.2);
        }

        .card-title {
            font-size: 1.15rem;
            font-weight: 600;
            margin-bottom: 0.5rem;
            color: var(--text-primary);
        }

        .card-desc {
            font-size: 0.875rem;
            color: var(--text-secondary);
            flex-grow: 1;
            margin-bottom: 1.25rem;
        }

        .card-link {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            color: var(--accent);
            font-size: 0.9rem;
            font-weight: 500;
            text-decoration: none;
            transition: gap 0.2s ease;
        }

        .card-link:hover {
            gap: 0.7rem;
        }

        .card-link::after {
            content: '→';
            font-size: 1.1rem;
        }

        .card.disabled {
            opacity: 0.55;
            pointer-events: none;
        }

        .card.disabled .card-link {
            color: var(--text-muted);
        }

        .footer {
            text-align: center;
            padding: 2rem 1rem 3rem;
            color: var(--text-muted);
            font-size: 0.85rem;
            border-top: 1px solid var(--border);
            margin-top: 2rem;
        }

        @media (max-width: 600px) {
            .title {
                font-size: 1.7rem;
            }
            .grid {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>
<body>
    <header class="header">
        <div class="logo">AI Teaching Toolkit</div>
        <h1 class="title">AI 華語備課系統</h1>
        <p class="subtitle">專為華語教師設計的 AI 輔助備課工具集<br>減少備課負擔 · 提升教學品質 · 解決真實痛點</p>
    </header>

    <div class="tabs">
        <div class="tab active" onclick="filterCards('all')">全部工具</div>
        <div class="tab" onclick="filterCards('basic')">基礎必備</div>
        <div class="tab" onclick="filterCards('advanced')">進階自創</div>
    </div>

    <main class="container">
        <h2 class="section-title" id="basic-section">基礎必備工具</h2>
        <div class="grid" id="basic-grid">
            <div class="card" data-category="basic">
                <span class="card-badge badge-basic">基礎 01</span>
                <div class="card-icon">📝</div>
                <h3 class="card-title">生詞簡報提示詞生成器</h3>
                <p class="card-desc">輸入生詞與目標等級，自動產生適合製作簡報的優化提示詞，可直接貼給 AI 使用。</p>
                <a href="#" class="card-link">開啟工具</a>
            </div>

            <div class="card" data-category="basic">
                <span class="card-badge badge-basic">基礎 02</span>
                <div class="card-icon">📘</div>
                <h3 class="card-title">語法點簡報提示詞生成器</h3>
                <p class="card-desc">針對特定語法點，產生結構完整的簡報製作提示詞，包含例句、對比與練習建議。</p>
                <a href="#" class="card-link">開啟工具</a>
            </div>

            <div class="card" data-category="basic">
                <span class="card-badge badge-basic">基礎 03</span>
                <div class="card-icon">🎨</div>
                <h3 class="card-title">生詞示意圖／影片提示詞</h3>
                <p class="card-desc">為生詞產生適合 AI 繪圖或影片生成工具的提示詞，幫助視覺化教學。</p>
                <a href="#" class="card-link">開啟工具</a>
            </div>

            <div class="card" data-category="basic">
                <span class="card-badge badge-basic">基礎 04</span>
                <div class="card-icon">📊</div>
                <h3 class="card-title">教材等級比對工具</h3>
                <p class="card-desc">快速查詢詞彙／語法點對應的 TBCL 或 TOCFL 等級，並提供官方資源連結。</p>
                <a href="#" class="card-link">開啟工具</a>
            </div>

            <div class="card" data-category="basic">
                <span class="card-badge badge-basic">基礎 05</span>
                <div class="card-icon">🔀</div>
                <h3 class="card-title">Information Gap 工作單生成器</h3>
                <p class="card-desc">根據主題與等級，自動產生資訊差活動工作單，促進真實溝通。</p>
                <a href="#" class="card-link">開啟工具</a>
            </div>
        </div>

        <h2 class="section-title" id="advanced-section">進階自創工具</h2>
        <div class="grid" id="advanced-grid">
            <div class="card" data-category="advanced">
                <span class="card-badge badge-advanced">自創 A</span>
                <div class="card-icon">🔗</div>
                <h3 class="card-title">關係子句練習生成器</h3>
                <p class="card-desc">針對 L2 學習者關係子句（的字結構）常見錯誤，自動產生分級練習與診斷題。</p>
                <a href="#" class="card-link">開啟工具</a>
            </div>

            <div class="card" data-category="advanced">
                <span class="card-badge badge-advanced">自創 B</span>
                <div class="card-icon">✨</div>
                <h3 class="card-title">「了」字用法診斷與練習</h3>
                <p class="card-desc">診斷學習者「了」的常見偏誤，並自動產生針對性練習與清楚解釋。</p>
                <a href="#" class="card-link">開啟工具</a>
            </div>

            <div class="card disabled" data-category="advanced">
                <span class="card-badge badge-advanced">自創 C</span>
                <div class="card-icon">🚀</div>
                <h3 class="card-title">更多工具開發中</h3>
                <p class="card-desc">之後可再擴充其他痛點工具（例如：漢字部件教學、聽力資訊差等）。</p>
                <span class="card-link">即將推出</span>
            </div>
        </div>
    </main>

    <footer class="footer">
        <p>AI 華語備課系統 · 專為華語教師打造</p>
        <p style="margin-top: 0.5rem; font-size: 0.8rem;">本系統整合 AI 提示詞工程與華語教學專業知識<br>部署於 GitHub Pages + Streamlit Cloud</p>
    </footer>

    <script>
        function filterCards(category) {
            document.querySelectorAll('.tab').forEach(tab => tab.classList.remove('active'));
            event.target.classList.add('active');

            const cards = document.querySelectorAll('.card');
            const basicSection = document.getElementById('basic-section');
            const advancedSection = document.getElementById('advanced-section');

            cards.forEach(card => {
                if (category === 'all' || card.dataset.category === category) {
                    card.style.display = 'flex';
                } else {
                    card.style.display = 'none';
                }
            });

            if (category === 'all') {
                basicSection.style.display = 'flex';
                advancedSection.style.display = 'flex';
            } else if (category === 'basic') {
                basicSection.style.display = 'flex';
                advancedSection.style.display = 'none';
            } else {
                basicSection.style.display = 'none';
                advancedSection.style.display = 'flex';
            }
        }
    </script>
</body>
</html>
