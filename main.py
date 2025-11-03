from tkinter import *
from tkinter import messagebox, simpledialog, ttk
import math
import os
import json
from datetime import datetime, timedelta
from collections import defaultdict
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None
is_paused = False
paused_time = 0
current_task = "No task set"
session_history = []
task_queue = []  # List of tasks with priorities
daily_goal = 8  # Default: 8 sessions per day
weekly_goal = 40  # Default: 40 sessions per week
achievements = []  # List of unlocked achievements

# ---------------------------- SOUND NOTIFICATION ------------------------------- #
def play_sound():
    """Play longer, more noticeable notification sound"""
    try:
        # Try to use system sound on macOS
        if os.name == 'posix':
            try:
                # Use Sosumi sound - classic Mac sound, clear and strong!
                sosumi_sound = '/System/Library/Sounds/Sosumi.aiff'

                if os.path.exists(sosumi_sound):
                    # Play Sosumi sound
                    os.system(f'afplay {sosumi_sound} &')
                else:
                    # Fallback sounds if Sosumi not found
                    sounds = [
                        '/System/Library/Sounds/Glass.aiff',
                        '/System/Library/Sounds/Ping.aiff'
                    ]
                    for sound in sounds:
                        if os.path.exists(sound):
                            os.system(f'afplay {sound} &')
                            break

            except:
                # Fallback to bell
                for _ in range(10):
                    window.bell()

        # Try to use system sound on Windows
        elif os.name == 'nt':
            try:
                import winsound
                # Play Windows notification sound multiple times
                for _ in range(3):
                    winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
                    import time
                    time.sleep(0.5)
            except:
                # Fallback to bell
                for _ in range(10):
                    window.bell()
    except:
        # Final fallback
        for _ in range(10):
            window.bell()

# ---------------------------- MACOS SYSTEM NOTIFICATION ------------------------------- #
def show_macos_dialog(title, message):
    """Show macOS dialog that appears above all apps"""
    if os.name == 'posix':  # macOS/Linux
        try:
            # Use osascript to show native macOS dialog (blocks until dismissed)
            script = f'''display dialog "{message}" with title "{title}" buttons {{"OK"}} default button "OK" with icon caution'''
            os.system(f"osascript -e '{script}'")
        except:
            pass

# ---------------------------- NOTIFICATION POPUP ------------------------------- #
def show_notification(session_type):
    """Show a notification that appears above all apps"""

    # Set message based on session type
    if session_type == "work":
        title = "🎉 Pomodoro - Break Time!"
        message = "Great work! Time for a break! 🎉"
    elif session_type == "short_break":
        title = "💪 Pomodoro - Break Over!"
        message = "Short break is over. Ready to work? 💪"
    elif session_type == "long_break":
        title = "🏆 Pomodoro - Long Break Over!"
        message = "Long break finished. Great job today! 🏆"

    # On macOS, show native dialog that appears above everything
    if os.name == 'posix':
        show_macos_dialog(title, message)
    else:
        # Fallback for other systems: use messagebox
        messagebox.showinfo(title, message)

    # Bring main window back to front
    window.lift()
    window.attributes('-topmost', True)
    window.focus_force()

# ---------------------------- RESET DATA ------------------------------- #
def reset_all_data():
    """Reset all data and start fresh"""
    global session_history, task_queue, achievements, current_task

    confirm = messagebox.askyesno(
        "⚠️ Reset All Data",
        "Are you sure you want to delete ALL data?\n\n"
        "This will delete:\n"
        "- All session history\n"
        "- All tasks in queue\n"
        "- All achievements\n"
        "- Current task\n\n"
        "This action cannot be undone!"
    )

    if confirm:
        # Reset everything
        session_history = []
        task_queue = []
        achievements = []
        current_task = "No task set"

        # Update UI
        task_label.config(text="Task: No task set")
        check_marks.config(text="")

        # Save empty data
        save_data()

        messagebox.showinfo("✅ Reset Complete", "All data has been reset successfully!")

