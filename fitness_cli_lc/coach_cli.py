import sys
import argparse
from datetime import datetime
from pathlib import Path
from rich import print as rprint
from .logger import log_message
from .workout_generator import generate_workout_generator
from .chat_agent import LangchainCoach
from .config import *


WORKOUT_DIR = Path("workouts")
WORKOUT_DIR.mkdir(parents=True, exist_ok=True)

def prompt(label:str, default:str="") -> str:
    try:
        val = input(f"{label}{f'[{default}]' if default else ''} :").strip()
    except (EOFError, KeyboardInterrupt):
        print("\nKeluar")
    return val or default

def do_make_workout_interactive():
    rprint("\n[bold]=== Buat Perencanaan Latihan===[/bold]")
    name = prompt("Name","Bayuzen")
    level= prompt("level (beginner/intermerdiate/advanced)","beginner")
    goal = prompt("Goal (menurunkan berat badan/hidup sehat/memperbesar otot/fomo)","menurunkan berat badan")
    duration = prompt("Durasi (menit)","15")
    equipment = prompt("Peralatan (bodyweight/treatmell/barbel)","bodyweight")
    
    plan = generate_workout_generator(name, level, goal, duration,equipment)
    rprint("\n[bold]=== Rencana Latihan ===[/bold]")
    print(plan)
    rprint("\n[bold]======================[/bold]")

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    out = WORKOUT_DIR/f"{name.replace(" ","_")}_{ts}.txt"
    out.write_text(plan, encoding="utf-8")
    log_message(f"Workout saved to {out}")
    rprint(f"Tersimpan ke : [green]{out.resolve()}[/green]")

def chat_interactive():
    rprint("\n[bold]=== Chat dengan coach ===[/bold]")
    print("Ketik 'exit' untuk mengakhiri chat.")
    model = get_model()
    api_key = get_api_key_groq()
    coach = LangchainCoach(model_name=model, api_key=api_key)

    while True:
        try:
            u = input("User: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        
        if u.lower() in ["exit","quit"]:
            break

        answer =  coach.reply(u)
        print(f"Coach: {answer}")

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Command Chat for CLI")
    p.add_argument("--mode", choices=["menu","generate","chat"], default="menu")
    p.add_argument("--name",default="bayuzen")
    p.add_argument("--level",default="beginner")
    p.add_argument("--goal",default="menurunkan berat badan")
    p.add_argument("--duration",default="15")
    p.add_argument("--equipment",default="bodyweight")
    p.add_argument("--say", default=None, help="Pesan sekali jalan.")
    # p.add_argument("--model",default=None, help="override model name")
    return p

def main_argv(argv=None):
    argv = argv or sys.argv[1:]
    args = build_parser().parse_args(argv)

    if args.mode =="menu":
        rprint("[bold]=== Fitness CLI ====[/bold]")
        print("1. buat perencanaan latihan")
        print("2. chat dengan coach")
        print("3. keluar")

        while True:
            c = prompt("Pilih menu","1")
            if c=="1":
                do_make_workout_interactive()
            elif c=="2":
                chat_interactive()
            elif c=="3":
                print("Say again!")
                break
            else:
                print("Mohon maaf pilihan tidak ada hanya tersedia 1/2/3")
    elif args.mode == "generate":
        plan = generate_workout_generator(args.name, args.level, args.goal, args.duration, args.equipment)
        print(plan)
    elif args.mode == "chat":
        model = get_model()
        api_key = get_api_key_groq()
        coach = LangchainCoach(model_name=model, api_key=api_key)

        if args.say:
            print(f"Coach: {coach.reply(args.say)}")
        else:
            chat_interactive()

if __name__=="__main__":
    main_argv()

