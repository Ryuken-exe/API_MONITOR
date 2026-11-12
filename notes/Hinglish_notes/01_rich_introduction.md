Python Rich Library – Hinglish Notes
1. Introduction

Rich ek Python library hai jo terminal output ko beautiful aur readable banati hai.

Normal Python print() se hum simple text print karte hain, lekin Rich se hum:

    Colorful text print kar sakte hain.
    Beautiful tables bana sakte hain.
    Progress bars dikha sakte hain.
    Code syntax highlight kar sakte hain.
    Errors ko readable format mein show kar sakte hain.

2. Installation

Terminal mein command run karo:
bash

pip install rich

Installation check:
bash

python -m rich

3. Basic Print
python

from rich import print

print("Hello World")

print("[red]Hello Red[/red]")
print("[green]Success![/green]")
print("[bold blue]Welcome to Python Rich[/bold blue]")

Explanation

    [red] = Red color
    [green] = Green color
    [bold] = Bold text
    [/red] = Red styling close karna

4. Console Class

Console class Rich library ka important component hai.
python

from rich.console import Console

console = Console()

console.print("Hello Developer!")
console.print("[bold green]Program Started[/bold green]")
console.print("[yellow]Loading...[/yellow]")

Important Methods
Method	Use
print()	Output display
log()	Time ke saath logging
input()	Styled user input
rule()	Horizontal line
clear()	Terminal clear
5. Practice

    Red color mein apna naam print karo.
    Green color mein Success message print karo.
    Blue bold heading banao.
    Console class use karke 5 messages print karo.

Remember: Rich ka main purpose terminal output ko attractive aur readable banana hai.