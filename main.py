
from sql_lite_db import create_table, save_report 
from news import fetch_news
from agents import (
    market_scout_agent,
    sector_impact_agent,
    stock_impact_agent,
    aggregator_agent
)
create_table()
articles = fetch_news()
results = []

for article in articles[:2]:
    news = article["title"]
    print("News:", news)

    event = market_scout_agent(news)
    print("Market Scout:", event)

    sectors = sector_impact_agent(event)
    print("Sector Impact:", sectors)

    stocks = stock_impact_agent(sectors)
    print("Stock Impact:", stocks)

    results.append(stocks)
    print("-" * 50)

final_report = aggregator_agent(results)

                                                             
print(final_report)
save_report(final_report)

print("Report saved successfully!")