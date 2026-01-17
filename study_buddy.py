from google.genai import Client
import os
from rich.console import Console
from rich.prompt import Prompt

console = Console()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    console.print("[bold red]Error: GEMINI_API_KEY not found.[/bold red]")
    console.print("Set your API key using:")
    console.print('setx GEMINI_API_KEY "your_api_key_here"')
    exit()

# Configure Gemini client
from google.genai import Client

# Initialize model (Gemini 1.5 Flash)
client = Client(api_key=api_key)

def ask_ai(prompt_text: str) -> str:
    """Send a prompt to the Gemini model and return the response text."""
    try:
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt_text
        )
        # Some responses may be in response.candidates[0].content.parts[0].text
        if hasattr(response, "text") and response.text:
            return response.text
        elif hasattr(response, "candidates") and response.candidates:
            return response.candidates[0].content.parts[0].text
        else:
            return "No response text found."
    except Exception as e:
        return f"Error: {e}"

def explain_topic():
    topic = Prompt.ask("\nEnter the topic you want explained")
    console.print("\n[bold cyan]Generating Explanation...[/bold cyan]\n")
    result = ask_ai(f"Explain the topic in simple terms: {topic}")
    console.print(result)

def summarize_text():
    text = Prompt.ask("\nPaste the text you want summarized")
    console.print("\n[bold cyan]Summarizing...[/bold cyan]\n")
    result = ask_ai(f"Summarize this text in simple points:\n{text}")
    console.print(result)

def generate_quiz():
    topic = Prompt.ask("\nEnter topic for quiz")
    console.print("\n[bold cyan]Creating Quiz Questions...[/bold cyan]\n")
    result = ask_ai(f"Generate 5 quiz questions with answers on the topic: {topic}")
    console.print(result)

def generate_flashcards():
    topic = Prompt.ask("\nEnter topic for flashcards")
    console.print("\n[bold cyan]Creating Flashcards...[/bold cyan]\n")
    result = ask_ai(f"Create 5 study flashcards with question and answer format on: {topic}")
    console.print(result)


def menu():
    while True:
        console.print("\n[bold green]AI Study Buddy - Gemini Version[/bold green]")
        console.print("1. Explain a Topic")
        console.print("2. Summarize Notes")
        console.print("3. Generate Quiz")
        console.print("4. Generate FLashcards")
        console.print("5. Exit")

        choice = Prompt.ask("\nEnter your choice")

        if choice == "1":
            explain_topic()
        elif choice == "2":
            summarize_text()
        elif choice == "3":
            generate_quiz()
        elif choice == "4":
            generate_flashcards()
        elif choice == "5":
            console.print("\nGoodbye! Happy Studying 😊")
            break
        else:
            console.print("[red]Invalid choice, try again.[/red]")

if __name__ == "__main__":
    menu()