# ---------------------------- SETTINGS ------------------------------- #
def open_settings():
    """Open settings dialog to customize timer durations"""
    global WORK_MIN, SHORT_BREAK_MIN, LONG_BREAK_MIN

    settings_window = Toplevel(window)
    settings_window.title("Settings")
    settings_window.config(padx=20, pady=20, bg=YELLOW)
    settings_window.attributes('-topmost', True)  # Keep settings on top
    settings_window.grab_set()  # Modal window

    Label(settings_window, text="⚙️ Timer Settings", bg=YELLOW,
          font=(FONT_NAME, 14, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

    Label(settings_window, text="Work Minutes:", bg=YELLOW, font=(FONT_NAME, 12)).grid(row=1, column=0, sticky="w")
    work_entry = Entry(settings_window, width=10)
    work_entry.insert(0, str(WORK_MIN))
    work_entry.grid(row=1, column=1, pady=5)

    Label(settings_window, text="Short Break Minutes:", bg=YELLOW, font=(FONT_NAME, 12)).grid(row=2, column=0, sticky="w")
    short_entry = Entry(settings_window, width=10)
    short_entry.insert(0, str(SHORT_BREAK_MIN))
    short_entry.grid(row=2, column=1, pady=5)

    Label(settings_window, text="Long Break Minutes:", bg=YELLOW, font=(FONT_NAME, 12)).grid(row=3, column=0, sticky="w")
    long_entry = Entry(settings_window, width=10)
    long_entry.insert(0, str(LONG_BREAK_MIN))
    long_entry.grid(row=3, column=1, pady=5)

    def save_settings():
        global WORK_MIN, SHORT_BREAK_MIN, LONG_BREAK_MIN
        try:
            WORK_MIN = int(work_entry.get())
            SHORT_BREAK_MIN = int(short_entry.get())
            LONG_BREAK_MIN = int(long_entry.get())
            save_data()
            messagebox.showinfo("Success", "Settings saved!")
            settings_window.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")

    Button(settings_window, text="💾 Save", command=save_settings, width=12).grid(row=4, column=0, columnspan=2, pady=10)

    # Add separator
    Label(settings_window, text="", bg=YELLOW).grid(row=5, column=0, columnspan=2)

    # Reset data button
    Button(settings_window, text="🗑️ Reset All Data", command=reset_all_data,
           width=12, fg="red").grid(row=6, column=0, columnspan=2, pady=5)

# ---------------------------- TASK QUEUE MANAGEMENT ------------------------------- #
def manage_task_queue():
    """Open task queue manager window"""
    queue_window = Toplevel(window)
    queue_window.title("Task Queue")
    queue_window.config(padx=20, pady=20, bg=YELLOW)
    queue_window.attributes('-topmost', True)
    queue_window.geometry("500x450")

    Label(queue_window, text="📋 Task Queue", font=(FONT_NAME, 18, "bold"),
          bg=YELLOW, fg=GREEN).pack(pady=10)

    # Frame for task list
    list_frame = Frame(queue_window, bg=YELLOW)
    list_frame.pack(fill=BOTH, expand=True, pady=10)

    # Scrollbar
    scrollbar = Scrollbar(list_frame)
    scrollbar.pack(side=RIGHT, fill=Y)

    # Listbox for tasks
    task_listbox = Listbox(list_frame, font=(FONT_NAME, 11), height=12,
                           yscrollcommand=scrollbar.set, bg=YELLOW)
    task_listbox.pack(side=LEFT, fill=BOTH, expand=True)
    scrollbar.config(command=task_listbox.yview)

    def refresh_task_list():
        task_listbox.delete(0, END)
        for i, task in enumerate(task_queue, 1):
            priority_icon = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}.get(task['priority'], "⚪")
            status_icon = "✅" if task.get('completed', False) else "⏳"
            display = f"{i}. {priority_icon} {status_icon} {task['name']}"
            task_listbox.insert(END, display)

    def add_task():
        task_name = simpledialog.askstring("New Task", "Enter task name:")
        if task_name:
            priority = simpledialog.askstring("Priority", "Enter priority (High/Medium/Low):",
                                             initialvalue="Medium")
            if priority not in ["High", "Medium", "Low"]:
                priority = "Medium"
            task_queue.append({
                'name': task_name,
                'priority': priority,
                'completed': False,
                'created': datetime.now().strftime("%Y-%m-%d %H:%M")
            })
            # Sort by priority
            priority_order = {"High": 0, "Medium": 1, "Low": 2}
            task_queue.sort(key=lambda x: priority_order.get(x['priority'], 3))
            refresh_task_list()
            save_data()

    def delete_task():
        selection = task_listbox.curselection()
        if selection:
            index = selection[0]
            if messagebox.askyesno("Delete", f"Delete task: {task_queue[index]['name']}?"):
                task_queue.pop(index)
                refresh_task_list()
                save_data()

    def complete_task():
        selection = task_listbox.curselection()
        if selection:
            index = selection[0]
            task_queue[index]['completed'] = not task_queue[index].get('completed', False)
            refresh_task_list()
            save_data()

    def select_task():
        global current_task
        selection = task_listbox.curselection()
        if selection:
            index = selection[0]
            current_task = task_queue[index]['name']
            task_display = current_task if len(current_task) <= 30 else current_task[:30] + "..."
            task_label.config(text=f"Task: {task_display}")
            save_data()
            queue_window.destroy()

    # Buttons
    btn_frame = Frame(queue_window, bg=YELLOW)
    btn_frame.pack(pady=10)

    Button(btn_frame, text="➕ Add Task", command=add_task).grid(row=0, column=0, padx=5)
    Button(btn_frame, text="✅ Complete", command=complete_task).grid(row=0, column=1, padx=5)
    Button(btn_frame, text="🎯 Select", command=select_task).grid(row=0, column=2, padx=5)
    Button(btn_frame, text="🗑️ Delete", command=delete_task).grid(row=0, column=3, padx=5)

    refresh_task_list()

# ---------------------------- TASK MANAGEMENT ------------------------------- #
def set_task():
    """Set current task for pomodoro session"""
    global current_task
    task = simpledialog.askstring("Set Task", "What are you working on?", initialvalue=current_task)
    if task:
        current_task = task
        task_display = current_task if len(current_task) <= 30 else current_task[:30] + "..."
        task_label.config(text=f"Task: {task_display}")
        save_data()

# ---------------------------- ACHIEVEMENTS ------------------------------- #
def check_achievements():
    """Check and unlock achievements"""
    global achievements
    total_sessions = len(session_history)

    achievement_list = [
        {"id": "first_session", "name": "🎯 First Step", "desc": "Complete your first session", "requirement": 1},
        {"id": "10_sessions", "name": "🔥 On Fire", "desc": "Complete 10 sessions", "requirement": 10},
        {"id": "25_sessions", "name": "💪 Strong", "desc": "Complete 25 sessions", "requirement": 25},
        {"id": "50_sessions", "name": "🏆 Champion", "desc": "Complete 50 sessions", "requirement": 50},
        {"id": "100_sessions", "name": "👑 Master", "desc": "Complete 100 sessions", "requirement": 100},
    ]

    newly_unlocked = []
    for ach in achievement_list:
        if total_sessions >= ach['requirement'] and ach['id'] not in achievements:
            achievements.append(ach['id'])
            newly_unlocked.append(ach)

    # Show notification for new achievements
    if newly_unlocked:
        for ach in newly_unlocked:
            messagebox.showinfo("🏆 Achievement Unlocked!",
                              f"{ach['name']}\n\n{ach['desc']}")

    return achievement_list

# ---------------------------- GOALS ------------------------------- #
def manage_goals():
    """Manage daily and weekly goals"""
    global daily_goal, weekly_goal

    goals_window = Toplevel(window)
    goals_window.title("Goals")
    goals_window.config(padx=20, pady=20, bg=YELLOW)
    goals_window.attributes('-topmost', True)
    goals_window.geometry("400x350")

    Label(goals_window, text="🎯 Goals & Progress", font=(FONT_NAME, 18, "bold"),
          bg=YELLOW, fg=GREEN).pack(pady=10)

    # Calculate progress
    today = datetime.now().date()
    today_sessions = len([s for s in session_history
                         if datetime.strptime(s['date'], "%Y-%m-%d %H:%M").date() == today])

    week_start = today - timedelta(days=today.weekday())
    week_sessions = len([s for s in session_history
                        if datetime.strptime(s['date'], "%Y-%m-%d %H:%M").date() >= week_start])

    # Daily Goal
    Label(goals_window, text=f"📅 Daily Goal: {today_sessions}/{daily_goal} sessions",
          bg=YELLOW, font=(FONT_NAME, 14)).pack(pady=10)
    daily_progress = (today_sessions / daily_goal * 100) if daily_goal > 0 else 0
    Label(goals_window, text=f"Progress: {min(daily_progress, 100):.0f}%",
          bg=YELLOW, font=(FONT_NAME, 12), fg=GREEN if today_sessions >= daily_goal else RED).pack()

    # Weekly Goal
    Label(goals_window, text=f"📆 Weekly Goal: {week_sessions}/{weekly_goal} sessions",
          bg=YELLOW, font=(FONT_NAME, 14)).pack(pady=10)
    weekly_progress = (week_sessions / weekly_goal * 100) if weekly_goal > 0 else 0
    Label(goals_window, text=f"Progress: {min(weekly_progress, 100):.0f}%",
          bg=YELLOW, font=(FONT_NAME, 12), fg=GREEN if week_sessions >= weekly_goal else RED).pack()

    # Edit Goals
    Label(goals_window, text="\nEdit Goals:", bg=YELLOW, font=(FONT_NAME, 12, "bold")).pack(pady=10)

    frame = Frame(goals_window, bg=YELLOW)
    frame.pack()

    Label(frame, text="Daily Goal:", bg=YELLOW).grid(row=0, column=0, padx=5)
    daily_entry = Entry(frame, width=10)
    daily_entry.insert(0, str(daily_goal))
    daily_entry.grid(row=0, column=1, padx=5)

    Label(frame, text="Weekly Goal:", bg=YELLOW).grid(row=1, column=0, padx=5, pady=5)
    weekly_entry = Entry(frame, width=10)
    weekly_entry.insert(0, str(weekly_goal))
    weekly_entry.grid(row=1, column=1, padx=5, pady=5)

    def save_goals():
        global daily_goal, weekly_goal
        try:
            daily_goal = int(daily_entry.get())
            weekly_goal = int(weekly_entry.get())
            save_data()
            messagebox.showinfo("Success", "Goals updated!")
            goals_window.destroy()
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")

    Button(goals_window, text="💾 Save Goals", command=save_goals).pack(pady=10)

# ---------------------------- STATISTICS ------------------------------- #
def show_statistics():
    """Show session statistics with achievements"""
    stats_window = Toplevel(window)
    stats_window.title("Statistics & Achievements")
    stats_window.config(padx=20, pady=20, bg=YELLOW)
    stats_window.attributes('-topmost', True)
    stats_window.geometry("500x550")

    # Create scrollable frame
    canvas = Canvas(stats_window, bg=YELLOW)
    scrollbar = Scrollbar(stats_window, orient="vertical", command=canvas.yview)
    scrollable_frame = Frame(canvas, bg=YELLOW)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    total_sessions = len(session_history)
    total_minutes = sum([s['duration'] for s in session_history])

    Label(scrollable_frame, text="📊 Statistics", bg=YELLOW,
          font=(FONT_NAME, 16, "bold")).pack(pady=10)
    Label(scrollable_frame, text=f"Total Sessions: {total_sessions}",
          bg=YELLOW, font=(FONT_NAME, 12)).pack(pady=5)
    Label(scrollable_frame, text=f"Total Minutes: {total_minutes}",
          bg=YELLOW, font=(FONT_NAME, 12)).pack(pady=5)
    Label(scrollable_frame, text=f"Total Hours: {total_minutes/60:.1f}",
          bg=YELLOW, font=(FONT_NAME, 12)).pack(pady=5)

    # Achievements
    Label(scrollable_frame, text="\n🏆 Achievements", bg=YELLOW,
          font=(FONT_NAME, 14, "bold")).pack(pady=10)

    achievement_list = check_achievements()
    for ach in achievement_list:
        status = "✅" if ach['id'] in achievements else "🔒"
        Label(scrollable_frame,
              text=f"{status} {ach['name']} - {ach['desc']} ({ach['requirement']} sessions)",
              bg=YELLOW, font=(FONT_NAME, 10)).pack(pady=2)

    if session_history:
        Label(scrollable_frame, text="\n📝 Recent Sessions:", bg=YELLOW,
              font=(FONT_NAME, 12, "bold")).pack(pady=10)
        for i, session in enumerate(session_history[-10:], 1):
            Label(scrollable_frame,
                  text=f"{i}. {session['task']} - {session['duration']} min ({session['date']})",
                  bg=YELLOW, font=(FONT_NAME, 9)).pack()

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

# ---------------------------- CALENDAR VIEW ------------------------------- #
def show_calendar():
    """Show calendar view of sessions"""
    cal_window = Toplevel(window)
    cal_window.title("Calendar View")
    cal_window.config(padx=20, pady=20, bg=YELLOW)
    cal_window.attributes('-topmost', True)
    cal_window.geometry("650x550")

    # Add month selector
    today = datetime.now().date()
    current_month = today.strftime("%B %Y")

    Label(cal_window, text=f"📅 Calendar - {current_month}", font=(FONT_NAME, 16, "bold"),
          bg=YELLOW, fg=GREEN).pack(pady=10)

    # Calculate sessions per day
    sessions_by_date = defaultdict(int)
    for session in session_history:
        date_str = session['date'].split()[0]  # Get date part only
        sessions_by_date[date_str] += 1

    # Create scrollable frame
    canvas_cal = Canvas(cal_window, bg=YELLOW, height=400)
    scrollbar_cal = Scrollbar(cal_window, orient="vertical", command=canvas_cal.yview)
    cal_frame = Frame(canvas_cal, bg=YELLOW)

    cal_frame.bind(
        "<Configure>",
        lambda e: canvas_cal.configure(scrollregion=canvas_cal.bbox("all"))
    )

    canvas_cal.create_window((0, 0), window=cal_frame, anchor="nw")
    canvas_cal.configure(yscrollcommand=scrollbar_cal.set)

    # Headers
    Label(cal_frame, text="Day", bg=YELLOW, font=(FONT_NAME, 10, "bold"), width=10).grid(row=0, column=0, padx=5, pady=5)
    Label(cal_frame, text="Date", bg=YELLOW, font=(FONT_NAME, 10, "bold"), width=15).grid(row=0, column=1, padx=5, pady=5)
    Label(cal_frame, text="Sessions", bg=YELLOW, font=(FONT_NAME, 10, "bold"), width=10).grid(row=0, column=2, padx=5, pady=5)
    Label(cal_frame, text="Visual", bg=YELLOW, font=(FONT_NAME, 10, "bold"), width=15).grid(row=0, column=3, padx=5, pady=5)

    # Show all days in current month
    first_day_of_month = today.replace(day=1)

    # Get last day of month
    if today.month == 12:
        last_day_of_month = today.replace(day=31)
    else:
        next_month = today.replace(month=today.month + 1, day=1)
        last_day_of_month = next_month - timedelta(days=1)

    days_in_month = []
    current_date = first_day_of_month
    while current_date <= last_day_of_month:
        days_in_month.append(current_date)
        current_date += timedelta(days=1)

    # Display days
    for row_num, date in enumerate(days_in_month, 1):
        date_str = date.strftime("%Y-%m-%d")
        day_name = date.strftime("%A")  # Full day name
        sessions_count = sessions_by_date.get(date_str, 0)

        # Visual representation
        bar = "🟩" * min(sessions_count, 10) if sessions_count > 0 else "⬜"

        # Highlight today
        bg_color = "#d4f1d4" if date == today else YELLOW  # Light green for today

        # Show if this is today
        today_mark = " 👈 TODAY" if date == today else ""

        # Gray out future days
        is_future = date > today
        text_color = "gray" if is_future else "black"
        session_color = "gray" if is_future else (GREEN if sessions_count >= daily_goal else (RED if sessions_count > 0 else "gray"))

        Label(cal_frame, text=day_name, bg=bg_color, font=(FONT_NAME, 10), fg=text_color, width=10).grid(row=row_num, column=0, padx=5, pady=3)
        Label(cal_frame, text=date_str + today_mark, bg=bg_color, font=(FONT_NAME, 10), fg=text_color, width=15).grid(row=row_num, column=1, padx=5, pady=3)
        Label(cal_frame, text=sessions_count if not is_future else "-", bg=bg_color, font=(FONT_NAME, 11, "bold"),
              fg=session_color, width=10).grid(row=row_num, column=2, padx=5, pady=3)
        Label(cal_frame, text=bar if not is_future else "⬜", bg=bg_color, font=(FONT_NAME, 10), width=15).grid(row=row_num, column=3, padx=5, pady=3)

    canvas_cal.pack(side="left", fill="both", expand=True)
    scrollbar_cal.pack(side="right", fill="y")

# ---------------------------- CHARTS VIEW ------------------------------- #
def show_charts():
    """Show productivity charts and graphs"""
    chart_window = Toplevel(window)
    chart_window.title("Productivity Charts")
    chart_window.config(padx=20, pady=20, bg=YELLOW)
    chart_window.attributes('-topmost', True)
    chart_window.geometry("600x600")

    Label(chart_window, text="📈 Productivity Charts", font=(FONT_NAME, 18, "bold"),
          bg=YELLOW, fg=GREEN).pack(pady=10)

    # Sessions per day (last 7 days)
    Label(chart_window, text="📊 Last 7 Days Activity", font=(FONT_NAME, 14, "bold"),
          bg=YELLOW, fg=RED).pack(pady=10)

    sessions_by_date = defaultdict(int)
    for session in session_history:
        date_str = session['date'].split()[0]
        sessions_by_date[date_str] += 1

    today = datetime.now().date()
    chart_frame = Frame(chart_window, bg=YELLOW)
    chart_frame.pack(pady=10)

    max_sessions = max([sessions_by_date.get((today - timedelta(days=i)).strftime("%Y-%m-%d"), 0)
                        for i in range(7)], default=1)

    for i in range(7):
        date = today - timedelta(days=6-i)
        date_str = date.strftime("%Y-%m-%d")
        day_name = date.strftime("%a")
        count = sessions_by_date.get(date_str, 0)

        # Create bar chart
        bar_height = int((count / max(max_sessions, 1)) * 100)
        bar = "█" * (bar_height // 10)

        day_frame = Frame(chart_frame, bg=YELLOW)
        day_frame.grid(row=0, column=i, padx=10)

        Label(day_frame, text=f"{count}", bg=YELLOW, font=(FONT_NAME, 12, "bold"),
              fg=GREEN).pack()
        Label(day_frame, text=bar, bg=YELLOW, font=(FONT_NAME, 10),
              fg=GREEN).pack()
        Label(day_frame, text=day_name, bg=YELLOW, font=(FONT_NAME, 9)).pack()

    # Productivity by hour
    Label(chart_window, text="\n⏰ Most Productive Hours", font=(FONT_NAME, 14, "bold"),
          bg=YELLOW, fg=RED).pack(pady=10)

    hours_count = defaultdict(int)
    for session in session_history:
        try:
            hour = int(session['date'].split()[1].split(':')[0])
            hours_count[hour] += 1
        except:
            pass

    if hours_count:
        top_hours = sorted(hours_count.items(), key=lambda x: x[1], reverse=True)[:5]
        for hour, count in top_hours:
            Label(chart_window,
                  text=f"🕐 {hour:02d}:00 - {count} sessions {'🟩' * min(count, 10)}",
                  bg=YELLOW, font=(FONT_NAME, 11)).pack(pady=2)
    else:
        Label(chart_window, text="No data yet", bg=YELLOW, font=(FONT_NAME, 11)).pack()

    # Weekly summary
    Label(chart_window, text="\n📅 Weekly Summary", font=(FONT_NAME, 14, "bold"),
          bg=YELLOW, fg=RED).pack(pady=10)

    week_start = today - timedelta(days=today.weekday())
    this_week = len([s for s in session_history
                     if datetime.strptime(s['date'], "%Y-%m-%d %H:%M").date() >= week_start])
    last_week = len([s for s in session_history
                     if week_start - timedelta(days=7) <= datetime.strptime(s['date'], "%Y-%m-%d %H:%M").date() < week_start])

    Label(chart_window, text=f"This Week: {this_week} sessions",
          bg=YELLOW, font=(FONT_NAME, 12), fg=GREEN).pack()
    Label(chart_window, text=f"Last Week: {last_week} sessions",
          bg=YELLOW, font=(FONT_NAME, 12), fg=GREEN).pack()
    change = this_week - last_week
    change_text = f"{'📈 +' if change > 0 else '📉 '}{change} sessions vs last week"
    Label(chart_window, text=change_text,
          bg=YELLOW, font=(FONT_NAME, 11), fg=GREEN if change >= 0 else RED).pack(pady=5)

# ---------------------------- DATA PERSISTENCE ------------------------------- #
def save_data():
    """Save settings and history to JSON file"""
    data = {
        "settings": {
            "work_min": WORK_MIN,
            "short_break_min": SHORT_BREAK_MIN,
            "long_break_min": LONG_BREAK_MIN
        },
        "current_task": current_task,
        "history": session_history,
        "task_queue": task_queue,
        "goals": {
            "daily": daily_goal,
            "weekly": weekly_goal
        },
        "achievements": achievements
    }
    with open("pomodoro_data.json", "w") as file:
        json.dump(data, file, indent=4)

def load_data():
    """Load settings and history from JSON file"""
    global WORK_MIN, SHORT_BREAK_MIN, LONG_BREAK_MIN, current_task, session_history
    global task_queue, daily_goal, weekly_goal, achievements
    try:
        with open("pomodoro_data.json", "r") as file:
            data = json.load(file)
            WORK_MIN = data["settings"]["work_min"]
            SHORT_BREAK_MIN = data["settings"]["short_break_min"]
            LONG_BREAK_MIN = data["settings"]["long_break_min"]
            current_task = data.get("current_task", "No task set")
            session_history = data.get("history", [])
            task_queue = data.get("task_queue", [])
            goals = data.get("goals", {})
            daily_goal = goals.get("daily", 8)
            weekly_goal = goals.get("weekly", 40)
            achievements = data.get("achievements", [])
    except FileNotFoundError:
        pass

# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    global is_paused, paused_time
    if timer:
        window.after_cancel(timer)
    canvas.itemconfig(timer_text,text="00:00")
    title_label.config(text="Timer")
    check_marks.config(text="")
    pause_button.config(text="Pause")
    global reps
    reps = 0
    is_paused = False
    paused_time = 0

# ---------------------------- PAUSE/RESUME TIMER ------------------------------- #
def pause_resume_timer():
    global is_paused
    if is_paused:
        is_paused = False
        pause_button.config(text="Pause")
        count_down(paused_time)
    else:
        is_paused = True
        pause_button.config(text="Resume")
        if timer:
            window.after_cancel(timer)
# ---------------------------- TIMER MECHANISM ------------------------------- # 

def start_timer():
    global reps
    reps += 1

    work_sec = WORK_MIN *60
    short_break_sec = SHORT_BREAK_MIN*60
    long_break_sec = LONG_BREAK_MIN*60
    
    if reps % 8 == 0 :
        count_down(long_break_sec)
        title_label.config(text="Break",fg=RED)

    elif reps % 2 == 0 :
        count_down(short_break_sec)
        title_label.config(text="Break",fg=PINK )

    else :
        count_down(work_sec)
        title_label.config(text="Work",fg=GREEN )
  

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):
    global paused_time, is_paused
    paused_time = count

    count_min = math.floor(count / 60)
    count_sec = count%60
    if count_sec<10:
        count_sec=f"0{count_sec}"

    canvas.itemconfig(timer_text,text=f"{count_min}:{count_sec}")
    if count>0 and not is_paused:
        global timer
        timer = window.after(1000,count_down,count -1)
    elif count == 0:
        play_sound()  # Play sound when timer ends

        # Determine session type and show notification
        if reps % 8 == 0:
            show_notification("long_break")
        elif reps % 2 == 0:
            show_notification("short_break")
        else:
            show_notification("work")

        # Save completed work session to history
        if reps % 2 == 1:  # If it was a work session
            session_history.append({
                "task": current_task,
                "duration": WORK_MIN,
                "date": datetime.now().strftime("%Y-%m-%d %H:%M")
            })
            save_data()
            # Check for achievements after completing work session
            check_achievements()
        start_timer()
        marks = ""
        work_sessions =math.floor(reps/2)
        for _ in range(work_sessions):
            marks += "✔"
        check_marks.config(text=marks)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro Timer")
window.config(padx=100, pady=50 , bg=YELLOW)

# Make window always on top
window.attributes('-topmost', True)

# Load saved data on startup
load_data()

title_label=Label(text="Timer",fg=GREEN,bg=YELLOW,font=(FONT_NAME,50,"bold"))
title_label.grid(column=1 , row=0)

canvas = Canvas(width=200 , height=224 , bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100,112,image=tomato_img)
timer_text=canvas.create_text(100,130,text="00:00",fill="white",font=(FONT_NAME ,35,"bold"))
canvas.grid(column=1,row=1)

start_button= Button(text="Start",highlightthickness=0,command=start_timer)
start_button.grid(column=0,row=2)

pause_button= Button(text="Pause",highlightthickness=0,command=pause_resume_timer)
pause_button.grid(column=1,row=2)

reset_button= Button(text="Reset",highlightthickness=0,command=reset_timer)
reset_button.grid(column=2,row=2)

check_marks=Label(fg=GREEN,bg=YELLOW)
check_marks.grid(column=1,row=3)

# Task label - display current task
task_display = current_task if len(current_task) <= 30 else current_task[:30] + "..."
task_label = Label(text=f"Task: {task_display}", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 12))
task_label.grid(column=1, row=4, pady=10)

# Menu buttons - Row 5
task_button = Button(text="📝 Task", highlightthickness=0, command=set_task, width=8)
task_button.grid(column=0, row=5, pady=5, padx=5)

queue_button = Button(text="📋 Queue", highlightthickness=0, command=manage_task_queue, width=8)
queue_button.grid(column=1, row=5, pady=5, padx=5)

settings_button = Button(text="⚙️ Settings", highlightthickness=0, command=open_settings, width=8)
settings_button.grid(column=2, row=5, pady=5, padx=5)

# Menu buttons - Row 6
goals_button = Button(text="🎯 Goals", highlightthickness=0, command=manage_goals, width=8)
goals_button.grid(column=0, row=6, pady=5, padx=5)

stats_button = Button(text="📊 Stats", highlightthickness=0, command=show_statistics, width=8)
stats_button.grid(column=1, row=6, pady=5, padx=5)

calendar_button = Button(text="📅 Calendar", highlightthickness=0, command=show_calendar, width=8)
calendar_button.grid(column=2, row=6, pady=5, padx=5)

# Menu button - Row 7
charts_button = Button(text="📈 Charts", highlightthickness=0, command=show_charts, width=8)
charts_button.grid(column=1, row=7, pady=5, padx=5)

window.mainloop()