from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
import uvicorn
from recommender import get_recommendations, df

app = FastAPI(title="Entertainment News Recommender")

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🎬 Entertainment News Recommender</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #0f172a;
            --text-color: #f8fafc;
            --primary: #ec4899;
            --secondary: #8b5cf6;
            --card-bg: rgba(30, 41, 59, 0.7);
        }
        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg-color);
            color: var(--text-color);
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            min-height: 100vh;
            background-image: radial-gradient(circle at top right, #1e1b4b, #0f172a);
        }
        .container {
            max-width: 800px;
            width: 100%;
            padding: 2rem;
        }
        .header {
            text-align: center;
            margin-bottom: 3rem;
            animation: fadeInDown 0.8s ease-out;
        }
        h1 {
            font-size: 3rem;
            background: linear-gradient(to right, var(--primary), var(--secondary));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.5rem;
        }
        .subtitle {
            color: #94a3b8;
            font-size: 1.1rem;
        }
        .glass-panel {
            background: var(--card-bg);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 2rem;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
            margin-bottom: 2rem;
            animation: fadeInUp 0.8s ease-out;
        }
        .form-group {
            display: flex;
            flex-direction: column;
            gap: 1rem;
            margin-bottom: 1.5rem;
        }
        label {
            font-weight: 600;
            font-size: 1.1rem;
        }
        select {
            padding: 1rem;
            border-radius: 10px;
            border: 1px solid rgba(255,255,255,0.2);
            background: rgba(15, 23, 42, 0.8);
            color: white;
            font-size: 1rem;
            font-family: inherit;
            outline: none;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        select:focus {
            border-color: var(--secondary);
            box-shadow: 0 0 0 2px rgba(139, 92, 246, 0.3);
        }
        button {
            background: linear-gradient(45deg, var(--primary), var(--secondary));
            color: white;
            border: none;
            padding: 1rem 2rem;
            border-radius: 10px;
            font-size: 1.1rem;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
            width: 100%;
        }
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 20px -10px var(--secondary);
        }
        .recommendations {
            display: grid;
            gap: 1rem;
        }
        .rec-card {
            background: rgba(255, 255, 255, 0.03);
            border-left: 4px solid var(--primary);
            padding: 1.5rem;
            border-radius: 12px;
            transition: transform 0.3s ease, background 0.3s ease;
            animation: fadeIn 0.5s ease-out backwards;
        }
        .rec-card:hover {
            transform: translateX(10px);
            background: rgba(255, 255, 255, 0.08);
        }
        .category-badge {
            background: rgba(236, 72, 153, 0.2);
            color: #f472b6;
            padding: 0.25rem 0.75rem;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 600;
            display: inline-block;
            margin-bottom: 0.5rem;
        }
        .rec-title {
            font-size: 1.25rem;
            font-weight: 600;
            margin: 0.5rem 0;
        }
        .rec-score {
            color: #cbd5e1;
            font-size: 0.9rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }
        @keyframes fadeInDown {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎬 Entertainment News</h1>
            <div class="subtitle">Personalized picks just for you</div>
        </div>

        <div class="glass-panel">
            <form id="rec-form" action="/recommend" method="get">
                <div class="form-group">
                    <label for="user_id">👤 Select User ID</label>
                    <select name="user_id" id="user_id">
                        {user_options}
                    </select>
                </div>
                <button type="submit">🚀 Get Recommendations</button>
            </form>
        </div>

        <div id="results" class="recommendations">
            {recommendations_html}
        </div>
    </div>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def root(user_id: int = None):
    users = sorted(df['user_id'].unique()) if not df.empty else []
    
    # Generate User Options
    user_options = ""
    for u in users:
        selected = "selected" if user_id == u else ""
        user_options += f'<option value="{u}" {selected}>User {u}</option>'

    # Generate Recommendations if user_id is provided
    recommendations_html = ""
    if user_id is not None:
        recs = get_recommendations(user_id)
        if recs:
            delay = 0.1
            for rec in recs:
                recommendations_html += f'''
                <div class="rec-card" style="animation-delay: {delay}s">
                    <div class="category-badge">{rec['category']}</div>
                    <div class="rec-title">News ID: {rec['news_id']}</div>
                    <div class="rec-score">⭐ Predicted Interest Score: <b>{rec['rating']}</b></div>
                </div>
                '''
                delay += 0.1
        else:
            recommendations_html = "<div style='text-align:center; padding: 2rem; color: #94a3b8;'>No recommendations found for this user.</div>"
    else:
        recommendations_html = "<div style='text-align:center; padding: 2rem; color: #94a3b8;'>Select a user and click 'Get Recommendations' to see your personalized picks.</div>"

    html_content = HTML_TEMPLATE.replace("{user_options}", user_options)
    html_content = html_content.replace("{recommendations_html}", recommendations_html)
    return html_content

@app.get("/recommend", response_class=HTMLResponse)
async def recommend(user_id: int):
    return await root(user_id)

@app.get("/api/recommendations/{user_id}")
async def api_recommendations(user_id: int):
    recs = get_recommendations(user_id)
    return {"user_id": user_id, "recommendations": recs}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)