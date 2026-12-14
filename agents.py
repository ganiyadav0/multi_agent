from llm import prompt_json


def market_scout_agent(news):
    instruction = f"""
    You are a financial news analyst.

    Analyze this news: {news}

    Return JSON with these keys:
    - event
    - category
    - industries (list)
    """
    return prompt_json(instruction)


def sector_impact_agent(event):
    instruction = f"""
    You are a financial sector analyst.

    Analyze this event: {event}

    Return JSON with these keys:
    - affected_sectors (list)
    - impact
    - reason
    """
    return prompt_json(instruction)


def stock_impact_agent(sectors):
    instruction = f"""
    You are a stock market analyst.

    Analyze these sectors: {sectors}

    Return JSON with these keys:
    - affected_companies (list)
    - impact
    - reason

    Do not invent stock prices or guarantee returns.
    """
    return prompt_json(instruction)


def aggregator_agent(results):
    instruction = f"""
    You are a senior financial analyst.

    Combine these analyses: {results}

    Return JSON with these keys:
    - market_summary
    - opportunities (list)
    - risks (list)
    - uncertainties (list)
    """
    return prompt_json(instruction)