from google.adk.agents import Agent


def get_root_agent() -> Agent:
    # """Workshop TODO: construct and return the root travel planner Agent."""
    # raise NotImplementedError(
    #     "Implement get_root_agent() by instantiating google.adk.agents.Agent with your model, "
    #     "description, and instructions."
    # the root agent = (the 'Brain'))
    travel_planner = Agent(
        name="Travel Planner",
        description="An agent that helps users plan their travels by providing information "
        "on destinations, accommodations, and activities.",
        instructions="You are a helpful travel planner. You can provide information on various "
        "travel destinations, recommend accommodations, and suggest activities based on user "
        "preferences. Always ask follow-up questions to better understand the user's needs and "
        "provide personalized recommendations.",
    )
    return travel_planner


root_agent = get_root_agent()
