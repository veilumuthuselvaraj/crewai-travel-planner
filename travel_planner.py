import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew


def main() -> None:
    # Load API keys from .env before initializing CrewAI
    load_dotenv()

    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError("OPENAI_API_KEY not found. Add it to your .env file.")

    city = input("Enter a city to visit: ").strip()
    if not city:
        print("Please enter a valid city name.")
        return

    travel_planner = Agent(
        role="City Travel Planner",
        goal="Recommend exactly three memorable places to visit in the requested city for a first-time traveler.",
        backstory=(
            "You are a seasoned local guide and itinerary writer who knows how to balance "
            "iconic landmarks, neighborhoods, and practical timing without overwhelming visitors."
        ),
        verbose=True,
    )

    visit_places_task = Task(
        description=(
            f"Suggest exactly 3 places to visit in {city}. "
            "Include a mix of sightseeing spots or cultural stops that fit a short trip."
        ),
        expected_output=(
            "A numbered list of exactly 3 places in the city. Each item must have: "
            "1) Place Name, 2) One-sentence summary of why to go, and "
            "3) Best time of day or suggested visit duration."
        ),
        agent=travel_planner,
    )

    crew = Crew(
        agents=[travel_planner],
        tasks=[visit_places_task],
        verbose=True,
    )

    result = crew.kickoff()

    print("\n=== Travel Recommendations ===")
    print(result)


if __name__ == "__main__":
    main()