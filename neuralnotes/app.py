import typer
from neuralnotes.memory import Memory
from neuralnotes.llm import summarize_note

app = typer.Typer()
memory = Memory()

@app.command()
def add(note: str):
    summary = summarize_note(note)
    memory.save(note, summary)
    typer.echo(f"🧠 Note saved. Summary: {summary}")

@app.command()
def list():
    notes = memory.load_all()
    for i, (note, summary) in enumerate(notes, 1):
        typer.echo(f"{i}. {summary}")
