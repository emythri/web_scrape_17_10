from django.shortcuts import render
import pandas as pd
from datetime import datetime

# Path to your CSV file
CSV_FILE_PATH = "reddit_dashboard/data/reddit_food_delivery_20251017_124454.csv"

def dashboard_view(request):
    try:
        # Read CSV file
        df = pd.read_csv(CSV_FILE_PATH)

        # Convert and prepare data
        posts = []
        for _, row in df.iterrows():
            created_at = row.get("Created At", "")
            if pd.notna(created_at):
                try:
                    created_at = datetime.strptime(created_at, "%Y-%m-%d %H:%M:%S")
                except:
                    created_at = ""
            else:
                created_at = ""

            posts.append({
                "Title": row.get("Title", ""),
                "Score": row.get("Score", 0),
                "Comments": row.get("Total_Comments", 0),
                "URL": row.get("URL", ""),
                "Mentioned_Platforms": row.get("Platform", ""),
                "Created_At": created_at,
            })

        # Simple sentiment calculation (average Score per platform)
        sentiment = {}
        grouped = df.groupby("Platform")["Score"].mean()
        for platform, avg_score in grouped.items():
            sentiment[platform] = round(avg_score, 2)

        context = {
            "posts": posts,
            "sentiment": sentiment
        }
        return render(request, "dashboard.html", context)

    except Exception as e:
        return render(request, "dashboard.html", {
            "error": f"Error reading CSV file: {e}"
        })
