from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

def analyze_platform_sentiments(posts):
    analyzer = SentimentIntensityAnalyzer()
    platforms = ["Zomato", "Swiggy", "UberEats", "DoorDash", "Grubhub"]
    sentiment_scores = {p: [] for p in platforms}

    for post in posts:
        title = post.get("Title", "")
        score = analyzer.polarity_scores(title)["compound"]
        for platform in platforms:
            if platform.lower() in title.lower():
                sentiment_scores[platform].append(score)

    avg_sentiments = {
        platform: round(sum(scores)/len(scores), 2) if scores else 0
        for platform, scores in sentiment_scores.items()
    }
    return avg_sentiments
