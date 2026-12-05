#!/usr/bin/env -S uv run --quiet
"""A small window to run one solution on the examples, the real input or your own input.

Pick a solution (the list is re-read every time it opens, newest file first), choose what to
run it on (for "Custom", paste the input in the box), and press Run (or Cmd+R / Ctrl+R).
Submit only applies to the real input.
"""

import contextlib
import io
import queue
import subprocess
import threading
import time
import tkinter
import tkinter.ttk

import aocd
import runner

# The run happens in a background thread; it sends text (or None when done) to the window
messages: queue.Queue[str | None] = queue.Queue()


def solutions() -> list[str]:
    """All solution files, most recently modified first."""
    paths = runner.SOLUTIONS.glob("*/day_*_part_*.*")
    newest_first = sorted(paths, key=lambda p: p.stat().st_mtime, reverse=True)
    return [str(p.relative_to(runner.ROOT)) for p in newest_first]


def run(relative_path: str, source: str, custom: str, send: bool) -> None:
    path = runner.ROOT / relative_path
    puzzle = aocd.models.Puzzle(int(path.parent.name), int(path.stem[4:6]))
    runner.BUILD.mkdir(exist_ok=True)
    cmd = runner.command(path)

    if source == "examples":
        inputs = [example.input_data for example in puzzle.examples]
    elif source == "custom":
        inputs = [custom.rstrip("\n")]  # like aocd's inputs: no trailing newline
    else:
        inputs = [puzzle.input_data]
    answer, ok = "", False
    for data in inputs:
        if source != "input":  # the real input is too long to show
            messages.put(f"{data}\n{'-' * 40}\n")
        start = time.perf_counter()
        proc = subprocess.Popen(
            cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
        )
        assert proc.stdin and proc.stdout and proc.stderr
        proc.stdin.write(data)
        proc.stdin.close()
        for line in proc.stdout:  # shown live, while the solution runs
            messages.put(line)
            answer = line.strip() or answer
        messages.put(proc.stderr.read())
        ok = proc.wait() == 0
        messages.put(f"{'-' * 40}\n({time.perf_counter() - start:.2f}s)\n\n")

    if send and source == "input" and ok and answer:
        reply = io.StringIO()
        with contextlib.redirect_stdout(reply):
            aocd.submit(answer, part="ab"[int(path.stem[-1]) - 1], day=puzzle.day, year=puzzle.year)
        messages.put(f"submitted {answer}:\n{reply.getvalue()}\n")


def run_in_background(relative_path: str, source: str, custom: str, send: bool) -> None:
    try:
        run(relative_path, source, custom, send)
    except subprocess.CalledProcessError:
        messages.put("compilation failed: the compiler's errors are in the terminal\n")
    except Exception as error:  # show any other problem in the window, e.g. a locked puzzle
        messages.put(f"error: {error!r}\n")
    messages.put(None)


window = tkinter.Tk()
window.title("debug")

top = tkinter.ttk.Frame(window, padding=8)
top.pack(fill="x")
picker = tkinter.ttk.Combobox(
    top, width=40, postcommand=lambda: picker.configure(values=solutions())
)
picker.set((solutions() or [""])[0])
picker.pack(side="left", fill="x", expand=True)
source = tkinter.StringVar(value="examples")
for label, value in [("Examples", "examples"), ("Input", "input"), ("Custom", "custom")]:
    tkinter.ttk.Radiobutton(top, text=label, variable=source, value=value).pack(side="left", padx=4)
send = tkinter.BooleanVar(value=False)
tkinter.ttk.Checkbutton(top, text="Submit", variable=send).pack(side="left", padx=4)
button = tkinter.ttk.Button(top, text="Run")
button.pack(side="left")

custom_frame = tkinter.ttk.LabelFrame(window, text="Custom input (paste here)", padding=4)
custom_frame.pack(fill="x", padx=8)
custom = tkinter.Text(custom_frame, width=90, height=8, font=("Menlo", 12))
custom.pack(fill="x")

text = tkinter.Text(window, width=90, height=30, font=("Menlo", 12))
text.pack(fill="both", expand=True, padx=8, pady=8)


def start(_event: object = None) -> None:
    if button.instate(["disabled"]):  # already running
        return
    text.delete("1.0", "end")
    button.state(["disabled"])
    args = (picker.get(), source.get(), custom.get("1.0", "end"), send.get())
    threading.Thread(target=run_in_background, args=args, daemon=True).start()


def show_messages() -> None:
    while not messages.empty():
        message = messages.get()
        if message is None:
            button.state(["!disabled"])
        else:
            text.insert("end", message)
            text.see("end")
    window.after(50, show_messages)


button.configure(command=start)
window.bind("<Command-r>", start)
window.bind("<Control-r>", start)
show_messages()
window.mainloop()
