# PowerShell & Terminal Shortcuts

Keyboard shortcuts and command aliases for working faster in PowerShell and the terminal.

---

## Table of Contents

1. [Ways to Open a Terminal](#1-ways-to-open-a-terminal)
2. [Basic Editing and Navigation Shortcuts](#2-basic-editing-and-navigation-shortcuts)
3. [History Shortcuts](#3-history-shortcuts)
4. [Windows Terminal Shortcuts](#4-windows-terminal-shortcuts)
5. [VS Code Terminal Shortcuts](#5-vs-code-terminal-shortcuts)
6. [Linux / macOS (Bash) Shortcuts](#6-linux--macos-bash-shortcuts)
7. [Common Commands and Aliases](#7-common-commands-and-aliases)
8. [Useful Commands for Python](#8-useful-commands-for-python)

---

## 1. Ways to Open a Terminal

| Method | Action |
|--------|--------|
| `Win + X` then `I` | Opens Windows Terminal (Windows 11) |
| `Win + R` → `powershell` → Enter | Opens PowerShell |
| `Win + R` → `cmd` → Enter | Opens Command Prompt |
| Type `powershell` in the File Explorer address bar + Enter | Opens PowerShell in that folder |
| `Shift + Right Click` inside a folder | "Open PowerShell window here" option |

---

## 2. Basic Editing and Navigation Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + C` | Stops the running command (copies if text is selected) |
| `Ctrl + L` | Clears the screen |
| `Tab` | Auto-completes file / folder / command names |
| `Shift + Tab` | Auto-completes backwards |
| `Ctrl + Space` | Shows a menu of all completion options |
| `Home` / `End` | Jump to start / end of the line |
| `Ctrl + Left` / `Ctrl + Right` | Move one word back / forward |
| `Ctrl + Backspace` | Delete the previous word |
| `Ctrl + Delete` | Delete the next word |
| `Esc` | Clears the entire current line |
| `Ctrl + A` | Selects the whole line (in PowerShell) |
| `Ctrl + Z` | Undo (in PowerShell) |

---

## 3. History Shortcuts

| Shortcut | Action |
|----------|--------|
| `Up` / `Down` arrow | Browse previous / next commands |
| `Ctrl + R` | Search history backwards (keep typing to narrow matches) |
| `Ctrl + S` | Search history forwards |
| `F7` | Shows a popup list of command history |
| `F8` | Finds the previous command starting with what you've typed |
| `Get-History` | Lists all commands from this session |

---

## 4. Windows Terminal Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + Shift + T` | New tab |
| `Ctrl + Shift + W` | Close current tab / pane |
| `Ctrl + Tab` | Go to next tab |
| `Ctrl + Shift + Tab` | Go to previous tab |
| `Ctrl + Alt + 1..9` | Jump to the tab by number |
| `Alt + Shift + +` | Split pane vertically |
| `Alt + Shift + -` | Split pane horizontally |
| `Alt + Arrow keys` | Move between panes |
| `Ctrl + Shift + C` | Copy |
| `Ctrl + Shift + V` | Paste |
| `Ctrl + Shift + F` | Search terminal output |
| `Ctrl + Shift + P` | Command Palette |
| `Ctrl + +` / `Ctrl + -` | Zoom font in / out |
| `Ctrl + ,` | Open settings |
| `F11` | Full screen |

---

## 5. VS Code Terminal Shortcuts

| Shortcut | Action |
|----------|--------|
| ``Ctrl + ` `` | Show / hide terminal |
| ``Ctrl + Shift + ` `` | New terminal |
| `Ctrl + Shift + 5` | Split terminal |
| `Ctrl + PageUp` / `Ctrl + PageDown` | Switch between terminals |

---

## 6. Linux / macOS (Bash) Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl + A` | Jump to start of line |
| `Ctrl + E` | Jump to end of line |
| `Ctrl + U` | Delete from cursor to start of line |
| `Ctrl + K` | Delete from cursor to end of line |
| `Ctrl + W` | Delete the previous word |
| `Ctrl + R` | Search history |
| `Ctrl + D` | Close the terminal / shell |
| `Ctrl + Z` | Suspend the process in the background |
| `!!` | Re-run the previous command |
| `sudo !!` | Re-run the previous command with sudo |

---

## 7. Common Commands and Aliases

PowerShell has short aliases for many commands, which feel similar to Linux.

| Full Command | Alias | Purpose |
|--------------|-------|---------|
| `Get-ChildItem` | `ls`, `dir`, `gci` | List files / folders |
| `Set-Location` | `cd`, `sl` | Change folder |
| `Get-Location` | `pwd`, `gl` | Show current folder |
| `Get-Content` | `cat`, `gc`, `type` | View file contents |
| `Clear-Host` | `cls`, `clear` | Clear the screen |
| `Copy-Item` | `cp`, `copy` | Copy |
| `Move-Item` | `mv`, `move` | Move / rename |
| `Remove-Item` | `rm`, `del` | Delete |
| `New-Item` | `ni` | Create a new file / folder |
| `Write-Output` | `echo` | Print text |
| `Get-Process` | `ps`, `gps` | View running processes |
| `Stop-Process` | `kill`, `spps` | Stop a process |
| `Select-String` | `sls` | Search text (like grep) |
| `Get-History` | `h`, `history` | Command history |

### Useful Extra Commands

```powershell
mkdir myfolder                 # Create a new folder
New-Item test.txt              # Create a new file
cd ..                          # Go up one folder
cd ~                           # Go to the home folder
ls -Force                      # List including hidden files
Get-Help Get-ChildItem         # Help for a command
Get-Command *process*          # Search for commands
explorer .                     # Open current folder in File Explorer
code .                         # Open current folder in VS Code
```

---

## 8. Useful Commands for Python

```powershell
python --version                       # Check Python version
pip install requests                   # Install a library
pip list                               # List installed libraries
pip freeze > requirements.txt          # Create a requirements file
pip install -r requirements.txt        # Install from requirements
python -m venv venv                    # Create a virtual environment
.\venv\Scripts\Activate.ps1            # Activate venv (PowerShell)
deactivate                             # Exit the virtual environment
python script.py                       # Run a script
```

> Tip: If `Activate.ps1` gives an execution policy error, run:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
